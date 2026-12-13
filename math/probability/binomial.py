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

        z = (x - self.mean) / (
            self.stddev * 1.4142135623730951
        )

        sign = 1
        if z < 0:
            sign = -1
            z = -z

        t = 1 / (1 + 0.3275911 * z)

        a1 = 0.254829592
        a2 = -0.284496736
        a3 = 1.421413741
        a4 = -1.453152027
        a5 = 1.061405429

        erf = 1 - (
            (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1)
            * t * 2.718281828459045 ** (-z * z)
        )

        erf *= sign

        return 0.5 * (1 + erf)
