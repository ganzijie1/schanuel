"""Canonical homology-matched core for the literal B/R comparisons.

The construction is defined by labelled projections, not by nullspace bases.
For the literal complex L, H=3 J1 compressed to the shifted_f coordinates
and J0 form an integral quotient L -> P.  The quotient P is the raw common
production complex (phi), while the corresponding actual coordinate core has
differential 3 phi.  Their rational comparison is an isomorphism; its cleared
integral cone records the full rank-growing 3-defect.
"""

from __future__ import annotations

from collections import Counter

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_combined_br_chain_comparison import (
    b_comparison,
    r_comparison_with_halo,
)
from t4_production_conormal_window_embedding import source_labels


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def source_section(data: dict) -> sp.Matrix:
    """Include the canonical common production labels in the literal source."""
    common = source_labels(data["q"], modes=2, orders=3)
    index = {label: i for i, label in enumerate(data["columns"])}
    section = sp.zeros(len(data["columns"]), len(common))
    for column, label in enumerate(common):
        section[index[label], column] = 1
    return section


def target_section(data: dict, face: str) -> sp.Matrix:
    """Include common rows, and the natural R halo, in the literal target."""
    section = sp.zeros(len(data["rows"]), data["j0"].rows)
    row_index = {label: i for i, label in enumerate(data["rows"])}
    for column, label in enumerate(data["actual_rows"]):
        section[row_index[label], column] = 1
    if face == "R":
        assert data["halo"] in row_index
        section[row_index[data["halo"]], -1] = 1
    return section


def decorate(q: int, face: str) -> dict:
    constructor = b_comparison if face == "B" else r_comparison_with_halo
    data = constructor(q)
    data["q"] = q
    data["face"] = face
    return data


