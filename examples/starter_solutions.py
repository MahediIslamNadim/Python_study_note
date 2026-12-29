"""Reference solutions for selected beginner problems from 520+easy_problem.md."""

import math


def greet(name: str) -> str:
    """Problem 1: Return 'Hello, <name>' with cleaned whitespace."""
    return f"Hello, {name.strip()}"


def safe_divide(a: float, b: float) -> float:
    """Problem 6: Divide a by b, raising ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def celsius_to_fahrenheit(c: float) -> float:
    """Problem 8: Convert Celsius to Fahrenheit."""
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f: float) -> float:
    """Problem 9: Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def circle_area(radius: float) -> float:
    """Problem 11: Compute area of a circle (radius >= 0)."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * (radius ** 2)


def simple_interest(principal: float, rate: float, time_years: float) -> float:
    """Problem 13: Compute simple interest (P * R * T) / 100."""
    if principal < 0 or rate < 0 or time_years < 0:
        raise ValueError("Principal, rate, and time must be non-negative.")
    return (principal * rate * time_years) / 100.0


def apply_vat(price: float, vat_percent: float = 10.0) -> float:
    """Problem 21: Add VAT percentage to a product price."""
    if price < 0 or vat_percent < 0:
        raise ValueError("Price and VAT percentage must be non-negative.")
    return price * (1 + vat_percent / 100.0)


def apply_discount(price: float, discount_percent: float = 15.0) -> float:
    """Problem 22: Apply a discount percentage (0-100) to a product price."""
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage.")
    return price * (1 - discount_percent / 100.0)


def minutes_to_hours_and_minutes(total_minutes: int) -> tuple[int, int]:
    """Problem 25: Convert total minutes into (hours, remaining_minutes)."""
    if total_minutes < 0:
        raise ValueError("Minutes cannot be negative.")
    return divmod(total_minutes, 60)


def main() -> None:
    print(greet("Nadim"))
    print(f"25°C -> {celsius_to_fahrenheit(25):.1f}°F")
    print(f"Circle area (r=5): {circle_area(5):.2f}")
    print(f"Price 1000 + 10% VAT: {apply_vat(1000):.2f}")
    print(f"Price 1000 - 15% discount: {apply_discount(1000):.2f}")
    hours, mins = minutes_to_hours_and_minutes(135)
    print(f"135 minutes = {hours}h {mins}m")


if __name__ == "__main__":
    main()
