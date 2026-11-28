#!/usr/bin/env python3
"""Exact actual-rho audit for a monic product-totalized subclass.

The positive family is p=(Y-X^2), with every weighted window
wt(X)=1, wt(Y)=2.  It emits the integral quotient map and totalizes it
against the literal four-face completion.  The negative calculation uses
the actual labelled multigenerator endpoint and records the first missing
chain-map block: full componentwise evaluation is not a degree-zero
augmentation of that conormal totalization.
"""

from __future__ import annotations

from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_evaluation_row_intertwining import evaluation_row
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
)
from t4_production_conormal_window_embedding import target_labels


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def monic_relation_window(cutoff: int):
    """Emit d_rel and actual rho for Z[X,Y]/(Y-X^2) through weight cutoff."""
    ambient = [
        (a, b)
        for degree in range(cutoff + 1)
        for b in range(degree // 2 + 1)
        for a in [degree - 2 * b]
    ]
    quotient = list(range(cutoff + 1))
    ambient_index = {monomial: i for i, monomial in enumerate(ambient)}

    rho = sp.zeros(len(quotient), len(ambient))
    for column, (a, b) in enumerate(ambient):
        rho[a + 2 * b, column] = 1

    multipliers = [
        (a, b)
        for degree in range(max(0, cutoff - 1))
        for b in range(degree // 2 + 1)
        for a in [degree - 2 * b]
    ] if cutoff >= 2 else []
    drel = sp.zeros(len(ambient), len(multipliers))
    for column, (a, b) in enumerate(multipliers):
        drel[ambient_index[(a, b + 1)], column] = 1
        drel[ambient_index[(a + 2, b)], column] = -1

    section = sp.zeros(len(ambient), len(quotient))
    for degree in quotient:
        section[ambient_index[(degree, 0)], degree] = 1

    decomposition = section.row_join(drel)
    assert decomposition.rows == decomposition.cols
    assert abs(int(decomposition.det())) == 1
    assert rho * section == sp.eye(len(quotient))
    assert rho * drel == sp.zeros(len(quotient), len(multipliers))
    return ambient, quotient, rho, drel, section, decomposition


def positive_family_audit() -> list[dict[str, object]]:
    dk1, _, _, _, _, _, _ = four_face_completion()
    k0 = dk1.rows
    epsilon_k = sp.Matrix([[1] + [0] * (k0 - 1)])
    k_section = epsilon_k.T
    records = []

    for cutoff in range(9):
        ambient, quotient, rho, drel, section, decomposition = monic_relation_window(cutoff)
        p, r = len(ambient), len(quotient)
        d1 = sp.kronecker_product(dk1, sp.eye(p)).row_join(
            sp.kronecker_product(sp.eye(k0), drel)
        )
        rho_total = sp.kronecker_product(epsilon_k, rho)
        section_total = sp.kronecker_product(k_section, section)

        assert rho_total * d1 == sp.zeros(r, d1.cols)
        assert rho_total * section_total == sp.eye(r)
        assert d1.rank() == k0 * p - r

        # For the smaller windows compute the entire boundary Smith form.
        # The integral contractions prove the same unit-factor assertion for
        # all cutoffs; limiting SNF here keeps this audit low-memory.
        boundary_factors = smith_factors(d1) if cutoff <= 5 else ()
        if boundary_factors:
            assert set(boundary_factors) == {1}

        # In the quotient basis selected by section_total, bar(rho) is
        # literally the identity, so its Smith factors are all one.
        bar_rho = rho_total * section_total
        bar_factors = smith_factors(bar_rho)
        assert bar_factors == (1,) * r
        relation_factors = smith_factors(drel) if drel.cols else ()
        assert not relation_factors or set(relation_factors) == {1}
        assert abs(int(decomposition.det())) == 1
        records.append(
            {
                "cutoff": cutoff,
                "ambient_rank": p,
                "quotient_rank": r,
                "boundary_rank": int(d1.rank()),
                "bar_rho_smith": bar_factors,
                "primitive_image": True,
                "full_boundary_snf_checked": bool(boundary_factors),
            }
        )
    return records


def conormal_barrier_audit() -> dict[str, object]:
    q = 2
    rows = target_labels(q, ordinary_order=1, colours=1)
    _, _, (a1, a2, a3) = production_conormal_complex(q, rows)
    dk1, dk2, _, _, _, _, _ = four_face_completion()
    kdiff = {1: sp.SparseMatrix(dk1), 2: sp.SparseMatrix(dk2)}
    kdims = [dk1.rows, dk1.cols, dk2.cols]
    adiff = {1: a1, 2: a2, 3: a3}
    adims = [a1.rows, a1.cols, a2.cols, a3.cols]
    endpoint = signed_total_differential(kdiff, adiff, kdims, adims, 1)

    lambda_raw = evaluation_row(rows, 3, 0, 0)
    lambda_actual = lambda_raw.row_join(sp.zeros(1, endpoint.rows - len(rows)))
    obstruction = lambda_actual * endpoint
    nonzero = [int(value) for value in obstruction if value]
    assert endpoint.shape == (144, 1164)
    assert len(nonzero) == 24
    assert gcd(*[abs(value) for value in nonzero]) == 3
    assert nonzero[0] == 3
    return {
        "endpoint_shape": endpoint.shape,
        "nonzero_entries_in_lambda_d1": len(nonzero),
        "content_of_lambda_d1": gcd(*[abs(value) for value in nonzero]),
        "first_witness": nonzero[0],
        "bare_degree_zero_augmentation_impossible": True,
        "required_next_block": "rho_0*d_1 = delta_G*rho_1",
    }


def main() -> None:
    positive = positive_family_audit()
    negative = conormal_barrier_audit()
    print(
        {
            "positive_subclass_prototype": "p=(Y-X^2), all weighted cutoffs 0..8",
            "positive_windows": positive,
            "bar_rho_smith_all_one": True,
            "primitive_actual_image": True,
            "conormal_barrier": negative,
            "arbitrary_prime_claimed": False,
            "monic_groebner_schreyer_subclass_claimed": True,
        }
    )
    print("T4_ACTUAL_RHO_MONIC_PRODUCT_SUBCLASS=PASS")


if __name__ == "__main__":
    main()
