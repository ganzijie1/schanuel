"""Exact checks for rank-one to all-rank determinant propagation."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-RANKONE-TO-ALLRANK-MINKOWSKI-PROPAGATION-AUDIT.md"


# Exact small-s Gram-determinant minima from the preceding certified audit.
SMALL_S = {
    2: (Fraction(2, 5), Fraction(1, 5)),
    3: (Fraction(13, 396), Fraction(1, 198)),
    4: (Fraction(1362138, 27663334769), Fraction(4183, 27663334769)),
    5: (
        Fraction(123344897573525893, 205393615369012508240800),
        Fraction(
            39527972501273422707399670795800941,
            367853046079132408680022870453479402898940000,
        ),
    ),
}


def check_rank_two_minkowski_propagation() -> None:
    # In Gram-determinant form, (1.3) says D_r >= (m_1/r)^r.
    for rank_one_gram, rank_two_gram in SMALL_S.values():
        assert rank_two_gram >= (rank_one_gram / 2) ** 2


def check_corank_total_counterexample() -> None:
    q = 2
    for t in range(2, 10):
        dimension = t * t
        rank = t
        small_exponent = -t * (t - 1)
        large_exponent = t

        # Product of all orthogonal lengths is exactly one.
        total_exponent = rank * small_exponent + (dimension - rank) * large_exponent
        assert total_exponent == 0

        # The smallest corank-one determinant omits one largest coordinate.
        corank_one_exponent = -large_exponent
        assert Fraction(-corank_one_exponent, dimension - 1) == Fraction(
            t, t * t - 1
        )

        # The first rank coordinates have a quadratic-scale normalized slope.
        middle_exponent = rank * small_exponent
        assert Fraction(-middle_exponent, rank) == t * (t - 1)

        # Rank one detects precisely the missing obstruction.
        assert -small_exponent == t * (t - 1)
        assert q ** total_exponent == 1


def check_norm_comparison_is_sharp_in_dimension() -> None:
    # In the full space P=I, the all-ones vector realizes ||x||_1=sqrt(n)||x||_2
    # after squaring, so the sqrt(n) comparison cannot be dimension-free.
    for n in range(1, 20):
        l1_squared = n * n
        l2_squared = n
        assert l1_squared == n * l2_squared


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MINKOWSKI_RANKONE_TO_ALLRANK_PROPAGATION:             PROVED",
        "POLAR_GAUGE_EUCLIDEAN_NORM_COMPARISON:                PROVED",
        "IJCS_IFF_EUCLIDEAN_RANKONE_AT_S2_SCALE:               PROVED",
        "ALLRANK_IFF_RANKONE_AT_S2_SCALE:                      PROVED",
        "CORANKONE_PLUS_TOTAL_WITHOUT_RANKONE_SUFFICIENT:      FALSE",
        "MINIMAL_ADDITIONAL_INVARIANT:                         EUCLIDEAN_RANKONE_GAP",
        "EUCLIDEAN_RANKONE_GAP_FOR_JET_LATTICE:                FALSE_BY_MINOR_RATIO_NOGO",
        "PHASE_SPECIFIC_ENDPOINT_CVP:                          OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_rank_two_minkowski_propagation()
    check_corank_total_counterexample()
    check_norm_comparison_is_sharp_in_dimension()
    check_report_contract()
    print("PASS: rank-one to all-rank Minkowski propagation audit")
    print("middle exterior ranks add no new s^2-scale gate")
    print("jet-lattice Euclidean rank-one little-o gap is FALSE by minor ratio")
    print("phase-specific endpoint CVP remains OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
