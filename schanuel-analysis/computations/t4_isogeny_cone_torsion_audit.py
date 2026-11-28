"""Smith audit for the cleared B/R literal-to-actual comparison cones.

The three-term cone is much larger than its finite defect.  This checker
separates its free homology from torsion and tests whether the evaluation row
can account for that torsion through one cyclic group.
"""

from __future__ import annotations

import argparse
from collections import Counter
from math import lcm

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ

from t4_combined_br_chain_comparison import (
    b_comparison,
    r_comparison_with_halo,
)


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def zero_columns(matrix: sp.MatrixBase) -> list[int]:
    return [
        j for j in range(matrix.cols)
        if all(matrix[i, j] == 0 for i in range(matrix.rows))
    ]


def kernel_mod_two(matrix: sp.MatrixBase) -> sp.Matrix:
    """Return lifted 0/1 columns spanning the kernel over F_2."""
    rows = [
        [int(matrix[i, j]) % 2 for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]
    pivots: list[int] = []
    rank = 0
    for column in range(matrix.cols):
        pivot = next(
            (i for i in range(rank, matrix.rows) if rows[i][column]), None
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(matrix.rows):
            if i != rank and rows[i][column]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[rank])]
        pivots.append(column)
        rank += 1
    free = [j for j in range(matrix.cols) if j not in pivots]
    vectors = []
    for column in free:
        vector = [0] * matrix.cols
        vector[column] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = rows[i][column]
        vectors.append(vector)
    return sp.Matrix(
        matrix.cols,
        len(vectors),
        lambda i, j: vectors[j][i],
    )


