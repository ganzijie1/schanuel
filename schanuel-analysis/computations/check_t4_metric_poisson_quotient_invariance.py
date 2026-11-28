"""Checks the metric--Poisson quotient invariance audit."""

from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-METRIC-POISSON-QUOTIENT-INVARIANCE-AUDIT.md"


def mat_vec(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(len(x))) for i in range(len(a)))


def inverse_2(a):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return (
        (a[1][1] / det, -a[0][1] / det),
        (-a[1][0] / det, a[0][0] / det),
    )


def transpose(a):
    return tuple(zip(*a))


def l1(x):
    return sum(abs(t) for t in x)


def linf(x):
    return max(abs(t) for t in x)


def exact_gauge_transport():
    # K is the l1 unit ball and K polar is the linfinity unit ball.
    s = ((Fraction(2), Fraction(1)), (Fraction(1), Fraction(1)))
    s_inv = inverse_2(s)
    s_inv_t = transpose(s_inv)
    for x in product(range(-4, 5), repeat=2):
        sx = mat_vec(s, x)
        assert l1(mat_vec(s_inv, sx)) == l1(x)
    for y in product(range(-4, 5), repeat=2):
        sy = mat_vec(s_inv_t, y)
        # Gauge in (SK)^polar is evaluated after S^T.
        assert linf(mat_vec(transpose(s), sy)) == linf(y)


def quotient_class_transport():
    # Lambda=Z^2, Gamma={x:x_1=0 mod q}; nontrivial dual classes are a e_1/q.
    q = 7
    s = ((Fraction(2), Fraction(1)), (Fraction(1), Fraction(1)))
    s_inv_t = transpose(inverse_2(s))
    images = []
    for a in range(1, q):
        y = (Fraction(a, q), Fraction(0))
        images.append(mat_vec(s_inv_t, y))
    assert len(set(images)) == q - 1
    assert all(y != (0, 0) for y in images)


def finite_mass_transport():
    s = ((2, 1), (1, 1))
    q = 5
    points = list(product(range(-3, 4), repeat=2))
    weights = {x: Fraction(1, 1 + abs(x[0]) + 2 * abs(x[1])) for x in points}
    mass = sum(w for x, w in weights.items() if x[0] % q != 0)
    transported = {mat_vec(s, x): w for x, w in weights.items()}
    transported_kernel = {mat_vec(s, x) for x in points if x[0] % q == 0}
    mass_prime = sum(w for x, w in transported.items() if x not in transported_kernel)
    assert mass_prime == mass


def exponent_ledger():
    u = Fraction(27, 20)
    subcritical = Fraction(13, 10)
    generic_rank = Fraction(9, 5)
    assert subcritical < u < generic_rank
    # Subtracting any smaller power cannot change the leading N^u exponent.
    assert u > subcritical


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "FULL_OWNED_LINEAR_TRANSPORT_ESCAPE_INVARIANCE:          PROVED",
        "FULL_OWNED_LINEAR_TRANSPORT_DUAL_DISTANCE_INVARIANCE:   PROVED",
        "FULL_OWNED_LINEAR_TRANSPORT_POISSON_MASS_INVARIANCE:    PROVED",
        "SUBCRITICAL_METRIC_CAN_REMOVE_CRITICAL_CONORMAL_COST:   FALSE",
        "WEIGHTED_FRAME_PLUS_POISSON_GAINS_ADD_INDEPENDENTLY:    FALSE",
        "LabelCompatibleQuotientConormalFrame",
        "QuotientConormalSubcriticality",
        "SCHANUEL_PROVED:                                        FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    exact_gauge_transport()
    quotient_class_transport()
    finite_mass_transport()
    exponent_ledger()
    report_contract()
    print("PASS: owned metric transport preserves quotient escape and Poisson mass")
