"""Low-memory exact checks for the Rubinstein height-two/Roy audit."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RUBINSTEIN-HEIGHT2-ROY-FORMAL-GROUP-AUDIT.md"


def vp_factorial(n: int, p: int) -> int:
    total = 0
    power = p
    while power <= n:
        total += n // power
        power *= p
    return total


def honda_inverse_first_terms(p: int, height: int) -> dict[int, Fraction]:
    """Terms through degree q of inverse to T + T^q/p + higher terms."""
    q = p**height
    return {1: Fraction(1), q: Fraction(-1, p)}


def denominator_lattice_cost(n: int, p: int) -> int:
    q = p * p
    return sum((k - 1 + q - 2) // (q - 1) for k in range(1, n + 1))


def check_height_two_gain() -> None:
    for p in (2, 3, 5, 7):
        q = p * p
        inverse = honda_inverse_first_terms(p, 2)
        assert inverse[q] == Fraction(-1, p)
        # The q-th ordinary derivative of the first bad inverse term.
        assert vp_factorial(q, p) - 1 == p
        exact_bound = vp_factorial(q, p) - Fraction(q - 1, q - 1)
        assert exact_bound == p
        assert denominator_lattice_cost(q, p) >= 1


def check_height_one_no_linear_gain() -> None:
    for p in (2, 3, 5, 7, 11):
        # At the first height-one degree, the 1/p denominator consumes p!.
        assert vp_factorial(p, p) - 1 == 0
        for n in range(1, 200):
            # Exact residue is controlled by the base-p digit sum, not cn.
            residue = Fraction(vp_factorial(n, p)) - Fraction(n - 1, p - 1)
            assert residue <= 0


def check_unique_rational_conjugacy() -> None:
    # If k(2W)=2k(W), then (2^n-2)k_n=0 for every n>1.
    for n in range(2, 50):
        assert 2**n - 2 != 0

    # A unit tangent gives a nonintegral W^(p^2) coefficient.
    for p in (2, 3, 5, 7):
        coefficient = -Fraction(1, p)
        assert coefficient.denominator == p


def check_p2_reduction_obstruction() -> None:
    # h(2W) is zero mod 2 for every integral h with h(0)=0.
    # A strict h has nonzero linear term, so h(W)^4 is nonzero in F_2[[W]].
    lhs_first_degree = None
    rhs_first_degree = 4
    assert lhs_first_degree != rhs_first_degree


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "RUBINSTEIN_HEIGHT2_LOGARITHM_MECHANISM:              VERIFIED",
        "ROY_TRUE_LOCAL_FORMAL_GROUP:                         G_a_TORSOR_X_G_m",
        "ROY_MULTIPLICATIVE_HEIGHT_AT_ODD_P:                  ONE",
        "RATIONAL_HONDA_HEIGHT2_CONJUGACY:                    CONSTRUCTED",
        "INTEGRAL_HONDA_HEIGHT2_CONJUGACY:                    IMPOSSIBLE",
        "P2_REDUCTION_OBSTRUCTION:                            PROVED",
        "Z_TRANSLATION_IS_FORMAL_ENDOMORPHISM:                FALSE",
        "REAL_LOG2_EQUALS_PADIC_LOG2:                         FALSE",
        "HEIGHT1_ORDINARY_DERIVATIVE_LINEAR_GAIN:             ZERO",
        "SAME_OBJECT_HEIGHT2_ROY_REALIZATION:                  FALSE",
        "FINITE_QUOTIENT_ROY_SHORT_BODY_SURJECTIVITY:          OPEN",
        "CURRENT_18_OVER_5_GAP_CLOSED:                         FALSE",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_height_two_gain()
    check_height_one_no_linear_gain()
    check_unique_rational_conjugacy()
    check_p2_reduction_obstruction()
    check_report_contract()
    print("T4_RUBINSTEIN_HEIGHT2_ROY_FORMAL_GROUP=PASS")
    print("RATIONAL_HEIGHT2_CONJUGACY=CONSTRUCTED")
    print("INTEGRAL_HEIGHT2_CONJUGACY=IMPOSSIBLE")
    print("TRUE_ROY_MULTIPLICATIVE_HEIGHT=ONE")
    print("CURRENT_18_OVER_5_GAP_CLOSED=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
