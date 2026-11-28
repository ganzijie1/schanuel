"""Audit the scalar rectangular capacity obstruction."""

from math import atanh, log
from decimal import Decimal, getcontext


def gap(c: float) -> float:
    return c * atanh(c) + 0.5 * log(1.0 - c * c)


def gap_series(c: float) -> float:
    return 0.5 * c * c + c**4 / 12.0


for c in (0.001, 0.01, 0.1, 0.25, 0.5, 0.75, 0.99):
    assert gap(c) > 0.0
g_half = gap(0.5)
assert abs(g_half - (0.75 * log(3.0) - log(2.0))) < 1e-14
assert g_half > 0.13

getcontext().prec = 60
for c_text in ("0.01", "0.005", "0.001"):
    c = Decimal(c_text)
    # Integrate atanh(c)=sum c^(2k+1)/(2k+1): the omitted leading term is c^6/30.
    exact_series = sum(
        c ** (2 * k + 2) / Decimal((2 * k + 1) * (2 * k + 2))
        for k in range(20)
    )
    truncated = c * c / 2 + c**4 / 12
    assert Decimal("0.03") * c**6 < exact_series - truncated
    assert exact_series - truncated < Decimal("0.04") * c**6

for m in range(20, 80):
    for d in (1, 2, 3, 7, 16, 31):
        for numerator, denominator in ((1, 5), (1, 3), (1, 2), (3, 4)):
            n = (numerator * m * d) // denominator
            target = n - 1
            full, partial = divmod(target, d)
            assert full * d + partial == target
            assert 0 <= partial < d
            assert full < m

print("c G(c) G(c)/(c^2/2)")
for c in (0.01, 0.05, 0.1, 0.25, 0.5, 0.75):
    print(f"{c:.2f} {gap(c):.12f} {gap(c)/(0.5*c*c):.9f}")

print("SCALAR_RECTANGULAR_CAPACITY_NOGO_CHECK: PASS")
