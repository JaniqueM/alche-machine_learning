#!/usr/bin/env python3
"""Normal distribution"""


class Normal:
    """Represents a normal distribution"""

    def __init__(self, data=None, mean=0., stddev=1.):
        if data is None:
            self.mean = mean
            self.stddev = stddev
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")

            if len(data) < 2:
                raise ValueError("data must contain multiple values")

            self.mean = sum(data) / len(data)

            variance = sum(
                (x - self.mean) ** 2 for x in data
            ) / len(data)

            self.stddev = variance ** 0.5

        if self.stddev <= 0:
            raise ValueError("stddev must be a positive value")

    def z_score(self, x):
        """Calculates the z-score of a given x-value"""
        return (x - self.mean) / self.stddev

    def pdf(self, x):
        """Calculates the PDF for a given x-value"""

        z = self.z_score(x)

        return (
            2.718281828459045 ** (-0.5 * z ** 2)
            / (2.5066282746310002 * self.stddev)
        )

    def cdf(self, x):
        """Calculates the CDF for a given x-value"""

        z = self.z_score(x)

        result = z
        term = z

        for i in range(1, 5):
            term *= (
                -z ** 2 * (2 * i - 1)
                / (2 * i * (2 * i + 1))
            )
            result += term

        return 0.5 + result / 2.5066282746310002
