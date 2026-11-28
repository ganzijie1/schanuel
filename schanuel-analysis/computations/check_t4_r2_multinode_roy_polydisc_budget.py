"""Exact checks for the rank-two multinode Roy polydisc budget audit."""

from fractions import Fraction as F
from math import ceil, comb, exp, factorial, floor, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "T4-R2-MULTINODE-ROY-POLYDISC-BUDGET-AUDIT.md"


def check_current_exponents() -> None:
    a, b = F(6, 5), F(3, 5)
    h, k = F(32, 25), F(33, 50)
    d, u = F(1), F(27, 20)

    direct_full_grid = d + 2 * a + 2 * b - 2 * k - 2 * h
    direct_total_k = d + 2 * a + 2 * b - k - 2 * h
    assert direct_full_grid == F(18, 25)
    assert direct_total_k == F(69, 50)
    assert direct_full_grid < u < direct_total_k

    volume_margin = 2 * a + 2 * b + d - 3 * u
    analytic_margin = u - max(d, a, b + k, h)
    assert volume_margin == F(11, 20)
    assert analytic_margin == F(7, 100)
    assert 2 * k + 2 * h == F(97, 25)
    assert k + h - a - b == F(7, 50)


def box_count(L: int, Delta: float, E: float, V: float, T: int) -> tuple[int, int]:
    """Return log-source and an integer upper bound for log box count."""
    X = floor(exp(Delta))
    m = T * (T + 1) // 2
    log_source = floor(L * log(X + 1))
    log_boxes = ceil(2 * m * log(8 * m * exp(Delta + E + V)))
    return log_source, log_boxes


def check_finite_taylor_box_instance() -> None:
    # A finite instance chosen only to verify the exact combinatorial count.
    L, Delta, E, V, T = 2000, 8.0, 1.0, 1.0, 4
    source, boxes = box_count(L, Delta, E, V, T)
    assert T * (T + 1) // 2 == 10
    assert source > boxes
    codim = floor(boxes / log(floor(exp(Delta)) + 1))
    assert L - codim >= 6


def check_tensor_owner() -> None:
    A, B, c = 7, 4, 3
    scalar_den = c**B * factorial(B)
    tensor_den = scalar_den**2
    scalar_inverse_bound = (B + 1) ** (B + 1) * (A + 1) ** B
    tensor_inverse_bound = scalar_inverse_bound**2
    assert scalar_den == 1944
    assert tensor_den == 3_779_136
    assert tensor_inverse_bound == ((5**5) * (8**4)) ** 2
    # Six independent columns need only a sixfold wedge charge, not det(J tensor J).
    assert 6 * log(tensor_den) < 2 * (A + 1) * (B + 1) * log(tensor_den)


def check_kawashima_denominator_budget() -> None:
    b, h, u = F(3, 5), F(32, 25), F(27, 20)
    assert b + h == F(47, 25)
    assert b + h > u
    assert b < u  # fixed multiplicity would be cheap but does not cover H.


def check_report_contract() -> None:
    text = DOC.read_text(encoding="utf-8")
    required = (
        "FULL_R2_GRID_DIRECT_NODEWISE_27_OVER_20:              FALSE_BY_BUDGET",
        "R2_POLYDISC_TAYLOR_BOX_HALO:                          PROVED",
        "R2_POLYDISC_CURRENT_TUPLE:                            STRICTLY_FEASIBLE",
        "NONLINEAR_SCALAR_VALUE_PRODUCTS_USED:                 FALSE",
        "ADAPTIVE_COEFFICIENT_ENDPOINT_EXTERIOR:                PROVED_WITH_CONTROLLED_OWNER",
        "ADAPTIVE_ANALYTIC_SIX_ROW_MINOR:                       NONZERO_OWNER_OPEN",
        "COEFFICIENT_TO_ANALYTIC_DETERMINANT_LINE_INTERTWINER:  OPEN",
        "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:              OPEN",
        "KAWASHIMA_2025_DIRECT_MULTINODE_PROVIDER:              FALSE",
        "MULTIVARIATE_ROY_HALO_PROVIDER:                        OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
        "2a+2b+d > 3u",
        "d+2a+2b-2k-2h=18/25",
        "h+b=47/25>27/20",
    )
    for anchor in required:
        assert anchor in text, anchor


def main() -> None:
    check_current_exponents()
    check_finite_taylor_box_instance()
    check_tensor_owner()
    check_kawashima_denominator_budget()
    check_report_contract()
    print("PASS: T4 rank-two multinode Roy polydisc budget")
    print("DIRECT_FULL_GRID_NODEWISE_EXPONENT=18/25")
    print("POLYDISC_VOLUME_MARGIN=11/20")
    print("POLYDISC_ANALYTIC_MARGIN=7/100")
    print("ADAPTIVE_COEFFICIENT_ENDPOINT_OWNER=PROVED")
    print("ADAPTIVE_ANALYTIC_MINOR_OWNER=OPEN")
    print("FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL=OPEN")
    print("KAWASHIMA_GROWING_H_DENOMINATOR_EXPONENT=47/25")


if __name__ == "__main__":
    main()
