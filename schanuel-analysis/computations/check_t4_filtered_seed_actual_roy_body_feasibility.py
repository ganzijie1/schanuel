"""Checks for the literal Z^r K_3 block in the active Roy body."""

from __future__ import annotations

from fractions import Fraction
from math import exp, factorial, floor, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-SEED-ACTUAL-ROY-BODY-FEASIBILITY-AUDIT.md"


def p0(z: float) -> float:
    return z**3 + 3 * z**2 + 15 * z + 21


def p1(z: float) -> float:
    return -10 * z**3 - 15 * z**2 - 12


def p2(z: float) -> float:
    return -4 * z**3 + 6 * z**2 + 15 * z - 9


def pdag_on_curve(z: float) -> float:
    w = exp(z)
    return p0(z) + p1(z) * w + p2(z) * w**2


def jet_at_origin(h: int) -> int:
    # Sum c_(i,j) (h)_i j^(h-i), in j-major/i-major order.
    coefficients = [
        [21, 15, 3, 1],
        [-12, 0, -15, -10],
        [-9, 15, 6, -4],
    ]
    total = 0
    for j, block in enumerate(coefficients):
        for i, coefficient in enumerate(block):
            if i <= h:
                total += coefficient * factorial(h) // factorial(h - i) * j ** (h - i)
    return total


def check_active_exponents_and_empty_interval() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert u - t0 == Fraction(3, 20)
    assert u > t0
    assert s1 > 0
    assert s0 < u
    assert t1 < s1

    # A finite model with T>A+3 has no r satisfying T-6<=r<=A-3.
    for A, T in ((20, 24), (100, 110), (1000, 1200)):
        assert T > A + 3
        assert not any(T - 6 <= r <= A - 3 for r in range(T + 1))


def check_seed_order_and_actual_nodes() -> None:
    assert [jet_at_origin(h) for h in range(6)] == [0] * 6
    assert jet_at_origin(6) == -318

    # Both one-step Roy nodes are already nonzero for the literal seed.
    z2, z3 = log(2), log(3)
    assert -0.112 < pdag_on_curve(z2) < -0.110
    assert -2.914 < pdag_on_curve(z3) < -2.911
    assert z2 < 1 < z3


def check_large_real_node_lower_bound() -> None:
    # The report proves this symbolically for every z>=6.  Check a dense
    # deterministic mesh and the active maximum-node form independently.
    for k in range(0, 401):
        z = 6 + k / 20
        assert abs(p2(z)) >= 2 * z**3
        assert abs(p1(z)) <= 37 * z**3
        assert abs(p0(z)) <= 40 * z**3
        assert abs(pdag_on_curve(z)) >= z**3 * exp(2 * z)

    for M in (10, 20, 40):
        z = M * log(2)
        assert z >= 6
        for r in (1, 5, 20):
            q = z**r * abs(pdag_on_curve(z))
            assert log(q) >= (r + 3) * log(z) + 2 * z - 1e-10


def check_polynomial_relaxation_cannot_help() -> None:
    # At z=log(3), the target grows like exp(c r), whereas every polynomial
    # dilation of an exp(-N^u) halo still tends to zero.
    c = log(log(3))
    assert c > 0
    for N in (10**3, 10**4, 10**5):
        u = 27 / 20
        r = floor(N**u / log(N)) - 6
        lower_log = log(abs(pdag_on_curve(log(3)))) + r * c
        allowed_log = 100 * log(N) - N**u
        assert lower_log > allowed_log


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ACTUAL_ROY_COEFFICIENT_BOX_RECONSTRUCTED:              PROVED",
        "ACTUAL_ROY_NODE_SCALE_RECONSTRUCTED:                   PROVED",
        "FILTER_DEPTH_VERSUS_Z_DEGREE_INTERVAL:                 EMPTY",
        "ACTIVE_DEGREE_GAP_EXPONENT:                            3/20",
        "LOG3_NODE_LITERAL_TARGET_SMALL:                        FALSE",
        "MAX_REAL_NODE_LITERAL_TARGET_SMALL:                    FALSE",
        "POLYNOMIAL_DILATION_REPAIRS_LITERAL_BLOCK:             FALSE",
        "LITERAL_ZR_K3_IS_ACTUAL_ROY_SMALL_OWNER:               FALSE",
        "SCHANUEL_PROVED:                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_active_exponents_and_empty_interval()
    check_seed_order_and_actual_nodes()
    check_large_real_node_lower_bound()
    check_polynomial_relaxation_cannot_help()
    check_report_contract()
    print("FILTERED_SEED_ACTUAL_ROY_BODY_FEASIBILITY=PASS")
    print("FILTER_DEPTH_DEGREE_INTERVAL=EMPTY; GAP_EXPONENT=3/20")
    print("LOG3_NODE_SMALLNESS=FALSE")
    print("MAX_REAL_NODE_GROWTH=EXP(+THETA(N^(27/20)))")
    print("POLYNOMIAL_DILATION_REPAIR=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
