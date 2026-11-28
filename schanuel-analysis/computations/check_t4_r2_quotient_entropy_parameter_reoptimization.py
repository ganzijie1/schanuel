"""Exact rational LP checks for rank-two quotient-entropy reoptimization."""

from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path

from sympy import Rational
from sympy.solvers.simplex import linprog


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-QUOTIENT-ENTROPY-PARAMETER-REOPTIMIZATION-AUDIT.md"

NAMES = ("a", "b", "h", "k", "u")
TUPLE = {"a": F(1), "b": F(7, 15), "h": F(16, 15), "k": F(8, 15), "d": F(1), "u": F(17, 15)}


def primitive_margins(values: dict[str, F]) -> dict[str, F]:
    a, b, h, k, d, u = (values[name] for name in ("a", "b", "h", "k", "d", "u"))
    return {
        "h-d": h - d,
        "h-a": h - a,
        "h-2b": h - 2 * b,
        "2k-d": 2 * k - d,
        "2k-a": 2 * k - a,
        "k-b": k - b,
        "u-h": u - h,
        "u-b-k": u - b - k,
        "d+a+b-2u": d + a + b - 2 * u,
        "quotient": 2 * a + b + d - 3 * u,
        "sampling": k + h - a - b,
        "half_rank": a + b - u,
        "u-2k": u - 2 * k,
        "u-2b": u - 2 * b,
        "u-a": u - a,
        "u-d": u - d,
        "b": b,
    }


def check_tuple_margins() -> None:
    margins = primitive_margins(TUPLE)
    expected = {
        "h-d": F(1, 15),
        "h-a": F(1, 15),
        "h-2b": F(2, 15),
        "2k-d": F(1, 15),
        "2k-a": F(1, 15),
        "k-b": F(1, 15),
        "u-h": F(1, 15),
        "u-b-k": F(2, 15),
        "d+a+b-2u": F(3, 15),
        "quotient": F(1, 15),
        "sampling": F(2, 15),
        "half_rank": F(5, 15),
        "u-2k": F(1, 15),
        "u-2b": F(3, 15),
        "u-a": F(2, 15),
        "u-d": F(2, 15),
        "b": F(7, 15),
    }
    assert margins == expected
    assert min(margins.values()) == F(1, 15)

    a, b, h, k, d, u = (TUPLE[name] for name in ("a", "b", "h", "k", "d", "u"))
    assert 2 * a + 2 * b + d - 3 * u == F(8, 15)
    assert 2 * a + b == F(37, 15)
    assert 3 * u - d == F(36, 15)
    assert 2 * a + 2 * b == F(44, 15)
    assert u - max(d, a, b + k, h) == F(1, 15)
    assert (d + a + b) / 2 - u == F(1, 10)
    assert d + 2 * a + 2 * b - 2 * k - 2 * h == F(11, 15)
    assert F(11, 15) < u


def lp_rows() -> list[tuple[list[int], int, str]]:
    # Each row is const + coeffs dot (a,b,h,k,u) >= epsilon.
    return [
        ([0, 0, 1, 0, 0], -1, "h-d"),
        ([-1, 0, 1, 0, 0], 0, "h-a"),
        ([0, -2, 1, 0, 0], 0, "h-2b"),
        ([0, 0, 0, 2, 0], -1, "2k-d"),
        ([-1, 0, 0, 2, 0], 0, "2k-a"),
        ([0, -1, 0, 1, 0], 0, "k-b"),
        ([0, 0, -1, 0, 1], 0, "u-h"),
        ([0, -1, 0, -1, 1], 0, "u-b-k"),
        ([1, 1, 0, 0, -2], 1, "d+a+b-2u"),
        ([2, 1, 0, 0, -3], 1, "quotient"),
        ([-1, -1, 1, 1, 0], 0, "sampling"),
        ([1, 1, 0, 0, -1], 0, "half_rank"),
        ([0, 0, 0, -2, 1], 0, "u-2k"),
        ([0, -2, 0, 0, 1], 0, "u-2b"),
        ([-1, 0, 0, 0, 1], 0, "u-a"),
        ([0, 0, 0, 0, 1], -1, "u-d"),
        ([0, 1, 0, 0, 0], 0, "b"),
    ]


def check_exact_simplex_optimum() -> None:
    rows = lp_rows()
    # Convert const+c.x >= eps into -c.x+eps <= const.
    A = [[-Rational(value) for value in coeffs] + [Rational(1)] for coeffs, _, _ in rows]
    bounds = [Rational(constant) for _, constant, _ in rows]
    optimum, solution = linprog(
        [0, 0, 0, 0, 0, -1],
        A,
        bounds,
        bounds=[(0, None)] * 5 + [(None, None)],
    )
    assert optimum == -Rational(1, 15)
    assert solution == [
        Rational(1),
        Rational(7, 15),
        Rational(16, 15),
        Rational(8, 15),
        Rational(17, 15),
        Rational(1, 15),
    ]


def check_dual_certificate() -> None:
    selected = {
        "h-a": 4,
        "2k-d": 1,
        "k-b": 2,
        "u-h": 4,
        "quotient": 2,
        "u-2k": 2,
    }
    coefficient_sum = [0] * 5
    constant_sum = 0
    weight_sum = 0
    rows = {name: (coeffs, constant) for coeffs, constant, name in lp_rows()}
    for name, weight in selected.items():
        coeffs, constant = rows[name]
        coefficient_sum = [old + weight * value for old, value in zip(coefficient_sum, coeffs)]
        constant_sum += weight * constant
        weight_sum += weight
    assert coefficient_sum == [0, 0, 0, 0, 0]
    assert constant_sum == 1
    assert weight_sum == 15


def check_scope_boundaries() -> None:
    a, b, h, k, _, u = (TUPLE[name] for name in ("a", "b", "h", "k", "d", "u"))
    assert a + b > h  # whole-origin Hermite remains unavailable
    assert 3 * k > u  # full geometric packet remains supercritical
    assert h + b > u  # growing Kawashima multiplicity remains supercritical


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "R2_QUOTIENT_ENTROPY_REOPTIMIZED_REGION:               NONEMPTY",
        "EXACT_REOPTIMIZED_TUPLE:                              (1,7/15,16/15,8/15,1,17/15)",
        "MAXIMUM_COMMON_ACTIVE_SLACK:                          1/15",
        "QUOTIENT_ENTROPY_MARGIN:                              1/15",
        "GLOBAL_POLYDISC_VOLUME_MARGIN:                        8/15",
        "SAMPLING_CAPACITY_MARGIN:                             2/15",
        "HALF_RANK_MARGIN:                                     1/3",
        "SELECTED_RELATION_ENDPOINT_COSTS:                     STRICTLY_SUBCRITICAL",
        "PRESCRIBED_QUOTIENT_CLASS_COVERING:                   OPEN",
        "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN",
        "MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_tuple_margins()
    check_exact_simplex_optimum()
    check_dual_certificate()
    check_scope_boundaries()
    check_report_contract()
    print("T4_R2_QUOTIENT_ENTROPY_PARAMETER_REOPTIMIZATION=PASS")
    print("EXACT_REOPTIMIZED_TUPLE=(1,7/15,16/15,8/15,1,17/15)")
    print("MAXIMUM_COMMON_ACTIVE_SLACK=1/15")
    print("QUOTIENT_ENTROPY_MARGIN=1/15")
    print("GLOBAL_POLYDISC_VOLUME_MARGIN=8/15")
    print("PRESCRIBED_QUOTIENT_CLASS_COVERING=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
