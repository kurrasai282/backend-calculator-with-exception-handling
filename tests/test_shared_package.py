"""Test the functions provided by the shared company_utils package."""

import math

import pytest

from company_utils import add, subtract, multiply, divide


def test_add():
    """Test addition of two numbers."""
    assert add(10, 20) == 30


def test_subtract():
    """Test subtraction of two numbers."""
    assert subtract(20, 10) == 10


def test_multiply():
    """Test multiplication of two numbers."""
    assert multiply(4, 5) == 20


def test_divide():
    """Test division of two numbers."""
    assert divide(20, 5) == 4


def test_divide_by_zero():
    """Test that division by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


def test_reject_infinity():
    """Test that adding infinity raises ValueError."""
    with pytest.raises(ValueError):
        add(math.inf, 1)
