#!/usr/bin/env python3
"""Checks for Note 1668's confluent divided-difference formula."""

import math
import mpmath as mp
import sympy as sp


def confluent_dd_power(nodes, multiplicities, alpha):
    """Confluent divided difference from the Newton/Hermite table."""
    ys = []
    for x, mult in zip(nodes, multiplicities):
        ys.extend([mp.mpf(x)] * mult)
    size = len(ys)
    table = [[mp.mpf("0") for _ in range(size)] for _ in range(size)]
    for i, x in enumerate(ys):
        table[i][0] = x**alpha
    for order in range(1, size):
        for i in range(size - order):
            if ys[i + order] == ys[i]:
                falling = mp.fprod(alpha - k for k in range(order))
                table[i][order] = falling * ys[i] ** (alpha - order) / math.factorial(order)
            else:
                table[i][order] = (
                    table[i + 1][order - 1] - table[i][order - 1]
                ) / (ys[i + order] - ys[i])
    return table[0][size - 1]


def beta_integral_two_nodes(x1, x2, m1, m2, exponent):
    """Collapsed unnormalized simplex integral for two nodes."""
    return mp.quad(
        lambda u: (u * x1 + (1 - u) * x2) ** exponent
        * u ** (m1 - 1)
        * (1 - u) ** (m2 - 1)
        / (math.factorial(m1 - 1) * math.factorial(m2 - 1)),
        [0, 1],
    )


mp.mp.dps = 60

# The collapsed weight has mass 1/N!, and its first moment records the
# repeated-node sum. These check normalization and fibre volume.
for m1 in range(1, 5):
    for m2 in range(1, 5):
        N = m1 + m2 - 1
        mass = beta_integral_two_nodes(2, 5, m1, m2, 0)
        assert mp.almosteq(mass, mp.mpf(1) / math.factorial(N))
        first = beta_integral_two_nodes(2, 5, m1, m2, 1)
        expected = mp.mpf(m1 * 2 + m2 * 5) / math.factorial(N + 1)
        assert mp.almosteq(first, expected)

# Numeric Genocchi--Hermite formula for nonintegral powers.
for T in (1, 2, 3):
    for distinguished in (0, 1):
        multiplicities = [T, T]
        multiplicities[distinguished] += 1
        N = 2 * T
        alpha_value = mp.mpf("1.4142135623730950488")
        dd = confluent_dd_power([2, 4], multiplicities, alpha_value)
        integ = beta_integral_two_nodes(
            2, 4, multiplicities[0], multiplicities[1], alpha_value - N
        )
        falling = mp.fprod(alpha_value - k for k in range(N))
        assert mp.almosteq(dd, falling * integ, rel_eps=mp.mpf("1e-45"))
        assert mp.sign(dd) == mp.sign(falling)

# Exact S=2,T=1 formula from Note 1665.
b, alpha, theta = sp.symbols("b alpha theta", positive=True)
x1, x2 = b, b**2
D1 = sp.simplify(((theta**2 - theta) / (x2 - x1) - alpha * theta / x1) / (x2 - x1))
expected_D1 = theta * (theta - 1 - alpha * (b - 1)) / (b**2 * (b - 1) ** 2)
assert sp.simplify(D1 - expected_D1) == 0

# Gamma quotient: test the exact reflection identity numerically.
for a in (mp.mpf("0.3"), mp.mpf("1.7"), mp.mpf("-0.4")):
    for N in (3, 8, 19):
        lhs = abs(mp.fprod(a - k for k in range(N))) / math.factorial(N)
        rhs = mp.gamma(N - a) / (abs(mp.gamma(-a)) * mp.gamma(N + 1))
        assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf("1e-45"))

# Scale ledger: N=ST, orbit-diameter loss S*N=S^2*T.
for S in range(1, 12):
    for T in range(1, 12):
        N = S * T
        assert S * N == S * S * T
        if S == 1:
            assert S * N == T

print("q-Hermite Dirichlet residual checks passed")
