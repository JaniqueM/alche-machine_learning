# Poisson Distribution

## Description

This project implements a Poisson distribution class in Python.

The Poisson distribution is a discrete probability distribution that describes the probability of a given number of events occurring within a fixed interval of time or space, provided these events occur independently at a constant average rate.

## Class: Poisson

### Constructor

```python
Poisson(data=None, lambtha=1.)
```

**Parameters:**
- `data`: A list of observations used to estimate the distribution.
- `lambtha`: The expected number of occurrences in a given time frame. Defaults to `1.0`.

### Attributes

- `lambtha`: The expected number of occurrences, stored as a float.

### Functionality

- If `data` is `None`, the class uses the provided `lambtha`.
- If `data` is provided, `lambtha` is calculated using the mean of the data.
- Validates the input and raises appropriate exceptions.

### Exceptions

| Condition | Exception | Message |
|---|---|---|
| `lambtha` is not positive | ValueError | `lambtha must be a positive value` |
| `data` is not a list | TypeError | `data must be a list` |
| `data` contains fewer than two values | ValueError | `data must contain multiple values` |

## Example

```python
import numpy as np
Poisson = __import__('poisson').Poisson

np.random.seed(0)
data = np.random.poisson(5., 100).tolist()

p1 = Poisson(data)
print('Lambtha:', p1.lambtha)

p2 = Poisson(lambtha=5)
print('Lambtha:', p2.lambtha)
```

**Output:**

```text
Lambtha: 4.84
Lambtha: 5.0
```

## Requirements

- Python 3
- NumPy (for the example)

## Author

Janique Maduray
