#!/usr/bin/env python3
"""Exact checks for Note 1427's sparse mixed-radix ledger."""

from fractions import Fraction
from math import comb, log, sqrt


def q_le(h: int, T: int) -> int:
    """Number of pairs (a,k)>=0 with T*a+k <= h."""
    if h < 0:
        return 0
    m = h // T
    return (m + 1) * (h + 1) - T * m * (m + 1) // 2


def exact_cost(N: int, T: int) -> tuple[int, int]:
    """Sum of the N least elements of {T*a+k}, and the boundary h."""
    lo, hi = -1, 1
    while q_le(hi, T) < N:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if q_le(mid, T) >= N:
            hi = mid
        else:
            lo = mid
    h = hi
    m = (h - 1) // T if h else -1
    total = 0
    for a in range(m + 1):
        n = h - T * a
        total += n * T * a + n * (n - 1) // 2
    total += (N - q_le(h - 1, T)) * h
    return total, h


def enumerated_cost(N: int, T: int) -> int:
    vals = []
    # Any omitted a has T*a larger than the N-th value from a=0.
    for a in range(N + 1):
        vals.extend(T * a + k for k in range(N + 1))
    return sum(sorted(vals)[:N])


for T in range(1, 9):
    for N in range(1, 35):
        assert exact_cost(N, T)[0] == enumerated_cost(N, T)

# Genuine row caps in the D-triangle.
for D in range(1, 30):
    L, T = D + 1, D + 2
    for i in range(D + 1):
        for j in range(D + 1 - i):
            cap = (i * L + j) // T
            expected = i if j >= i else i - 1
            assert cap == expected

# Exact finite proof: log(D+1) <= H_D and C_D > I_D H_D.
harmonic = Fraction(0)
finite_ratios = []
for D in range(1, 100):
    harmonic += Fraction(1, D)
    N, I, T = comb(D + 2, 2), comb(D + 2, 3), D + 2
    C, _ = exact_cost(N, T)
    assert Fraction(C, 1) > I * harmonic
    finite_ratios.append(float(Fraction(C, I) / harmonic))

# The coarse large-D proof starts at 100.
D = 100
N, T = comb(D + 2, 2), D + 2
h = int(sqrt(N * T) / 2)
assert h >= sqrt(N * T) / 3
assert h * h / T <= N / 4
assert h < N / 12
assert 2 * sqrt(D) / (3 * sqrt(2)) > log(D + 1)
# Its derivative is positive once (D+1)^2 > 18D; the polynomial increases
# from D=100 onward.
assert (D + 1) ** 2 > 18 * D
assert 2 * D + 2 - 18 > 0

# Direct numerical audit, including the sharp finite window location in the
# stated range and the strict comparison far beyond the finite proof range.
max_rho = (-1.0, -1)
samples = {}
for D in range(1, 10001):
    N, I, T = comb(D + 2, 2), comb(D + 2, 3), D + 2
    C, boundary = exact_cost(N, T)
    arithmetic = I * log(D + 1)
    assert C > arithmetic
    rho = arithmetic / C
    if rho > max_rho[0]:
        max_rho = (rho, D)
    if D in (1, 8, 10, 100, 1000, 10000):
        samples[D] = (C, boundary, rho)
assert max_rho[1] == 8

# Flat rank/local length does not preserve a named coordinate.
for eps, first, second in ((0, 1, 0), (1, 0, 1)):
    assert (1 - eps, eps) == (first, second)
    assert first != 0 or second != 0  # constant line rank one
    # k[x]/(x-(1-eps)) has the fixed one-element basis {1}.
    quotient_length = 1
    chosen_constant_coefficient = -(1 - eps)
    assert quotient_length == 1
    if eps == 0:
        assert chosen_constant_coefficient != 0
    else:
        assert chosen_constant_coefficient == 0

# Nonvanishing under deformation gives no uniform endpoint size.
for delta in (Fraction(1, 10), Fraction(1, 10**6), Fraction(1, 10**12)):
    p0 = 1
    p1 = 1 - (1 - delta)
    assert p0 == 1 and p1 == delta and p1 > 0

print(
    {
        "minimum_finite_rational_ratio": min(finite_ratios),
        "maximum_rho_D_up_to_10000": max_rho,
        "samples": samples,
        "flat_line_endpoints": ((1, 0), (0, 1)),
    }
)
print("PASS")
