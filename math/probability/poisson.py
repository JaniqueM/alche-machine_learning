#!/usr/bin/env python3
"""Module defining a Poisson distribution."""


class Poisson:
    """Represents a Poisson distribution."""

    def __init__(self, data=None, lambtha=1.):
        """Initialize a Poisson distribution."""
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

    def _exp_negative(self):
        """Calculate exp(-lambtha) without importing modules."""
        x = self.lambtha
        squarings = 0

        while x > 0.5:
            x /= 2
            squarings += 1

        result = 1.0
        term = 1.0

        for i in range(1, 100):
            term *= x / i
            result += term

        for i in range(squarings):
            result *= result

        return 1.0 / result

    def pmf(self, k):
        """Calculate the probability mass function."""
        if not isinstance(k, int):
            k = int(k)

        if k < 0:
            return 0

        probability = self._exp_negative()

        for i in range(1, k + 1):
            probability *= self.lambtha / i

        return probability

    def cdf(self, k):
        """Calculate the cumulative distribution function."""
        if not isinstance(k, int):
            k = int(k)

        if k < 0:
            return 0

        probability = self._exp_negative()
        total = probability

        for i in range(1, k + 1):
            probability *= self.lambtha / i
            total += probability

        return total
