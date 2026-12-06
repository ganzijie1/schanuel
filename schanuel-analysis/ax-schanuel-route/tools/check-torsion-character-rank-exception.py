from fractions import Fraction
from math import gcd


def order_of_root(p: int, d: int) -> int:
    """Order of exp(2*pi*i*p/d)."""
    return d // gcd(p, d)


def analytic_root_order(p: int, s: int, q: int) -> int:
    """Order of exp(2*pi*i*p/(s*q)), with gcd(p,s)=1."""
    return order_of_root(p, s * q)


for s in range(1, 12):
    for p in range(1, s + 1):
        if gcd(p, s) != 1:
            continue
        for q in range(2, 30):
            if gcd(p, q) != 1:
                continue
            assert analytic_root_order(p, s, q) == s * q
            vals = {Fraction((p * j) % (s * q), s * q) for j in range(q)}
            assert len(vals) == q


for n in range(2, 9):
    # Note 1609 scales: N ~ R^(n+1), Q ~ R^(n+2).
    union_exponent = n + 1
    denominator_exponent = n + 2
    sampling_lower_exponent = 1
    assert union_exponent < denominator_exponent
    assert union_exponent - sampling_lower_exponent == n


print("torsion-character rank-exception checks: PASS")
