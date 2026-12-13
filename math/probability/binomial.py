#!/usr/bin/env python3
"""Binomial distribution"""


class Binomial:
    """Represents a binomial distribution"""

    def __init__(self, data=None, n=1, p=0.5):
        if data is None:
            self.n = n
            self.p = p
        else:
            self.n = len(data)
            self.p = sum(data) / len(data)

        if self.n <= 0:
            raise ValueError("n must be a positive value")
        if self.p <= 0 or self.p >= 1:
            raise ValueError("p must be greater than 0 and less than 1")

    def pmf(self, k):
        """Calculates the PMF for a given number of successes"""

        if not isinstance(k, int):
            k = int(k)

        if k < 0 or k > self.n:
            return 0

        combination = 1
        for i in range(1, k + 1):
            combination = combination * (self.n - i + 1) / i

        return combination * (self.p ** k) * ((1 - self.p) ** (self.n - k))

    def cdf(self, k):
        """Calculates the CDF for a given number of successes"""

        if not isinstance(k, int):
            k = int(k)

        if k < 0 or k > self.n:
            return 0

        cdf = 0
        for i in range(k + 1):
            cdf += self.pmf(i)

        return cdf
