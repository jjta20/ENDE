"""Convierte una temperatura de grados Celsius a Fahrenheit."""

import sys


def celsius_a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def main():
    celsius = float(sys.argv[1])
    print(f"{celsius} °C = {celsius_a_fahrenheit(celsius):.1f} °F")


if __name__ == "__main__":
    main()
    print("Fin")