def homology_record(data: dict, clearance: int) -> dict:
    d_actual = data["d_actual"]
    d_literal = data["d_literal"]
    j0 = data["j0"]
    j1 = data["j1"]
    d1 = d_actual.row_join(clearance * j0)
    d2 = (-clearance * j1).col_join(d_literal)
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)

    h0_smith = smith_nonzero(d1)
    assert len(h0_smith) == d1.rows

    # J0 is a coordinate projection with one distinct unit pivot per target
    # row.  Its zero columns are an integral basis of ker(J0).
    tails = zero_columns(j0)
    assert j0.rank() == j0.rows
    m = d_actual / 3
    assert all(value.q == 1 for value in m)

    if clearance == 3:
        # ker[d_A,3J0] has coordinates A1 + ker(J0), since d_A=3M:
        # (a,k) maps to (a,-Ma,k).  D2 has coordinate matrix below.
        h1_presentation = (-3 * j1).col_join(d_literal[tails, :])
        parity_index = 1
    elif clearance == 6:
        # ker[d_A,6J0] requires Ma=0 mod 2.  The HNF columns give the
        # saturated full-rank lattice {a: Ma even}.
        parity_kernel = kernel_mod_two(m)
        generators = (2 * sp.eye(m.cols)).row_join(parity_kernel)
        parity_basis = hermite_normal_form(generators)
        assert parity_basis.shape == (m.cols, m.cols)
        assert all(int(value) % 2 == 0 for value in m * parity_basis)
        coordinates = parity_basis.inv() * (-6 * j1)
        assert all(value.q == 1 for value in coordinates)
        h1_presentation = coordinates.col_join(d_literal[tails, :])
        parity_index = abs(int(parity_basis.det()))
    else:
        raise ValueError("only the audited clearances 3 and 6 are supported")

    h1_smith = smith_nonzero(h1_presentation)
    h1_torsion = tuple(value for value in h1_smith if value != 1)
    h0_torsion = tuple(value for value in h0_smith if value != 1)
    torsion_exponent = 1
    for value in h0_torsion + h1_torsion:
        torsion_exponent = lcm(torsion_exponent, value)

    # H2 is a subgroup of a free abelian group and is therefore free.
    rank_d2 = len(h1_smith)
    result = {
        "cone_ranks_C2_C1_C0": (d2.cols, d2.rows, d1.rows),
        "free_homology_H0_H1_H2": (
            0,
            h1_presentation.rows - rank_d2,
            h1_presentation.cols - rank_d2,
        ),
        "H0_smith": dict(Counter(h0_smith)),
        "H1_torsion_smith": dict(Counter(h1_torsion)),
        "H2_torsion": (),
        "total_torsion_exponent": torsion_exponent,
        "parity_lattice_index_for_clearance_6": parity_index,
    }

    # Evaluation descends to H0 modulo 3, and is primitive there.  It does
    # not descend modulo 6 because epsilon*d_A has entries equal to 3 mod 6.
    epsilon = data["epsilon_actual"]
    assert all(int(value) % 3 == 0 for value in epsilon * d1)
    assert any(int(value) % 3 != 0 for value in epsilon)
    result["evaluation_descends_surjectively_to_Z_mod_3"] = True
    result["evaluation_descends_to_Z_mod_6"] = all(
        int(value) % 6 == 0 for value in epsilon * d1
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--extended",
        action="store_true",
        help="run the additional clearance-3 q=3..6 regression",
    )
    arguments = parser.parse_args()
    q_max = 6 if arguments.extended else 2
    constructors = {"B": b_comparison, "R": r_comparison_with_halo}
    minimal = {
        face: {q: homology_record(constructor(q), 3) for q in range(1, q_max + 1)}
        for face, constructor in constructors.items()
    }
    clearance_six = {
        face: {q: homology_record(constructor(q), 6) for q in range(1, 3)}
        for face, constructor in constructors.items()
    }

    for q in range(1, q_max + 1):
        assert minimal["B"][q]["H0_smith"] == {3: 4 * q + 8}
        assert minimal["R"][q]["H0_smith"] == {3: 4 * q + 9}
        assert minimal["B"][q]["H1_torsion_smith"] == {8: 2}
        assert minimal["R"][q]["H1_torsion_smith"] == {
            2: 2 * q + 3,
            4: 1,
            8: 1,
        }
        assert minimal["B"][q]["total_torsion_exponent"] == 24
        assert minimal["R"][q]["total_torsion_exponent"] == 24

    expected_six = {
        "B": {
            1: ({3: 9, 6: 3}, {2: 3, 8: 2}),
            2: ({3: 13, 6: 3}, {2: 5, 8: 2}),
        },
        "R": {
            1: ({3: 9, 6: 4}, {2: 6, 4: 2, 8: 1}),
            2: ({3: 13, 6: 4}, {2: 8, 4: 3, 8: 1}),
        },
    }
    for face in ("B", "R"):
        for q in (1, 2):
            h0, h1 = expected_six[face][q]
            assert clearance_six[face][q]["H0_smith"] == h0
            assert clearance_six[face][q]["H1_torsion_smith"] == h1
            assert clearance_six[face][q]["total_torsion_exponent"] == 24
            assert not clearance_six[face][q]["evaluation_descends_to_Z_mod_6"]

    print({
        "minimal_clearance_3_regression_q": f"1..{q_max}",
        "clearance_6_regression_q": "1..2",
        "minimal_clearance_records": minimal,
        "clearance_6_records": clearance_six,
        "combined_minimal_H0": "(Z/3)^(8q+17)",
        "combined_minimal_H1_torsion_order": f"2^(2q+14), q=1..{q_max} regression",
        "combined_minimal_total_torsion_exponent": 24,
        "single_cyclic_evaluation_quotient": "Z/3",
        "single_cyclic_quotient_is_injective_on_total_torsion": False,
        "reason": "rank-growing H0 kernel plus independent 2-primary H1 torsion",
        "whole_mapping_cone_has_finite_homology": False,
        "whole_mapping_cone_is_killed_by_3": False,
        "all_q_extrapolation_claimed": False,
        "T4_ISOGENY_CONE_TORSION_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