def core_record(data: dict) -> dict:
    face = data["face"]
    q = data["q"]
    d_literal = sp.Matrix(data["d_literal"])
    d_actual = sp.Matrix(data["d_actual"])
    j0 = sp.Matrix(data["j0"])
    j1 = sp.Matrix(data["j1"])

    shifted = list(range(0, d_actual.cols, 6))
    other_roles = [i for i in range(d_actual.cols) if i not in shifted]
    # J1 has only shifted_f coordinates.  H is integral and, on the common
    # labelled columns, literally the identity; no row reduction defines it.
    assert j1.extract(other_roles, range(j1.cols)) == sp.zeros(
        len(other_roles), j1.cols
    )
    h = sp.Matrix((3 * j1).extract(shifted, range(j1.cols)))
    s1 = source_section(data)
    s0 = target_section(data, face)
    assert h * s1 == sp.eye(h.rows)
    assert j0 * s0 == sp.eye(j0.rows)
    assert all(value.q == 1 for value in h)

    # The actual coordinate core is shifted_f -> target with differential
    # 3*phi.  Dividing by three defines the raw quotient P integrally.
    d_actual_core = d_actual.extract(range(d_actual.rows), shifted)
    assert all(int(value) % 3 == 0 for value in d_actual_core)
    phi = d_actual_core / 3
    assert all(value.q == 1 for value in phi)
    assert phi * h == j0 * d_literal

    # Thus K=(ker H -> ker J0) is a subcomplex and
    # 0 -> K -> L -> P -> 0 is degreewise split exact over Z.
    k1 = sp.Matrix.hstack(*h.nullspace())
    k0 = sp.Matrix.hstack(*j0.nullspace())
    assert j0 * d_literal * k1 == sp.zeros(j0.rows, k1.cols)
    assert h.rank() == h.rows and j0.rank() == j0.rows

    # The common-label normal-form sections are canonical but are not a chain
    # section.  Their defect is the nonzero tail flow C=(1-s0 J0)d s1.
    tail_projector = sp.eye(d_literal.rows) - s0 * j0
    coupling = tail_projector * d_literal * s1
    assert j0 * coupling == sp.zeros(j0.rows, coupling.cols)
    assert coupling.rank() > 0
    assert d_literal * s1 == s0 * phi + coupling

    # Every other actual conormal role is an integral multiple of shifted_f.
    # Hence the coordinate core has exactly the same integral boundary lattice
    # and degree-zero consumer as the complete six-role two-term truncation.
    role_multipliers = (1, -3, 0, 0, -1, 3)
    for label in range(len(shifted)):
        base = d_actual[:, 6 * label]
        for role, multiplier in enumerate(role_multipliers):
            assert d_actual[:, 6 * label + role] == multiplier * base
    actual_smith = smith_nonzero(d_actual)
    core_smith = smith_nonzero(d_actual_core)
    assert actual_smith == core_smith

    # P_Q -> A_core,Q is the chain isomorphism (1/3 I, I).  Clearing it
    # gives the integral map F1=I, F0=3I.  Its mapping cone is explicitly
    # acyclic in positive degrees and has H0=(Z/3)^m.
    n, m = phi.cols, phi.rows
    cone_d1 = d_actual_core.row_join(3 * sp.eye(m))
    cone_d2 = (-sp.eye(n)).col_join(phi)
    assert cone_d1 * cone_d2 == sp.zeros(m, n)
    cone_d1_smith = smith_nonzero(cone_d1)
    assert cone_d1_smith == (3,) * m
    assert cone_d2.rank() == n
    cone_free_homology = (
        cone_d1.rows - cone_d1.rank(),
        cone_d1.cols - cone_d1.rank() - cone_d2.rank(),
        cone_d2.cols - cone_d2.rank(),
    )
    assert cone_free_homology == (0, 0, 0)

    # The core realizes precisely the image of the comparison on rational
    # homology.  This is an invariant rank statement, not a selected splitting.
    literal_kernel = sp.Matrix.hstack(*d_literal.nullspace())
    induced_h1_rank = (h * literal_kernel).rank()
    induced_h0_rank = (
        d_actual.row_join(j0).rank() - d_actual.rank()
    )
    core_h1 = phi.cols - phi.rank()
    core_h0 = phi.rows - phi.rank()
    assert (induced_h1_rank, induced_h0_rank) == (core_h1, core_h0)

    # Evaluation is a target functional, not a chain augmentation.  It is
    # nevertheless preserved exactly because the quotient target is J0.
    epsilon_actual = sp.Matrix(data["epsilon_actual"])
    epsilon_literal = sp.Matrix(data["epsilon_literal"])
    assert epsilon_actual * j0 == epsilon_literal
    assert epsilon_literal * k0 == sp.zeros(1, k0.cols)

    # A naive common-coordinate restriction is not a literal subcomplex:
    # precisely the emitted coupling flows into the discarded tails.
    common_restriction_is_subcomplex = coupling == sp.zeros(*coupling.shape)
    assert not common_restriction_is_subcomplex

    return {
        "face": face,
        "q": q,
        "literal_shape": d_literal.shape,
        "raw_core_shape": phi.shape,
        "kernel_ranks_K1_K0": (k1.cols, k0.cols),
        "raw_core_homology_H0_H1": (core_h0, core_h1),
        "induced_homology_image_H0_H1": (induced_h0_rank, induced_h1_rank),
        "canonical_tail_coupling_rank": coupling.rank(),
        "common_coordinate_span_is_literal_subcomplex": common_restriction_is_subcomplex,
        "actual_and_coordinate_core_smith_equal": True,
        "actual_core_cokernel_nonzero_smith": dict(Counter(core_smith)),
        "cleared_cone_H0": f"(Z/3)^{m}",
        "cleared_cone_positive_homology_zero": True,
        "cleared_cone_torsion_exponent": 3,
        "cleared_cone_torsion_order": 3**m,
        "target_rank_m": m,
        "evaluation_preserved_on_rational_core": True,
    }


def transitions(left: dict, right: dict) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    """Return literal/source and core/source q->q+1 labelled transitions."""
    face = left["face"]
    right_rows = {label: i for i, label in enumerate(right["rows"])}
    literal_t0 = sp.zeros(len(right["rows"]), len(left["rows"]))
    for old, label in enumerate(left["rows"]):
        if (
            face == "R"
            and label in right["actual_rows"]
            and label not in left["actual_rows"]
            and label != left["halo"]
        ):
            # The established reduced transition kills structural zero,
            # evaluation-zero nonconstant R tails.
            assert left["d_literal"][old, :] == sp.zeros(
                1, left["d_literal"].cols
            )
            assert left["epsilon_literal"][0, old] == 0
            continue
        literal_t0[right_rows[label], old] = 1

    right_columns = {label: i for i, label in enumerate(right["columns"])}
    literal_t1 = sp.zeros(len(right["columns"]), len(left["columns"]))
    for old, label in enumerate(left["columns"]):
        literal_t1[right_columns[label], old] = 1

    left_s1, right_s1 = source_section(left), source_section(right)
    core_t1 = right["h"] * literal_t1 * left_s1
    left_s0, right_s0 = target_section(left, face), target_section(right, face)
    core_t0 = right["j0"] * literal_t0 * left_s0
    return literal_t1, literal_t0, core_t1, core_t0


