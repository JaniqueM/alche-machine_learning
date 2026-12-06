#!/usr/bin/env python3
"""
Module for calculating the sum of squared integers.
"""


def summation_i_squared(n):
    """
    Calculate the sum of squares from 1 to n.

    Args:
        n (int): The stopping condition.

    Returns:
        int: The sum of squared integers, or None if n is invalid.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        return None

    return n * (n + 1) * (2 * n + 1) // 6
