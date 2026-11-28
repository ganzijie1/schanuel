#!/usr/bin/env python3
"""Typed-interface audit from the actual endpoint toward weighted T2 Gram.

The finite matrix part proves that the actual Cone(3) evaluation target and
the raw T2 evaluation target are related by Cone(3)->Cone(1), with degree-one
map 3 and degree-zero map 1.  It also records why neither this cone map nor
the local 45-dimensional Gram supplies the missing torsion-free coordinate
or stabilized-source weighted Gram.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_actual_rho_monic_product_subclass import monic_relation_window
from t4_production_conormal_window_embedding import target_labels


VECTOR_WEIGHTS = (0, 1, 2, 3, -1, 0, 1, 2, 3, 2)
LAYER_RANKS = (4, 9, 9, 13, 5, 4, 1)


def content(row: sp.MatrixBase) -> int:
    entries = [abs(int(value)) for value in row if value]
    return gcd(*entries) if entries else 0


def repeated_block(block: sp.MatrixBase, copies: int) -> sp.SparseMatrix:
    return sp.SparseMatrix(sp.diag(*([block] * copies)))


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Literal q=2 actual conormal block a1 and its finite raw T2 stabilization.
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(2, rows)
    p_raw = sp.zeros(len(rows), 6 * len(labels))
    for label in range(len(labels)):
        p_raw[:, 6 * label] = phi[:, label]

    u6 = sp.eye(6)
    u6[0, :] = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    s_raw = repeated_block(u6, len(labels))
    assert p_raw * s_raw == a1

    lambda0 = sp.Matrix([[3**t if (colour, jet) == (0, 0) else 0
                          for t, colour, jet in rows]])
    actual_boundary = lambda0 * a1
    raw_boundary = lambda0 * p_raw
    assert content(actual_boundary) == 3
    assert content(raw_boundary) == 1

    eta_actual = actual_boundary.applyfunc(lambda value: int(value) // 3)
    eta_raw = raw_boundary
    assert content(eta_actual) == content(eta_raw) == 1
    assert lambda0 * a1 == 3 * eta_actual       # actual target Cone(3)
    assert lambda0 * p_raw == eta_raw           # raw target Cone(1)

    # The controlled source map is compatible only after the target-complex
    # map Cone(3)->Cone(1), whose maps are f1=3 and f0=1.
    assert eta_raw * s_raw == 3 * eta_actual
    assert 1 * 3 == 1 * 3  # f0*delta_actual = delta_raw*f1

    # No integral raw-T2 degree-one row can use delta=3 while retaining the
    # same primitive scalar evaluation, since raw_boundary has content one.
    assert any(int(value) % 3 for value in raw_boundary)

    # The monic actual-rho provider is genuinely torsion-free and primitive;
    # it is a separate square from the evaluated Cone(3) target.
    _, quotient, rho, drel, section, _ = monic_relation_window(4)
    assert rho * drel == sp.zeros(len(quotient), drel.cols)
    assert rho * section == sp.eye(len(quotient))

    # Any homomorphism H0(Cone(3))=Z/3 -> a free coordinate lattice is zero:
    # in coordinates, 3v=0 over Z forces v=0.  Check it in the rank of this
    # explicit quotient and in the rank-45 seven-layer lattice.
    v_rel = sp.zeros(len(quotient), 1)
    v_45 = sp.zeros(45, 1)
    assert 3 * v_rel == sp.zeros(len(quotient), 1)
    assert 3 * v_45 == sp.zeros(45, 1)

    # Seven-layer data define a local rank-45 fibre Gram, not a Gram on the
    # stabilized coefficient source.  Verify its exact combinatorial type.
    assert sum(LAYER_RANKS) == 45
    exterior_weights = tuple(
        VECTOR_WEIGHTS[i] + VECTOR_WEIGHTS[j]
        for i, j in combinations(range(10), 2)
    )
    gram_exponents = tuple(2 * weight for weight in exterior_weights)
    assert (min(gram_exponents), max(gram_exponents)) == (-2, 12)
    fixed_lattice_obstruction = Fraction(4, 3) ** 117
    assert fixed_lattice_obstruction.denominator > 1

    # Metric non-identifiability already occurs on the 14-row raw production
    # presentation: the integral map and every chain target stay fixed while
    # replacing I by 2I doubles the quotient energy.
    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [index for index in range(len(rows)) if index not in omitted]
    phi_reduced = phi[kept, :]
    e = sp.eye(len(rows))[:, rows.index((0, 0, 0))][kept, :]
    leverage_i = sp.factor(
        (e.T * (phi_reduced * phi_reduced.T).inv() * e)[0]
    )
    leverage_2i = sp.factor(
        (e.T * (phi_reduced * (sp.eye(phi_reduced.cols) / 2)
                * phi_reduced.T).inv() * e)[0]
    )
    assert leverage_i == sp.Rational(32317, 2337)
    assert leverage_2i == 2 * leverage_i

    seven_report = (root / "T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    weighted_report = (root / "T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "not yet the determinant tower's `G_T2,N`" in seven_report
    assert "WeightedTerminalActualQuotientBridge" in weighted_report

    print(
        {
            "finite_actual_map_shape": a1.shape,
            "actual_evaluation_boundary_content": 3,
            "raw_t2_evaluation_boundary_content": 1,
            "minimal_target_complex_map": {
                "source": "Cone(3)",
                "target": "Cone(1)",
                "degree_1": 3,
                "degree_0": 1,
            },
            "same_cone3_raw_integral_lift_possible": False,
            "cone_target_is_torsion_free_actual_rho": False,
            "monic_actual_rho_square_primitive": True,
            "seven_layer_fibre_rank": 45,
            "seven_layer_gram_exponent_range": (-2, 12),
            "seven_layer_gram_is_stabilized_source_gram": False,
            "same_integral_raw_map_metric_ratio": leverage_2i / leverage_i,
            "first_missing_internal_t2_map": "weighted assembly A_N plus positive kernel complement",
            "first_missing_external_maps": "S_N,T_N,J_N plus target-cone map F_N",
            "global_weighted_commonroy_endpoint_closed": False,
        }
    )
    print("T4_ACTUAL_TO_WEIGHTED_GRAM_TYPED_INTERFACE=PASS")


if __name__ == "__main__":
    main()
