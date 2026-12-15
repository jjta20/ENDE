"""Convierte una temperatura en grados Celsius a Fahrenheit y a Kelvin."""

import sys


def celsius_a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def celsius_a_kelvin(celsius):
    return celsius + 273.15


def main():
    celsius = float(sys.argv[1])
    print(f"{celsius} °C equivalen a:")
    print(f"  {celsius_a_fahrenheit(celsius):.1f} °F")
    print(f"  {celsius_a_kelvin(celsius):.1f} K")


if __name__ == "__main__":
    main()
