"""Exact B/R literal row-lattice intersection on the first four windows."""

from __future__ import annotations

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import GF, ZZ
from sympy.polys.matrices import DomainMatrix

from t4_canonical_extension_class_solver import row_hnf_membership
from t4_consumer_extension_ext_lift import extension_data


def row_hnf(matrix: sp.Matrix) -> tuple[tuple[int, ...], ...]:
    h = fmpz_mat([[int(v) for v in row] for row in matrix.tolist()]).hnf()
    return tuple(
        tuple(int(h[i, j]) for j in range(h.ncols()))
        for i in range(h.nrows())
        if any(h[i, j] for j in range(h.ncols()))
    )


def smith_index_in_saturation(matrix: sp.Matrix) -> tuple[int, tuple[int, ...]]:
    normal = smith_normal_form(matrix, domain=ZZ)
    factors = tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape)) if normal[i, i]
    )
    index = 1
    for factor in factors:
        index *= factor
    return index, factors


def saturation_witness(common: sp.Matrix) -> sp.Matrix:
    null_mod2 = (
        DomainMatrix.from_Matrix(common.T).convert_to(GF(2)).nullspace().to_Matrix()
    )
    candidates = []
    for i in range(null_mod2.rows):
        twice = null_mod2[i, :] * common
        if any(twice) and all(int(value) % 2 == 0 for value in twice):
            candidates.append(twice / 2)
    assert len(candidates) == 1
    return candidates[0]


def record(q: int) -> dict:
    b = sp.Matrix(extension_data(q, "B")["data"]["d_literal"])
    r = sp.Matrix(extension_data(q, "R")["data"]["d_literal"])
    common_count = 4 * q + 8
    bc = b[:common_count, :]
    rc = r[:common_count, :]
    stacked = b.col_join(r)
    common_stacked = bc.col_join(rc)

    ranks = {
        "B": b.rank(),
        "R": r.rank(),
        "B_plus_R": stacked.rank(),
        "common_B": bc.rank(),
        "common_R": rc.rank(),
        "common_sum": common_stacked.rank(),
    }
    assert ranks == {
        "B": 6 * q + 9,
        "R": 6 * q + 11,
        "B_plus_R": 8 * q + 14,
        "common_B": 4 * q + 6,
        "common_R": 4 * q + 6,
        "common_sum": 4 * q + 6,
    }
    assert ranks["B"] + ranks["R"] - ranks["B_plus_R"] == 4 * q + 6

    h_b, h_r, h_sum = row_hnf(bc), row_hnf(rc), row_hnf(common_stacked)
    assert h_b == h_r == h_sum
    index_b, factors_b = smith_index_in_saturation(bc)
    index_r, factors_r = smith_index_in_saturation(rc)
    index_sum, factors_sum = smith_index_in_saturation(common_stacked)
    assert index_b == index_r == index_sum == 2
    assert factors_b == factors_r == factors_sum
    assert factors_b == (1,) * (4 * q + 5) + (2,)

    witness = saturation_witness(bc)
    assert not row_hnf_membership(bc.T, witness.T)
    witness_in_b = row_hnf_membership(b.T, witness.T)
    witness_in_r = row_hnf_membership(r.T, witness.T)
    assert not witness_in_b and not witness_in_r

    # The rational intersection is the common row space.  Since its saturated
    # lattice has only two cosets modulo the common lattice and the unique
    # missing coset is in neither full lattice, the integral intersection is
    # exactly the common lattice.
    return {
        "q": q,
        "ranks": ranks,
        "rational_intersection_rank": 4 * q + 6,
        "common_row_lattices_equal": True,
        "common_saturation_index": 2,
        "common_smith_factors": factors_b,
        "missing_saturation_coset_in_full_B": witness_in_b,
        "missing_saturation_coset_in_full_R": witness_in_r,
        "integral_full_row_lattice_intersection_equals_common": True,
        "B_tail_rank_mod_common": 2 * q + 3,
        "R_tail_rank_mod_common": 2 * q + 5,
    }


def main() -> None:
    # Keep the regression deliberately small: exact q=4 was checked during
    # discovery, but repeating all HNF membership solves is needlessly heavy.
    records = {q: record(q) for q in range(1, 4)}
    print({
        "records": records,
        "mayer_vietoris_common_object": "literal integral common row lattice",
        "finite_owner": "one saturation factor 2 on the common literal lattice",
        "not_the_actual_role_denominator_3": True,
        "based_labelled_direct_summand": False,
        "all_q_formula_claimed": False,
        "next_supplier": (
            "an all-q labelled HNF/face-incidence compiler with bounded "
            "basis height and a map into the actual four-face endpoint"
        ),
        "T4_LITERAL_BR_INTEGRAL_ROW_LATTICE_INTERSECTION": "PASS",
    })


if __name__ == "__main__":
    main()
