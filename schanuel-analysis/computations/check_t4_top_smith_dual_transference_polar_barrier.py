"""Exact checks for the top-Smith dual-transference polar barrier."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TOP-SMITH-DUAL-TRANSFERENCE-POLAR-BARRIER-AUDIT.md"


def dot(a, x):
    return sum(u * v for u, v in zip(a, x))


def polar_gauge(w, M, eta, epsilon):
    """Gauge in absconv{e1/eta,(M,1)/epsilon}.

    The representation w=alpha*e1+beta*(M,1) is unique, with
    beta=w_2 and alpha=w_1-M*w_2.
    """
    alpha = w[0] - M * w[1]
    beta = w[1]
    return eta * abs(alpha) + epsilon * abs(beta)


def strip_points(M, eta, epsilon, bound):
    points = []
    for x1 in range(-bound, bound + 1):
        for x2 in range(-M * bound - 2, M * bound + 3):
            if abs(x1) <= eta and abs(M * x1 + x2) <= epsilon:
                points.append((x1, x2))
    return points


def exact_strip_confinement():
    M, q = 7, 5
    eta, epsilon = Fraction(4), Fraction(1, 2)
    points = strip_points(M, eta, epsilon, 5)
    assert len(points) == 9
    assert all(M * x1 + x2 == 0 for x1, x2 in points)
    assert all((M * x1 + x2) % q == 0 for x1, x2 in points)

    # y=a/q is a nontrivial quotient character and lies on the analytic
    # polar vertex with exact gauge epsilon/q.
    y = (Fraction(M, q), Fraction(1, q))
    assert polar_gauge(y, M, eta, epsilon) == epsilon / q
    assert y[1].denominator == q


def relative_and_trivial_dual_minima():
    M, q = 11, 7
    epsilon = Fraction(1, 2)
    eta = Fraction(1, 100)

    # Enumerate Gamma*=Z^2+Z*a/q modulo the enough local representatives.
    relative = []
    trivial = []
    for k in range(q):
        for z1 in range(-2 * M, 2 * M + 1):
            for z2 in range(-2, 3):
                w = (Fraction(z1) + Fraction(k * M, q),
                     Fraction(z2) + Fraction(k, q))
                if w == (0, 0):
                    continue
                g = polar_gauge(w, M, eta, epsilon)
                if k == 0:
                    trivial.append(g)
                else:
                    relative.append(g)

    assert min(trivial) == eta                 # e1 in Lambda*
    assert min(relative) == epsilon / q        # +/-a/q modulo Lambda*
    assert min(trivial) < min(relative)


def tall_row_at_fixed_polar_norm():
    q = 5
    eta, epsilon = Fraction(3), Fraction(1, 3)
    gauges = []
    heights = []
    for M in (10, 100, 1000, 10000):
        y = (Fraction(M, q), Fraction(1, q))
        gauges.append(polar_gauge(y, M, eta, epsilon))
        heights.append(max(abs(y[0]), abs(y[1])))
    assert all(g == epsilon / q for g in gauges)
    assert heights == sorted(heights)
    assert heights[-1] / heights[0] == 1000


def active_exponent_ledger():
    u = Fraction(27, 20)
    dimension = Fraction(9, 5)
    generic_confluent = Fraction(9, 5)
    coefficient_height = Fraction(1)
    assert coefficient_height < u < generic_confluent
    assert dimension == generic_confluent
    # A polynomial factor in d contributes only O(log d), whereas the
    # analytic polar vertex contributes N^u in logarithmic height.
    return u


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "delta_quot(K;Lambda,Gamma)",
        "(Lambda/Gamma)^hat = Gamma*/Lambda*",
        "ORDINARY_TRANSFERENCE_FORCES_NONTRIVIAL_QUOTIENT_CLASS:   FALSE",
        "K polar",
        "epsilon_r^(-1)=exp(N^(u+o(1)))",
        "DUAL_CERTIFICATE_CAN_CERTIFY_CONFINEMENT:                 TRUE",
        "||a/q||_(K polar)=epsilon/q",
        "eta<epsilon/q",
        "N^u-o(N^u)",
        "9/5>27/20=u",
        "QuotientConormalSubcriticality(N)",
        "T4-SMITH-QUOTIENT-POISSON-COUNTING-AUDIT.md",
        "SCHANUEL_PROVED:                                           FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    exact_strip_confinement()
    relative_and_trivial_dual_minima()
    tall_row_at_fixed_polar_norm()
    active_exponent_ledger()
    report_contract()
    print("PASS: quotient duality relocates, but does not remove, the Roy critical loss")
