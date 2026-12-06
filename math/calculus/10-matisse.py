#!/usr/bin/env python3
"""
Module for calculating the derivative of a polynomial.
"""


def poly_derivative(poly):
    """
    Calculate the derivative of a polynomial.

    Args:
        poly (list): List of coefficients representing the polynomial.

    Returns:
        list: Coefficients of the derivative, or None if poly is invalid.
    """
    if not isinstance(poly, list) or len(poly) == 0:
        return None

    if not all(isinstance(c, (int, float)) for c in poly):
        return None

    if len(poly) == 1:
        return [0]

    derivative = []

    for i in range(1, len(poly)):
        derivative.append(i * poly[i])

    while len(derivative) > 1 and derivative[-1] == 0:
        derivative.pop()

    return derivative
