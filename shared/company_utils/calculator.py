"""Provide basic calculator operations."""


def add(x: float, y: float) -> float:
    """Return the sum of two numbers."""
    return x + y


def subtract(x: float, y: float) -> float:
    """Return the difference between two numbers."""
    return x - y


def multiply(x: float, y: float) -> float:
    """Return the product of two numbers."""
    return x * y


def divide(x: float, y: float) -> float:
    """Divide the first number by the second number."""
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y
