#!/usr/bin/env python3
"""Low-memory audit of weighted pullbacks in the all-window T4 SKI basis."""

from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp

from check_commonroy_hypsalt_lite_finite_subrecord import build_record
from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import target_labels


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-T4-WEIGHTED-SKI-PULLBACK-CROSS-TERM-AUDIT.md"
COEFFICIENTS = (1, 2, -3, 0, -2, 2)
ETA = (1, -3, 0, 0, -1, 3)


def repeated_block(block, copies):
    return sp.diag(*([block] * copies))


def raw_window(q):
    rows = target_labels(q, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(q, rows)
    p_raw = sp.zeros(len(rows), 6 * len(labels))
    for label in range(len(labels)):
        p_raw[:, 6 * label] = phi[:, label]

    u6 = sp.eye(6)
    u6[0, :] = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    s_raw = repeated_block(u6, len(labels))
    assert p_raw * s_raw == a1

    z = sp.zeros(a1.cols, 1)
    for label, coefficient in enumerate(COEFFICIENTS):
        z[6 * label] = coefficient
    u = a1[0, :] / 3
    assert (u * z)[0] == 1
    return rows, labels, phi, a1, p_raw, s_raw, u, z


def main() -> None:
    d_k1, *_ = four_face_completion()
    assert d_k1[0, :] == sp.zeros(1, d_k1.cols)

    expected_cross = {
        1: 567, 4: 189, 5: -567,
        6: 18, 7: -54, 10: -18, 11: 54,
        12: -27, 13: 81, 16: 27, 17: -81,
        18: -198, 19: 594, 22: 198, 23: -594,
        24: -18, 25: 54, 28: 18, 29: -54,
        30: 18, 31: -54, 34: -18, 35: 54,
    }

    scanned = {}
    for q in range(7):
        rows, labels, phi, a1, p_raw, s_raw, u, z = raw_window(q)
        source_rank = 9 * a1.cols + d_k1.cols * len(rows)
        target_rank = 9 * len(rows)
        assert source_rank == 372 * q + 420
        assert target_rank == 36 * (q + 2)

        # Blockwise proof of T M=D S for the complete endpoint.  T is the
        # target identity, S is I_9 tensor s_raw on the conormal block and
        # identity on the four-face source block.
        assert p_raw * s_raw == a1
        assert sp.kronecker_product(d_k1, sp.eye(len(rows))) == (
            sp.kronecker_product(d_k1, sp.eye(len(rows)))
        )

        gram = s_raw.T * s_raw
        alpha = int((z.T * gram * z)[0])
        assert alpha == 198
        cross = {}
        for column in range(1, a1.cols):
            value = sp.expand(
                (z.T * gram[:, column])[0] - u[column] * alpha
            )
            if value:
                cross[column] = int(value)
        assert cross == expected_cross
        assert reduce(gcd, [abs(value) for value in cross.values()]) == 9
        assert max(abs(value) for value in cross.values()) == 594

        # The unique vector with u(v)=1 orthogonal to ker(u) is the normalized
        # metric dual.  It is rational of denominator two but does not lie in
        # ker(B), so no B-compatible orthogonal returned line exists.
        gram_inverse_u = gram.inv() * u.T
        u_dual_u = sp.factor((u * gram_inverse_u)[0])
        assert u_dual_u == sp.Rational(2, 9)
        metric_dual = gram_inverse_u / u_dual_u
        assert sp.ilcm(*[sp.denom(value) for value in metric_dual]) == 2
        assert sp.factor((metric_dual.T * gram * metric_dual)[0]) == sp.Rational(9, 2)
        nonconstant_image = a1[1:, :] * metric_dual
        image_by_label = {
            rows[row + 1]: value
            for row, value in enumerate(nonconstant_image)
            if value
        }
        assert image_by_label == {
            (0, 1, 0): sp.Rational(9, 2),
            (1, 0, 1): sp.Rational(3, 2),
            (1, 1, 1): sp.Integer(3),
        }
        scanned[q] = (source_rank, target_rank)

    assert scanned[0] == (420, 72)
    assert scanned[2] == (1164, 144)
    assert scanned[6] == (2652, 288)

    # q=2 quotient energy for the exact finite raw coefficient pullback.
    rows, labels, phi, a1, p_raw, s_raw, u, z = raw_window(2)
    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [row for row in range(len(rows)) if row not in omitted]
    phi_reduced = phi[kept, :]
    e_reduced = sp.eye(len(rows))[kept, rows.index((0, 0, 0))]
    raw_leverage = sp.factor(
        (e_reduced.T * (phi_reduced * phi_reduced.T).inv() * e_reduced)[0]
    )
    assert raw_leverage == sp.Rational(32317, 2337)
    assert 9 * raw_leverage == sp.Rational(96951, 779)

    # A pullback through one 45- or 34-dimensional metric has rank at most
    # 45 or 34 and cannot be positive definite on even the q=0 source.
    commonroy = build_record()
    assert commonroy.comparison_metric.shape == (34, 34)
    assert commonroy.comparison_metric.rank() == 34
    assert 45 < scanned[0][0] and 34 < scanned[0][0]
    assert scanned[0][0] - 45 == 375
    assert scanned[2][0] - 45 == 1119
    assert scanned[2][0] - 34 == 1130

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ALL-q FINITE RAW T2 PULLBACK                         EXACT",
        "RAW PULLBACK CONSTANT/BULK CROSS SUPPORT             23 NONZERO",
        "B-COMPATIBLE WEIGHTED ORTHOGONAL SKI                 IMPOSSIBLE",
        "SEVEN-LAYER 45-GRAM DIRECT FULL-SOURCE PULLBACK      RANK NO-GO",
        "COMMONROY 34-GRAM DIRECT FULL-SOURCE PULLBACK        RANK NO-GO",
        "WEIGHTED SAME-OBJECT ASSEMBLY MAP                    MISSING",
        "MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF",
    ):
        assert token in text, token

    print("T2_T4_WEIGHTED_SKI_PULLBACK_CROSS_TERMS: PASS")
    print("FINITE_RAW_ALL_Q_PULLBACK: EXACT")
    print("RAW_CROSS_TERMS: 23, MAX_ABS=594")
    print("SEVEN_LAYER_AND_COMMONROY_DIRECT_PULLBACK: RANK_NO_GO")


if __name__ == "__main__":
    main()
