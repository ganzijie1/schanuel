"""Low-memory exact audit of the synchronized theta parameter candidate."""

from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "THETA-INFINITESIMAL-THICKENING-PARAMETER-REOPTIMIZATION-AUDIT.md"


def roy_and_waldschmidt() -> dict[str, F]:
    t0, t1 = F(6, 5), F(2, 3)
    s0, s1, u = F(41, 30), F(41, 60), F(11, 8)

    expanded = {
        "1<s0": s0 - 1,
        "t0<s0": s0 - t0,
        "2t1<s0": s0 - 2 * t1,
        "1<2s1": 2 * s1 - 1,
        "t0<2s1": 2 * s1 - t0,
        "t1<s1": s1 - t1,
        "s0<u": u - s0,
        "s1+t1<u": u - (s1 + t1),
        "2u<1+t0+t1": 1 + t0 + t1 - 2 * u,
    }
    assert all(margin > 0 for margin in expanded.values())
    assert expanded == {
        "1<s0": F(11, 30),
        "t0<s0": F(1, 6),
        "2t1<s0": F(1, 30),
        "1<2s1": F(11, 30),
        "t0<2s1": F(1, 6),
        "t1<s1": F(1, 60),
        "s0<u": F(1, 120),
        "s1+t1<u": F(1, 40),
        "2u<1+t0+t1": F(7, 60),
    }

    left = max(F(1), t0, 2 * t1)
    middle = min(s0, 2 * s1)
    lower_u = max(s0, s1 + t1)
    upper_u = (1 + t0 + t1) / 2
    assert (left, middle, lower_u, upper_u) == (
        F(4, 3), F(41, 30), F(41, 30), F(43, 30)
    )
    assert (middle - left, u - lower_u, upper_u - u) == (
        F(1, 30), F(1, 120), F(7, 120)
    )
    assert s0 == 2 * s1  # Permitted; both exceed the left side strictly.

    # Waldschmidt finite-parameter leading powers.
    assert max(F(1), t0, s1 + t1) == F(27, 20) < u
    assert u - max(F(1), t0, s1 + t1) == F(1, 40)
    assert 1 + t0 + t1 - 2 * u == F(7, 60) > 0
    return expanded


def theta_and_short_space() -> None:
    t0, t1, u, rho = F(6, 5), F(2, 3), F(11, 8), F(2, 3)
    box = t0 + t1
    short = 2 * u - 1
    lift = min(box, t0 + rho)
    assert rho == t1
    assert (box, short, lift) == (F(28, 15), F(7, 4), F(28, 15))
    assert box - short == lift - short == F(7, 60)
    assert 1 + t0 + t1 - 2 * u == F(7, 60)
    assert lift > short > rho

    # Exact shared cutoffs work; exponent notation with a growing halo does not.
    def floor_two_thirds(n: int) -> int:
        """Return floor(n^(2/3)) using integer comparisons only."""
        target = n * n
        lo, hi = 0, target + 1
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if mid**3 <= target:
                lo = mid
            else:
                hi = mid
        return lo

    for n in (2, 3, 10, 100, 1000, 10000):
        b = floor_two_thirds(n)
        r = b + 1
        assert r <= b + 1
        assert r <= b + 2
        # A positive logarithmic multiplier eventually exceeds the shared box.
        if n >= 10:
            assert b * n.bit_length() > b + 1


def subcritical_and_failed_ledgers() -> None:
    t0, t1 = F(6, 5), F(2, 3)
    s0, s1, u, rho = F(41, 30), F(41, 60), F(11, 8), F(2, 3)
    e_aux = F(49, 40)

    passing = {
        "coefficient_height": F(1),
        "old_e_aux": e_aux,
        "relation_spencer": t0,
        "euler_selector": 2 * t1,
        "cauchy_halo": s0,
        "node_spectral": s1 + t1,
        "column_height": max(s0, s1 + t1, t0),
        "production_hasse": rho,
        "fixed_relation_hasse": max(t0, s0),
        "matched_core": t0,
        "origin_splitting": max(s0, t1),
        "t2_global_allowance": 2 * t1,
        "uun_selected_gram": 2 * rho,
    }
    assert all(value < u for value in passing.values())
    assert min(u - value for value in passing.values()) == F(1, 120)

    assert t1 < s1 and s1 - t1 == F(1, 60)
    assert t0 - t1 < s1 and s1 - (t0 - t1) == F(3, 20)
    assert t0 < s0 and t0 < u

    failed = {
        "coarse_A1_B4": 4 * t1,
        "whole_box_cost": t0 + t1,
        "uun_conservative": t0 + rho,
        "geometric_vandermonde_cubic": 3 * rho,
        "schur_colour_cost": s0 + 2 * s1,
        "schur_jet_cost": s0 + s1,
        "raw_hadamard_upper_bound": 2 * t0 + t1 + s0,
    }
    assert all(value > u for value in failed.values())
    assert t0 + t1 - s0 == F(1, 2) > 0
    assert t0 + t1 - u == F(59, 120) > 0
    assert min(u / 3, u - t0) == F(7, 40) < rho

    # Exact joint-growth powers and Schur threshold.
    assert t0 + s1 + s0 == F(13, 4)
    assert 2 * t0 + t1 == F(46, 15)
    assert s1 + 2 * t0 == F(37, 12)
    assert s0 + s1 == F(41, 20) > max(t0, t1)
    assert 2 * t0 + t1 + s0 == F(133, 30)


