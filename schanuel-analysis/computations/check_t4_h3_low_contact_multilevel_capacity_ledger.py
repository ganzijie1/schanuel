"""Checks the additive low-contact capacity ledger."""

from fractions import Fraction
from math import atanh, log


def gap(c: float) -> float:
    if c == 0.0:
        return 0.0
    return c * atanh(c) + 0.5 * log(1.0 - c * c)


for k in range(10000):
    c = k / 10001.0
    assert gap(c) + 1e-15 >= 0.5 * c * c

families = (
    ((100, 5), (200, 10), (300, 15)),
    ((100, 1), (100, 4), (100, 9)),
    ((17, 2), (31, 3), (43, 5), (59, 7)),
)
for family in families:
    total_d = sum(d for d, _ in family)
    total_n = sum(n for _, n in family)
    quadratic_cost = sum(Fraction(n * n, 2 * d) for d, n in family)
    terminal_bound = Fraction(total_n * total_n, 2 * total_d)
    assert quadratic_cost >= terminal_bound

print("LOW_CONTACT_MULTILEVEL_CAPACITY_LEDGER_CHECK: PASS")
