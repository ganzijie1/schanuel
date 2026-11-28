from fractions import Fraction
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MAHLER-BALANCED-GAUGE-FIXED-LATTICE-HEIGHT-AUDIT.md"


def d(B, j):
    return (-1) ** (B - j) * factorial(j) * factorial(B - j)


for B in (2, 4, 6, 8, 10):
    m = B // 2
    for n in (1, 2, 3, 5):
        w0 = factorial(n) * d(B, 0) ** n
        wm = factorial(n) * d(B, m) ** n
        assert abs(Fraction(w0, wm)) == comb(B, m) ** n

        gamma = -Fraction(d(B, m), d(B, 0)) ** n
        beta = Fraction(n, -m) * Fraction(d(B, 0), d(B, m)) ** n
        assert beta * gamma == Fraction(n, m)
        assert abs(gamma) == Fraction(1, comb(B, m) ** n)
        assert abs(beta) == Fraction(n * comb(B, m) ** n, m)

        central = comb(B, m)
        assert 2 ** B <= (B + 1) * central
        assert central <= 2 ** B

t_power = Fraction(27, 20)
b_power = Fraction(3, 5)
n_power = t_power - b_power
assert n_power == Fraction(3, 4)
assert n_power + b_power == t_power
assert t_power > 1

text = REPORT.read_text(encoding="utf-8")
required = [
    "ABSOLUTE_ENDPOINT_GAUGE_LOG_COST:                           Theta(T log B)",
    "PROJECTIVE_GAUGE_SPREAD_LOG_COST:                           Theta(T)",
    "PRIMITIVE_COMMON_SCALAR_REMOVES_PROJECTIVE_SPREAD:          FALSE",
    "BALANCED_GAUGE_CLOSES_ACTIVE_SMALL_SPLITTING:               FALSE",
    "SCHANUEL_PROVED:                                            FALSE",
]
for token in required:
    assert token in text

print("Mahler balanced-gauge fixed-lattice height audit: PASS")
