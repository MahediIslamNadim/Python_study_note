"""Runnable companion script for Day 1 Python Data Types notes."""

from typing import Any


def get_type_examples() -> dict[str, Any]:
    """Return one representative value for each core built-in Python type."""
    return {
        "int": 10,
        "float": 3.14,
        "str": "Nadim",
        "bool": True,
        "list": [10, 20, 30],
        "tuple": ("CST", "Diploma"),
        "dict": {"name": "Nadim", "language": "Python"},
        "set": {"int", "float", "str"},
        "NoneType": None,
    }


def main() -> None:
    print("Python Built-in Data Types Demo")
    print("=" * 42)
    for label, value in get_type_examples().items():
        print(f"{label:<10} | {type(value).__name__:<10} | {value!r}")


if __name__ == "__main__":
    main()
