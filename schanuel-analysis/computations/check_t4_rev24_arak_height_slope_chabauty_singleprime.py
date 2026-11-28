#!/usr/bin/env python3
"""Exact checks for the rev24 Arakelov/height/Chabauty route audit."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require_markers(filename, markers):
    text = (ROOT / filename).read_text(encoding="utf-8")
    for marker in markers:
        assert marker in text, (filename, marker)


def current_route_contract():
    require_markers(
        "T4-REV24-ARAK-HEIGHT-SLOPE-CHABAUTY-SINGLEPRIME-AUDIT.md",
        [
            "document_id: XIyxd9hcPoYqpBxPBfYcEELdnIg",
            "revision_id: 24",
        ],
    )
    require_markers(
        "T4-SINGLE-PRIME-CONFLUENT-HIGH-PRECISION-PAIRING-AUDIT.md",
        [
            "SINGLE-PRIME PAIRED RANK 2r:                         PROVED ALGEBRAICALLY",
            "SHARED 2r-HALO HASSE RETURN:                         UNIMODULAR",
            "ACTUAL WEIGHTED-T2 GRAM PULLBACK:                    OPEN",
        ],
    )
    require_markers(
        "T4-HIGH-PRECISION-HALO-WEIGHTED-T2-GRAM-PULLBACK-AUDIT.md",
        [
            "MINIMAL EXTRA DATUM:                                 CROSS PAIRING / PROJECTED HALO MAP",
            "HIGH-PRECISION T4--WEIGHTED-T2 METRIC BRIDGE:        OPEN",
        ],
    )
    require_markers(
        "T4-SAME-OBJECT-ARAK-SATURATION-ACTUAL-METRIC-BRIDGE-AUDIT.md",
        [
            "LITERAL_T4_SCALAR_SATURATION_IDENTITY:              PROVED",
            "ROY_T2_EXACT_METRIC_COMPARISON:                      OPEN",
        ],
    )
    require_markers(
        "T4-BOST-SLOPE-ACTUAL-JET-KERNEL-AUDIT.md",
        [
            "BOST_CONTROLS_DEGREE_OF_E_OVER_F:                    TRUE",
            "BOST_AVERAGE_SLOPE_IMPLIES_LAST_MINIMUM:             FALSE",
        ],
    )


def average_slope_exponent():
    u = Fraction(27, 20)
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    exponent = 2 * u - (t0 + t1)
    assert exponent == Fraction(9, 10)
    assert exponent < 1


def determinant_one_does_not_control_minimum_slope():
    for q in (2, 5, 17):
        gram = (Fraction(1, q * q), Fraction(q * q, 1))
        assert gram[0] * gram[1] == 1
        condition_number = gram[1] / gram[0]
        assert condition_number == q**4


def cross_gram_is_not_determined():
    for q in (2, 3, 7):
        t = Fraction(q * q - 1, q * q + 1)
        assert 0 < t < 1
        # Both Grams have diagonal (1,1), determinant 1-t^2, and the same
        # one-dimensional Schur complement.  The graph vector (1,1) sees
        # opposite cross signs.
        determinant_plus = 1 - t * t
        determinant_minus = 1 - (-t) * (-t)
        schur_plus = 1 - t * t
        schur_minus = 1 - (-t) * (-t)
        graph_plus = 2 * (1 + t)
        graph_minus = 2 * (1 - t)
        assert determinant_plus == determinant_minus
        assert schur_plus == schur_minus
        assert graph_plus / graph_minus == q * q


def classification_contract():
    direct = {
        "same_object_scalar_product_formula",
        "jet_kernel_average_slope",
    }
    open_targets = {
        "specific_affine_extension_height",
        "minimum_hn_slope",
        "actual_weighted_t2_gram",
        "weighted_cross_pairing",
    }
    no_direct_bridge = {
        "classical_chabauty",
        "quadratic_chabauty",
        "chabauty_kim",
        "anabelian_section_programme",
    }
    conjectural = {"vojta", "abc", "szpiro", "section_conjecture"}
    assert direct.isdisjoint(open_targets)
    assert no_direct_bridge.isdisjoint(direct)
    assert conjectural.isdisjoint(direct)


def main():
    current_route_contract()
    average_slope_exponent()
    determinant_one_does_not_control_minimum_slope()
    cross_gram_is_not_determined()
    classification_contract()
    print("rev24/current-route contract markers: PASS")
    print("average-slope exponent 9/10: PASS")
    print("determinant-one minimum-slope obstruction: PASS")
    print("weighted cross-Gram non-identifiability: PASS")
    print("tool-status classification firewall: PASS")
    print("all low-memory checks: PASS")


if __name__ == "__main__":
    main()
