"""Процедура коррекции показания для абстрактной интерпретации."""

import argparse


def calibrate(measurement: int) -> int:
    offset = 2
    threshold = 5
    scale = 2
    if measurement >= 0:
        adjusted = measurement + offset
        correction = -threshold
    else:
        adjusted = measurement - offset
        correction = threshold
    corrected = adjusted + correction
    result = corrected * scale
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Коррекция целочисленного показания")
    parser.add_argument("measurement", type=int, nargs="+")
    args = parser.parse_args()

    for measurement in args.measurement:
        result = calibrate(measurement)
        sign = "−" if result < 0 else "+" if result > 0 else "0"
        print(f"calibrate({measurement}) = {result}, знак {sign}")


if __name__ == "__main__":
    main()
