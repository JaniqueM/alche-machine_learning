#!/usr/bin/env python3
"""Module defining a Poisson distribution."""


class Poisson:
    """Represents a Poisson distribution."""

    def __init__(self, data=None, lambtha=1.):
        """Initialize a Poisson distribution.

        Args:
            data: List of observations used to estimate lambtha.
            lambtha: Expected number of occurrences per time frame.
        """
        if data is None:
            if lambtha <= 0:
                raise ValueError("lambtha must be a positive value")
            self.lambtha = float(lambtha)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")

            self.lambtha = float(sum(data) / len(data))

    def pmf(self, k):
        """Calculate the probability mass function for k successes."""
        if not isinstance(k, int):
            k = int(k)

        if k < 0:
            return 0

        factorial = 1
        for i in range(1, k + 1):
            factorial *= i

        # Calculate exp(-lambtha) using range reduction
        x = -self.lambtha
        squarings = 0

        while abs(x) > 0.5:
            x /= 2
            squarings += 1

        exp_value = 1.0
        term = 1.0

        for i in range(1, 100):
            term *= x / i
            exp_value += term

        for i in range(squarings):
            exp_value *= exp_value

        return (self.lambtha ** k * exp_value) / factorial

    def cdf(self, k):
        """Calculate the cumulative distribution function for k successes."""
        if not isinstance(k, int):
            k = int(k)

        if k < 0:
            return 0

        cdf = 0
        for i in range(k + 1):
            cdf += self.pmf(i)

        return cdf
