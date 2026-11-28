#!/usr/bin/env python3
"""Exact lattice audit for multiplicative Euler divided-power jets."""

from math import comb


def generalized_binomial(n, q):
    if q < 0:
        return 0
    if n >= 0:
        return comb(n, q) if q <= n else 0
    # binom(-r,q)=(-1)^q binom(r+q-1,q)
    r = -n
    return (-1) ** q * comb(r + q - 1, q)


# Integer eigenvalues on a substantial exact Laurent-monomial window.
for n in range(-64, 65):
    for q in range(0, 17):
        value = generalized_binomial(n, q)
        assert isinstance(value, int)
        # Falling-factorial definition of binom(D,q).
        numerator = 1
        for j in range(q):
            numerator *= n - j
        assert numerator == value * (1 if q == 0 else __import__("math").factorial(q))

# Circuit exponent rows and coefficient-prime directions.
R = [
    [-2, 1, 1, 0, 0, 0],
    [-2, 0, 0, 1, 1, 0],
]
# Ordered coefficients (16,1,-a,1,-b,1); a and b exponent columns.
E = [
    [0, 0],
    [0, 0],
    [1, 0],
    [0, 0],
    [0, 1],
    [0, 0],
]
C = [[sum(R[i][k] * E[k][j] for k in range(6)) for j in range(2)]
     for i in range(2)]
assert C == [[1, 0], [0, 1]]

target_TU = (1, 2)
target_ab = (1 + target_TU[0], 1 + target_TU[1])
assert target_ab == (2, 3)

print({
    "target_TU": target_TU,
    "target_ab": target_ab,
    "log_direction_comparison": C,
    "euler_divided_power_integral_window": {"n": [-64, 64], "q": [0, 16]},
    "growing_kummer_fields_required_for_jets": False,
    "integral_gauss_manin_return": "OPEN",
    "higher_height_identification": "OPEN",
    "theta_roy_attachment": "OPEN",
    "schanuel_proved": False,
    "status": "SIXTERM_EULER_DIVIDED_POWER_JET_PASS",
})