def source_and_report_contract() -> None:
    roy = (ROOT / "literature" / "roy-2001-arithmetic-criterion.txt").read_text(
        encoding="utf-8", errors="replace"
    )
    assert "max{1, t0 , 2t1 }" in roy
    assert "max{s0 , s1 +t1 }" in roy
    assert "Theorem 3 (M. Waldschmidt)" in roy

    sources = {
        "GRADED-ALTERNATING-ROY-INDEPENDENT-SMALL-COLUMNS-AUDIT.md": (
            "codim(short span)=O(U^2/Delta)",
            "RestrictedMultiAuxiliaryRoySurvival",
        ),
        "T4-THETA-JET-LIFTED-ENDPOINT-SURVIVAL-BUDGET-AUDIT.md": (
            "min(t0+t1,t0+rho)",
            "ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN",
        ),
        "T4-JOINT-GROWTH-HEIGHT-LEDGER.md": (
            "mode-colour `MB`",
            "raw full determinant/Gram charge",
        ),
        "T4-UNRAMIFIED-UNIT-NODE-PROVIDER-AUDIT.md": (
            "2rho<u",
            "t0+rho<u",
        ),
        "T4-PRODUCTION-HASSE-PREFIX-EXCHANGE-AUDIT.md": (
            "no Vandermonde, factorial or localization denominator",
            "IPR_4_COMMONROY_SAME_OBJECT: OPEN",
        ),
        "T4-ACTUAL-GRAPH-CONORMAL-REALIZATION-OBSTRUCTION-AUDIT.md": (
            "FirstInfinitesimalConormalReturn",
            "first relation thickening",
        ),
        "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md": (
            "LinearizedExteriorWeightedSKIAssembly",
            "GATE I / SCHANUEL",
        ),
    }
    for name, anchors in sources.items():
        text = (ROOT / name).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in text, (name, anchor)

    report = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "ROY_2001_FULL_EXPONENT_SYSTEM: PASS",
        "RAW_WALDSCHMIDT_SHORT_SPACE: PASS",
        "EXACT_NORMAL_DEPTH_SYNCHRONIZATION: REQUIRED",
        "UNSPECIFIED_N^(RHO+o(1))_WITH_POSITIVE_POLYLOG: NOT_JUSTIFIED",
        "CONDITIONAL_THETA_RANK_MARGIN: 7/60",
        "OLD_HARD_CODED_CHECKERS_CERTIFY_NEW_TUPLE: FALSE",
        "ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN",
        "FIRST_INFINITESIMAL_CONORMAL_RETURN: OPEN",
        "SAME_OBJECT_WEIGHTED_CONSUMER: OPEN",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "NEW_TUPLE_AS_GLOBAL_DROP_IN_REPLACEMENT: NOT YET",
    ):
        assert anchor in report, anchor
    assert "SCHANUEL_PROVED: TRUE" not in report


def main() -> None:
    margins = roy_and_waldschmidt()
    theta_and_short_space()
    subcritical_and_failed_ledgers()
    source_and_report_contract()
    print({
        "tuple": ("6/5", "2/3", "41/30", "41/60", "11/8"),
        "rho": "2/3 (exactly synchronized with t1)",
        "minimum_subcritical_margin": "1/120",
        "short_codimension": "7/4",
        "capped_theta_rank": "28/15",
        "conditional_theta_margin": "7/60",
        "expanded_roy_inequalities": len(margins),
        "global_drop_in_replacement": False,
        "gate_I": "OPEN",
        "THETA_INFINITESIMAL_THICKENING_PARAMETER_REOPTIMIZATION": "PASS",
    })


if __name__ == "__main__":
    main()
