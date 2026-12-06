
#!/usr/bin/env python3
"""
Module for calculating the integral of a polynomial.
"""


def poly_integral(poly, C=0):
    """
    Calculate the integral of a polynomial.

    Args:
        poly (list): List of polynomial coefficients.
        C (int): Integration constant.

    Returns:
        list: Coefficients of the integrated polynomial,
        or None if the input is invalid.
    """
    if not isinstance(poly, list) or len(poly) == 0:
        return None

    if not isinstance(C, int) or isinstance(C, bool):
        return None

    if not all(
        isinstance(coef, (int, float)) and not isinstance(coef, bool)
        for coef in poly
    ):
        return None

    integral = [C]

    for i in range(len(poly)):
        coef = poly[i] / (i + 1)

        if coef.is_integer() if isinstance(coef, float) else True:
            coef = int(coef)

        integral.append(coef)

    while len(integral) > 1 and integral[-1] == 0:
        integral.pop()

    return integral
