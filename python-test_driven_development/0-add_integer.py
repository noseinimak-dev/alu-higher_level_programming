#!/usr/bin/python3
"""
This module provides one function: add_integer.
It adds two integers or floats together.
Floats are cast to integers before the addition.
"""


def add_integer(a, b=98):
    """Return the integer addition of a and b.

    Raise TypeError if a or b is not an integer or a float."""
    if type(a) not in (int, float):
        raise TypeError("a must be an integer")
    if type(b) not in (int, float):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