def naturality_record(face: str) -> dict:
    left, right = decorate(1, face), decorate(2, face)
    # Store the canonical projections used by transitions().
    for data in (left, right):
        shifted = list(range(0, data["d_actual"].cols, 6))
        data["h"] = sp.Matrix(
            (3 * data["j1"]).extract(shifted, range(data["j1"].cols))
        )
        data["j0"] = sp.Matrix(data["j0"])

    literal_t1, literal_t0, core_t1, core_t0 = transitions(left, right)
    left_phi = sp.Matrix(left["d_actual"][:, ::6]) / 3
    right_phi = sp.Matrix(right["d_actual"][:, ::6]) / 3
    assert literal_t0 * left["d_literal"] == right["d_literal"] * literal_t1
    assert core_t0 * left_phi == right_phi * core_t1
    assert right["h"] * literal_t1 == core_t1 * left["h"]
    assert right["j0"] * literal_t0 == core_t0 * left["j0"]

    # The canonical tail coupling is natural as a morphism into the kernel
    # part, even though the common-label section alone is not a chain map.
    left_s1, right_s1 = source_section(left), source_section(right)
    left_s0, right_s0 = target_section(left, face), target_section(right, face)
    left_c = (sp.eye(len(left["rows"])) - left_s0 * left["j0"]) * sp.Matrix(
        left["d_literal"]
    ) * left_s1
    right_c = (sp.eye(len(right["rows"])) - right_s0 * right["j0"]) * sp.Matrix(
        right["d_literal"]
    ) * right_s1
    assert literal_t0 * left_c == right_c * core_t1
    return {
        "q1_to_q2_quotient_chain_natural": True,
        "q1_to_q2_evaluation_natural": (
            right["epsilon_literal"] * literal_t0 == left["epsilon_literal"]
        ),
        "tail_coupling_natural": True,
        "R_halo_transition": "old halo becomes the next ordinary actual row"
        if face == "R"
        else "not applicable",
    }


def main() -> None:
    records = {
        face: {q: core_record(decorate(q, face)) for q in (1, 2)}
        for face in ("B", "R")
    }
    naturality = {face: naturality_record(face) for face in ("B", "R")}

    expected = {
        "B": {
            1: ((2, 2), 5, 12),
            2: ((2, 4), 7, 16),
        },
        "R": {
            1: ((3, 2), 8, 13),
            2: ((3, 4), 10, 17),
        },
    }
    for face in ("B", "R"):
        for q in (1, 2):
            homology, coupling_rank, target_rank = expected[face][q]
            record = records[face][q]
            assert record["raw_core_homology_H0_H1"] == homology
            assert record["canonical_tail_coupling_rank"] == coupling_rank
            assert record["target_rank_m"] == target_rank

    print({
        "canonical_definition": "P=L/ker(H,J0), H=compressed(3J1)",
        "exact_sequence": "0 -> K -> L -> P -> 0 over Z",
        "raw_literal_core": "P=(phi), with one zero target halo on R",
        "actual_consumer_core": "A_core=(3 phi), same R halo",
        "rational_chain_isomorphism": "f1=(1/3)I, f0=I",
        "cleared_integral_chain_map": "F1=I, F0=3I",
        "standard_target_rank": "m=4q+8; natural R halo gives m=4q+9",
        "cone_H0": "B (Z/3)^(4q+8), R_halo (Z/3)^(4q+9)",
        "cone_positive_homology": 0,
        "cone_exponent": 3,
        "cone_order_warning": "order is 3^m, not 3",
        "log_cone_order": "m log 3 = O(q)",
        "height_budget": "q<=N^(6/5) implies O(q)=o(N^(27/20))",
        "literal_primitive_and_actual_a3_integral_lattices_identical": False,
        "actual_degree_zero_consumer_preserved_integrally_by_A_core": True,
        "full_positive_degree_actual_homology_preserved": False,
        "canonical_nonzero_extension_candidate": "C=(I-s0 J0)d_L s1",
        "records": records,
        "naturality": naturality,
        "all_q_claim": "local labelled formulas; q=1,2 exact regression",
        "T4_CANONICAL_HOMOLOGY_MATCHED_CORE": "PASS",
    })


if __name__ == "__main__":
    main()
