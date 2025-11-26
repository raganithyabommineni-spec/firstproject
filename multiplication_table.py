#!/usr/bin/env python3
"""multiplication_table.py

Simple script to print a multiplication table.

Usage:
    python3 multiplication_table.py [number] [max_multiplier]

If no arguments are provided, the script will prompt interactively.
"""
import sys
from typing import Optional


def parse_args(argv) -> Optional[tuple[int, int]]:
    if len(argv) == 1:
        return None
    try:
        num = int(argv[1])
        max_mul = int(argv[2]) if len(argv) > 2 else 10
        if max_mul < 1:
            raise ValueError("max_multiplier must be >= 1")
        return num, max_mul
    except ValueError as e:
        print(f"Invalid arguments: {e}")
        print("Usage: python3 multiplication_table.py [number] [max_multiplier]")
        sys.exit(1)


def prompt_for_inputs() -> tuple[int, int]:
    while True:
        try:
            num = int(input("Enter the number to generate table for: "))
            break
        except ValueError:
            print("Please enter a valid integer.")
    while True:
        try:
            max_mul = input("Enter max multiplier (default 10): ")
            if not max_mul:
                return num, 10
            max_mul_i = int(max_mul)
            if max_mul_i < 1:
                print("Please enter an integer >= 1.")
                continue
            return num, max_mul_i
        except ValueError:
            print("Please enter a valid integer.")


def print_table(number: int, max_multiplier: int = 10) -> None:
    width = len(str(number * max_multiplier))
    for i in range(1, max_multiplier + 1):
        product = number * i
        print(f"{number:>{len(str(number))}} x {i:>{len(str(max_multiplier))}} = {product:>{width}}")


def main(argv=sys.argv):
    parsed = parse_args(argv)
    if parsed is None:
        number, max_multiplier = prompt_for_inputs()
    else:
        number, max_multiplier = parsed
    print_table(number, max_multiplier)


if __name__ == "__main__":
    main()
