"""Check the Bernoulli-denominator convolution with the ordered-word flag."""

from math import log

import sympy as sp


def odd_bernoulli_denominator_log(index: int) -> float:
    return sum(
        log(prime) for prime in sp.primerange(3, index + 2)
        if index % (prime - 1) == 0
    )


def direct_convolution(degree: int) -> float:
    return sum(
        (degree - 2 * order + 1) ** 2
        * odd_bernoulli_denominator_log(2 * order)
        for order in range(1, degree // 2 + 1)
    )


def prime_convolution(degree: int) -> float:
    total = 0.0
    for prime in sp.primerange(3, degree + 2):
        step = prime - 1
        total += log(prime) * sum(
            (degree - multiple * step + 1) ** 2
            for multiple in range(1, degree // step + 1)
        )
    return total


def derivative_cost(degree: int) -> float:
    return sum(
        (degree - 2 * order + 1) ** 2 * log(2 * order + 4)
        for order in range(1, degree // 2 + 1)
    )


for degree in range(2, 101):
    assert abs(direct_convolution(degree) - prime_convolution(degree)) < 1e-8

for degree in (1000, 3000, 10000):
    normalized = prime_convolution(degree) / (degree**3 * log(degree))
    net = (
        prime_convolution(degree) - derivative_cost(degree)
    ) / (degree**3 * log(degree))
    print(
        f"degree={degree}: normalized convolution={normalized:.6f}; "
        f"net metric={net:.6f}"
    )

assert 0.20 < prime_convolution(10000) / (10000**3 * log(10000)) < 0.30
assert 0.08 < (
    prime_convolution(10000) - derivative_cost(10000)
) / (10000**3 * log(10000)) < 0.18
print("theta/simplex convolution has the predicted one-third leading coefficient")
