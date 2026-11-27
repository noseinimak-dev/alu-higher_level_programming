#!/usr/bin/python3
"""
This module provides one function: text_indentation.
It prints a text with 2 new lines after each '.', '?' and ':'.
"""


def text_indentation(text):
    """Print text with 2 new lines after each '.', '?' and ':'.

    No line starts or ends with a space.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    i = 0
    while i < len(text) and text[i] == " ":
        i += 1
    while i < len(text):
        print(text[i], end="")
        if text[i] in ".?:":
            print("\n")
            i += 1
            while i < len(text) and text[i] == " ":
                i += 1
            continue
        i += 1
