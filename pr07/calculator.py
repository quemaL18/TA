"""Рекурсивный вычислитель f(x) = 2^(x!) для беззнакового 128-битного результата."""

import argparse


def successor(n: int) -> int:
    return n + 1


def predecessor(n: int) -> int:
    return 0 if n == 0 else n - 1


def add(a: int, b: int) -> int:
    if b == 0:
        return a
    return successor(add(a, predecessor(b)))


def multiply(a: int, b: int) -> int:
    if b == 0:
        return 0
    return add(multiply(a, predecessor(b)), a)


def factorial(x: int) -> int:
    if x == 0:
        return successor(0)
    return multiply(factorial(predecessor(x)), x)


def power_of_two_bits(n: int) -> str:
    if n == 0:
        return "1"
    return power_of_two_bits(predecessor(n)) + "0"


def calculate(x: int) -> tuple[int, int]:
    """Вычисляет пару (x!, f(x)) для целого x от 0 до 5."""
    if type(x) is not int:
        raise TypeError("x должен быть целым числом")
    if not 0 <= x <= 5:
        raise ValueError("ожидается целое x от 0 до 5")

    exponent = factorial(x)
    return exponent, int(power_of_two_bits(exponent), 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Вычисление f(x) = 2^(x!)")
    parser.add_argument("x", type=int)
    args = parser.parse_args()

    try:
        exponent, result = calculate(args.x)
    except ValueError as error:
        parser.error(str(error))

    print(f"{args.x}! = {exponent}")
    print(f"f({args.x}) = {result}")


if __name__ == "__main__":
    main()
