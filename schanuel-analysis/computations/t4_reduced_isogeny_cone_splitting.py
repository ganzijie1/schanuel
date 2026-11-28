"""Reduced cleared-cone splitting audit for the B/R comparisons.

Only q=1,2 are audited.  The reduction removes literal target coordinates
which are simultaneously zero equations, killed by J0, and killed by
evaluation.  Those coordinates are honest free H1 summands; removing them is
therefore recorded as a change of homology, not as a chain contraction.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_combined_br_chain_comparison import (
    b_comparison,
    r_comparison_with_halo,
)


def matrix_digest(*matrices: sp.MatrixBase) -> str:
    payload = "|".join(
        f"{m.rows}x{m.cols}:" + ",".join(map(str, m)) for m in matrices
    )
    return sha256(payload.encode("ascii")).hexdigest()[:20]


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def zero_projection_columns(matrix: sp.MatrixBase) -> list[int]:
    return [
        j for j in range(matrix.cols)
        if all(matrix[i, j] == 0 for i in range(matrix.rows))
    ]


def pure_zero_tail_indices(data: dict) -> list[int]:
    d_literal = data["d_literal"]
    j0 = data["j0"]
    epsilon = data["epsilon_literal"]
    return [
        i
        for i in range(d_literal.rows)
        if all(d_literal[i, j] == 0 for j in range(d_literal.cols))
        and all(j0[j, i] == 0 for j in range(j0.rows))
        and epsilon[0, i] == 0
    ]


def rational_homology_splitting(data: dict) -> dict:
    """Construct explicit Q-bases for ker/coker of the induced H1 map."""
    d_actual = data["d_actual"]
    d_literal = data["d_literal"]
    j1 = data["j1"]
    k_actual = sp.Matrix.hstack(*d_actual.nullspace())
    k_literal = sp.Matrix.hstack(*d_literal.nullspace())
    induced = j1 * k_literal
    assert d_actual * induced == sp.zeros(d_actual.rows, induced.cols)

    kernel_coefficients = sp.Matrix.hstack(*induced.nullspace())
    kernel_vectors = k_literal * kernel_coefficients
    _, image_pivots = induced.rref()
    domain_image_lifts = k_literal[:, list(image_pivots)]
    image_basis = induced[:, list(image_pivots)]

    # Extend the image basis, greedily and deterministically, to a basis of
    # ker(d_actual).  The added columns represent the H1 cokernel.
    extension_matrix = image_basis.row_join(k_actual)
    _, extension_pivots = extension_matrix.rref()
    complement_indices = [
        pivot - image_basis.cols
        for pivot in extension_pivots
        if pivot >= image_basis.cols
    ]
    cokernel_basis = k_actual[:, complement_indices]

    assert sp.Matrix.hstack(kernel_vectors, domain_image_lifts).rank() == k_literal.cols
    assert sp.Matrix.hstack(image_basis, cokernel_basis).rank() == k_actual.cols
    assert induced.rank() == len(image_pivots)
    return {
        "literal_H1_dimension": k_literal.cols,
        "actual_H1_dimension": k_actual.cols,
        "induced_H1_rank": induced.rank(),
        "induced_H1_kernel_dimension": kernel_vectors.cols,
        "induced_H1_cokernel_dimension": cokernel_basis.cols,
        "splitting_digest": matrix_digest(
            kernel_vectors, domain_image_lifts, image_basis, cokernel_basis
        ),
    }


def residual_h0_kernel_cycles(data: dict, pure: list[int]) -> dict:
    """Split the non-coordinate kernel of H0(L)->H0(A) over Q."""
    d_actual = data["d_actual"]
    d_literal = data["d_literal"]
    j0 = data["j0"]
    relation = j0.row_join(-d_actual)
    nullspace = relation.nullspace()
    pure_vectors = [sp.eye(d_literal.rows)[:, i] for i in pure]
    base = d_literal.row_join(
        sp.Matrix.hstack(*pure_vectors) if pure_vectors else sp.zeros(d_literal.rows, 0)
    )
    base_rank = base.rank()
    representatives = []
    cone_cycles = []
    for vector in nullspace:
        literal = vector[: d_literal.rows, :]
        candidate = base.row_join(literal)
        if candidate.rank() == base_rank:
            continue
        actual_lift = vector[d_literal.rows :, :]
        cycle = (-3 * actual_lift).col_join(literal)
        assert d_actual.row_join(3 * j0) * cycle == sp.zeros(d_actual.rows, 1)
        representatives.append(literal)
        cone_cycles.append(cycle)
        base = candidate
        base_rank += 1

    h0_literal = d_literal.rows - d_literal.rank()
    h0_actual = d_actual.rows - d_actual.rank()
    kernel_dimension = h0_literal - h0_actual
    assert len(representatives) + len(pure) == kernel_dimension
    denominators = [int(sp.denom(value)) for vector in cone_cycles for value in vector]
    support = [
        [data["rows"][i] for i, value in enumerate(vector) if value]
        for vector in representatives
    ]
    return {
        "H0_induced_kernel_dimension": kernel_dimension,
        "coordinate_pure_tail_dimension": len(pure),
        "residual_noncoordinate_dimension": len(representatives),
        "residual_representative_support": support,
        "residual_cycle_denominator": max(denominators, default=1),
        "residual_cycle_digest": matrix_digest(*cone_cycles) if cone_cycles else "none",
    }


def reduced_record(data: dict) -> dict:
    d_actual = data["d_actual"]
    d_literal = data["d_literal"]
    j0 = data["j0"]
    j1 = data["j1"]
    pure = pure_zero_tail_indices(data)
    keep = [i for i in range(d_literal.rows) if i not in pure]

    # Deleting these C1 coordinates deletes direct zero complexes Z[1].
    # It is not a quasi-isomorphism.  D2 has zero rows there and D1 has zero
    # columns there, so the direct-sum assertion is literal in the given basis.
    d1_reduced = d_actual.row_join(3 * j0[:, keep])
    d2_reduced = (-3 * j1).col_join(d_literal[keep, :])
    assert d1_reduced * d2_reduced == sp.zeros(d1_reduced.rows, d2_reduced.cols)

    d1_rank = d1_reduced.rank()
    d2_rank = d2_reduced.rank()
    free = (
        d1_reduced.rows - d1_rank,
        d1_reduced.cols - d1_rank - d2_rank,
        d2_reduced.cols - d2_rank,
    )

    # At clearance 3, ker[d_A,3J0] has coordinates A1 + ker(J0).
    # Remove precisely the coordinate-kernel rows already split off above.
    projection_kernel = zero_projection_columns(j0)
    remaining_projection_kernel = [i for i in projection_kernel if i not in pure]
    h1_presentation = (-3 * j1).col_join(
        d_literal[remaining_projection_kernel, :]
    )
    h1_smith = smith_nonzero(h1_presentation)
    h0_smith = smith_nonzero(d1_reduced)
    h1_torsion = tuple(value for value in h1_smith if value != 1)
    h0_torsion = tuple(value for value in h0_smith if value != 1)

    split = rational_homology_splitting(data)
    h0_kernel = residual_h0_kernel_cycles(data, pure)
    # Cone exact sequence over Q: after the pure H0-kernel tails are removed,
    # H2=ker(H1 map), H1=coker(H1 map), and H0=0.
    assert free == (
        0,
        split["induced_H1_cokernel_dimension"]
        + h0_kernel["residual_noncoordinate_dimension"],
        split["induced_H1_kernel_dimension"],
    )

    labels = [data["rows"][i] for i in pure]
    assert all(data["epsilon_literal"][0, i] == 0 for i in pure)
    h0_three_rank = len(h0_torsion)
    assert set(h0_torsion) == {3}
    epsilon = data["epsilon_actual"]
    assert all(int(value) % 3 == 0 for value in epsilon * d1_reduced)
    assert any(int(value) % 3 for value in epsilon)

    return {
        "pure_zero_tail_labels": labels,
        "split_free_Z_in_H1": len(pure),
        "reduced_free_homology_H0_H1_H2": free,
        "reduced_H0_torsion": dict(Counter(h0_torsion)),
        "reduced_H1_torsion": dict(Counter(h1_torsion)),
        "evaluation_quotient": "Z/3",
        "evaluation_kernel_on_H0": f"(Z/3)^{h0_three_rank - 1}",
        "evaluation_is_injective_on_H0": h0_three_rank == 1,
        "rational_homology_splitting": split,
        "H0_kernel_splitting": h0_kernel,
        "after_recording_all_H0_kernel_free_homology_H0_H1_H2": (
            0,
            split["induced_H1_cokernel_dimension"],
            split["induced_H1_kernel_dimension"],
        ),
    }


def main() -> None:
    constructors = {"B": b_comparison, "R": r_comparison_with_halo}
    records = {
        face: {q: reduced_record(constructor(q)) for q in (1, 2)}
        for face, constructor in constructors.items()
    }
    expected = {
        "B": {
            1: (1, (0, 60, 17), (0, 60, 17), {3: 12}, {8: 2}, "(Z/3)^11"),
            2: (1, (0, 90, 31), (0, 90, 31), {3: 16}, {8: 2}, "(Z/3)^15"),
        },
        "R": {
            1: (3, (0, 61, 15), (0, 60, 15), {3: 13}, {2: 5, 4: 1, 8: 1}, "(Z/3)^12"),
            2: (3, (0, 91, 29), (0, 90, 29), {3: 17}, {2: 7, 4: 1, 8: 1}, "(Z/3)^16"),
        },
    }
    for face in ("B", "R"):
        for q in (1, 2):
            record = records[face][q]
            split_count, free, homology_peeled, h0, h1, evaluation_kernel = expected[face][q]
            assert record["split_free_Z_in_H1"] == split_count
            assert record["reduced_free_homology_H0_H1_H2"] == free
            assert record["after_recording_all_H0_kernel_free_homology_H0_H1_H2"] == homology_peeled
            assert record["reduced_H0_torsion"] == h0
            assert record["reduced_H1_torsion"] == h1
            assert record["evaluation_kernel_on_H0"] == evaluation_kernel
            assert not record["evaluation_is_injective_on_H0"]

    print({
        "audited_windows": (1, 2),
        "records": records,
        "pure_zero_tails_are_contractible": False,
        "deleting_pure_zero_tails_preserves_homology": False,
        "reduced_cone_is_rationally_acyclic": False,
        "minimal_rational_obstruction_q1": {
            "B": "H2=Q^17 and H1=Q^60",
            "R": "H2=Q^15 and H1=Q^60",
        },
        "finite_homology_exponent_defined_for_whole_reduced_cone": False,
        "torsion_exponent_of_torsion_subgroup": 24,
        "all_q_extrapolation_claimed": False,
        "T4_REDUCED_ISOGENY_CONE_SPLITTING": "PASS",
    })


if __name__ == "__main__":
    main()
