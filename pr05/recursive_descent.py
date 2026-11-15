"""Распознавание последовательности арифметических выражений."""
import argparse
import re
import sys
from pathlib import Path

WORDS = re.compile(r"[A-Za-z0-9_]+")
NUMBER = re.compile(r"0[bB][01]+|0[oO][0-7]+|[0-9]+")
NAME = re.compile(r"[A-Za-z]{1,2}")


class ParseError(ValueError):
    pass


def tokenize(source):
    position = 0
    while position < len(source):
        char = source[position]
        if char.isspace():
            position += 1
            continue
        word = WORDS.match(source, position)
        if word:
            value = word.group()
            if NUMBER.fullmatch(value):
                kind = "NUM"
            elif NAME.fullmatch(value):
                kind = "ID"
            else:
                raise ParseError(f"Позиция {position + 1}: недопустимая лексема {value!r}")
            yield kind, value, position
            position = word.end()
            continue
        if char not in "=+-*/();":
            raise ParseError(f"Позиция {position + 1}: неизвестный символ {char!r}")
        yield char, char, position
        position += 1
    yield "$", "конец ввода", len(source)


class Parser:
    def __init__(self, source):
        self.tokens = iter(tokenize(source))
        self.current = next(self.tokens)

    def consume(self):
        self.current = next(self.tokens)

    def fail(self, expected):
        _, value, position = self.current
        raise ParseError(f"Позиция {position + 1}: ожидалось {expected}, получено {value!r}")

    def expect(self, kind):
        if self.current[0] != kind:
            self.fail(repr(kind))
        self.consume()

    def sequence(self):
        self.expression()
        while self.current[0] == ";":
            self.consume()
            self.expression()
        if self.current[0] != "$":
            self.fail("';' или конец ввода")

    def expression(self):
        self.sum()
        if self.current[0] == "=":
            self.consume()
            self.expression()

    def sum(self):
        self.product()
        while self.current[0] in {"+", "-"}:
            self.consume()
            self.product()

    def product(self):
        self.factor()
        while self.current[0] in {"*", "/"}:
            self.consume()
            self.factor()

    def factor(self):
        while self.current[0] == "-":
            self.consume()
        kind = self.current[0]
        if kind in {"ID", "NUM"}:
            self.consume()
        elif kind == "(":
            self.consume()
            self.expression()
            self.expect(")")
        else:
            self.fail("имя, число, '(' или унарный минус")


def recognize(source):
    try:
        Parser(source).sequence()
    except ParseError as error:
        return "Rejected", str(error)
    except RecursionError:
        return "Rejected", "Превышен предел вложенности рекурсивного разбора"
    return "Accepted", ""


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group()
    group.add_argument("source", nargs="?")
    group.add_argument("--file", type=Path, help="прочитать выражения из UTF-8 файла")
    args = cli.parse_args()
    source = args.file.read_text(encoding="utf-8") if args.file else args.source
    result, detail = recognize(sys.stdin.read() if source is None else source)
    print(result)
    if detail:
        print(detail, file=sys.stderr)
    return int(result == "Rejected")


if __name__ == "__main__":
    sys.exit(main())
