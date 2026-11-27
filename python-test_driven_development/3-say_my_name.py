#!/usr/bin/python3
"""
This module provides one function: say_my_name.
It prints My name is <first name> <last name>.
"""


def say_my_name(first_name, last_name=""):
    """Print My name is followed by first_name and last_name.

    Raise TypeError if either name is not a string.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
