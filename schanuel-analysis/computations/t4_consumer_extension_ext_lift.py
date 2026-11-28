"""Transport the canonical literal extension to the a=3 consumer core.

For the split exact two-term extension 0 -> K -> L -> P -> 0, the quotient
is P=(phi) and the actual consumer core is A=(3 phi).  The integral isogeny
F:P->A has F1=I and F0=3I.  Because F1 is literally the identity, the lower
coupling C:P1->K0 can be retained unchanged.  This gives an explicit lift in
Ext^1(A,K), rather than a nonexistent pushout in the quotient variable.
"""

from __future__ import annotations

from collections import Counter

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_canonical_homology_matched_core import (
    decorate,
    source_section,
    target_section,
    transitions,
)


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def split_kernel_basis(projection: sp.Matrix, section: sp.Matrix) -> sp.Matrix:
    """Canonical integral kernel basis from a coordinate section.

    The section selects quotient labels.  Projecting every remaining standard
    basis vector by I-section*projection gives a unitriangular kernel basis.
    """
    assert projection * section == sp.eye(projection.rows)
    selected = {
        next(i for i in range(section.rows) if section[i, j])
        for j in range(section.cols)
    }
    complement = [i for i in range(section.rows) if i not in selected]
    coordinate_complement = sp.eye(section.rows)[:, complement]
    basis = (sp.eye(section.rows) - section * projection) * coordinate_complement
    change = section.row_join(basis)
    assert abs(int(change.det())) == 1
    assert projection * basis == sp.zeros(projection.rows, basis.cols)
    return basis


def extension_data(q: int, face: str) -> dict:
    data = decorate(q, face)
    d_literal = sp.Matrix(data["d_literal"])
    d_actual = sp.Matrix(data["d_actual"])
    j0 = sp.Matrix(data["j0"])
    j1 = sp.Matrix(data["j1"])
    shifted = list(range(0, d_actual.cols, 6))
    h = sp.Matrix((3 * j1).extract(shifted, range(j1.cols)))
    s1 = source_section(data)
    s0 = target_section(data, face)
    k1 = split_kernel_basis(h, s1)
    k0 = split_kernel_basis(j0, s0)
    u1 = s1.row_join(k1)
    u0 = s0.row_join(k0)

    d_split = u0.inv() * d_literal * u1
    n, m = h.rows, j0.rows
    phi = d_actual.extract(range(d_actual.rows), shifted) / 3
    coupling = d_split[m:, :n]
    r_kernel = d_split[m:, n:]
    assert d_split == phi.row_join(sp.zeros(m, k1.cols)).col_join(
        coupling.row_join(r_kernel)
    )
    assert coupling.rank() > 0

    # Integral Ext lift beta in Ext^1(A_core,K).  Pullback along F has the
    # original coupling because F1=I.  This is the special lifting mechanism.
    d_lift = (3 * phi).row_join(sp.zeros(m, k1.cols)).col_join(
        coupling.row_join(r_kernel)
    )
    f1 = sp.eye(n + k1.cols)
    f0 = sp.diag(3 * sp.eye(m), sp.eye(k0.cols))
    assert d_lift * f1 == f0 * d_split

    # The mapping cone has the same homology as Cone(F): the kernel part is
    # mapped by the identity and hence contributes a contractible cone.
    cone_d1 = d_lift.row_join(f0)
    cone_d2 = (-f1).col_join(d_split)
    assert cone_d1 * cone_d2 == sp.zeros(cone_d1.rows, cone_d2.cols)
    cone_h0_smith = smith_nonzero(cone_d1)
    assert Counter(cone_h0_smith) == Counter({1: k0.cols, 3: m})
    assert cone_d1.rank() == cone_d1.rows
    assert cone_d2.rank() == cone_d2.cols
    assert cone_d1.cols - cone_d1.rank() == cone_d2.rank()

    epsilon_literal = sp.Matrix(data["epsilon_literal"])
    epsilon_p = sp.Matrix(data["epsilon_actual"])
    epsilon_split = epsilon_literal * u0
    epsilon_lift = epsilon_p.row_join(sp.zeros(1, k0.cols))
    assert epsilon_split == epsilon_p.row_join(sp.zeros(1, k0.cols))
    assert epsilon_lift * f0 == 3 * epsilon_split

    # Modulo 3 the actual evaluation descends to the a=3 consumer.  The
    # coupling lands in K0 and therefore does not alter its A0 coordinate.
    assert all(int(x) % 3 == 0 for x in epsilon_lift * d_lift)

    # Primitive-evaluation rational normalization.  Keeping f0=I forces
    # f1=(1/3)I on P1; with identity on K the target coupling must be 3C.
    d_lift_primitive = (3 * phi).row_join(
        sp.zeros(m, k1.cols)
    ).col_join((3 * coupling).row_join(r_kernel))
    f1_primitive = sp.diag(sp.Rational(1, 3) * sp.eye(n), sp.eye(k1.cols))
    f0_primitive = sp.eye(m + k0.cols)
    assert d_lift_primitive * f1_primitive == f0_primitive * d_split
    assert epsilon_lift * f0_primitive == epsilon_split
    assert any(sp.denom(x) == 3 for x in f1_primitive)

    return {
        "face": face,
        "q": q,
        "data": data,
        "h": h,
        "j0": j0,
        "s1": s1,
        "s0": s0,
        "u1": u1,
        "u0": u0,
        "phi": phi,
        "coupling": coupling,
        "r_kernel": r_kernel,
        "d_split": d_split,
        "d_lift": d_lift,
        "d_lift_primitive": d_lift_primitive,
        "f1": f1,
        "f0": f0,
        "f1_primitive": f1_primitive,
        "f0_primitive": f0_primitive,
        "epsilon_split": epsilon_split,
        "epsilon_lift": epsilon_lift,
        "target_rank": m,
        "kernel_ranks": (k1.cols, k0.cols),
        "coupling_rank": coupling.rank(),
        "cone_H0": f"(Z/3)^{m}",
        "cone_positive_homology_zero": True,
        "cone_torsion_order": 3**m,
        "evaluation_identity": "epsilon_E F0 = 3 epsilon_L",
        "primitive_rational_model": "coupling=3C, f1=diag((1/3)I,I_K1), f0=I",
        "mod3_a3_consumer_preserved": True,
    }


def naturality(face: str) -> dict:
    left = extension_data(1, face)
    right = extension_data(2, face)
    # transitions() consumes the canonical quotient projections as cached
    # fields on the underlying comparison records.
    left["data"]["h"] = left["h"]
    right["data"]["h"] = right["h"]
    left["data"]["j0"] = left["j0"]
    right["data"]["j0"] = right["j0"]
    lt1, lt0, pt1, pt0 = transitions(left["data"], right["data"])

    # Express the literal transitions in the canonical P+K splittings.
    split_t1 = right["u1"].inv() * lt1 * left["u1"]
    split_t0 = right["u0"].inv() * lt0 * left["u0"]
    n_l, m_l = left["phi"].cols, left["phi"].rows
    n_r, m_r = right["phi"].cols, right["phi"].rows
    assert split_t1[:n_r, :n_l] == pt1
    assert split_t0[:m_r, :m_l] == pt0
    assert split_t1[n_r:, :n_l] == sp.zeros(
        split_t1.rows - n_r, n_l
    )
    assert split_t0[m_r:, :m_l] == sp.zeros(
        split_t0.rows - m_r, m_l
    )

    # The same block transitions are chain maps for the transported
    # extensions; this simultaneously checks naturality of C and R_K.
    assert split_t0 * left["d_split"] == right["d_split"] * split_t1
    assert split_t0 * left["d_lift"] == right["d_lift"] * split_t1
    assert right["f1"] * split_t1 == split_t1 * left["f1"]
    assert right["f0"] * split_t0 == split_t0 * left["f0"]
    assert right["epsilon_lift"] * split_t0 == left["epsilon_lift"]
    return {
        "q1_to_q2_extension_natural": True,
        "q1_to_q2_isogeny_natural": True,
        "q1_to_q2_evaluation_natural": True,
        "R_halo_required": face == "R",
    }


def variance_and_denominator_counterexamples() -> dict:
    # A pushout of 0->K->L->P needs K->K', not P->A.  Composing the quotient
    # with a nonsurjective P->A does not even remain an extension of A.
    # Example: Z -> Z, p |-> 3p has cokernel Z/3.
    composed_image_index = 3

    # Evaluation-preserving rational comparison P_Q -> A_Q has f0=1 and
    # chain identity 3*f1=f0, forcing f1=1/3.  Thus no integral primitive
    # evaluation-preserving map exists already for phi=[1].
    f0 = sp.Integer(1)
    f1 = sp.solve(sp.Eq(3 * sp.Symbol("x"), f0))[0]
    assert f1 == sp.Rational(1, 3)

    # General Ext descent is not automatic.  Over Z, Ext^1(Z/3,Z)=Z/3,
    # while Ext^1(Z,Z)=0.  Pullback along Z -> Z/3 therefore has zero image,
    # so a prescribed nonzero class cannot be obtained by quotient-variable
    # transport.  The current two-term lift works only because its explicit
    # coupling factors through the identity F1.
    return {
        "ordinary_pushout_along_quotient_map_defined": False,
        "composition_Z_to_Z_to_Z_by_3_is_surjective": False,
        "composition_cokernel": f"Z/{composed_image_index}",
        "primitive_evaluation_forces_rational_f1": str(f1),
        "minimal_denominator": 3,
        "general_Ext_lift_counterexample": (
            "for F:P=Z/3 -> A=Z the zero map, F^*:Ext^1(Z,Z)=0 "
            "-> Ext^1(Z/3,Z)=Z/3 cannot hit a nonzero alpha"
        ),
        "special_current_supplier": "F1=I lets beta use the same coupling C",
    }


def public_record(record: dict) -> dict:
    return {key: value for key, value in record.items() if key not in {
        "data", "h", "j0", "s1", "s0", "u1", "u0", "phi",
        "coupling", "r_kernel", "d_split", "d_lift", "d_lift_primitive",
        "f1", "f0", "f1_primitive", "f0_primitive",
        "epsilon_split", "epsilon_lift",
    }}


def main() -> None:
    records = {
        face: {q: extension_data(q, face) for q in (1, 2)}
        for face in ("B", "R")
    }
    expected = {
        "B": {1: (12, 5), 2: (16, 7)},
        "R": {1: (13, 8), 2: (17, 10)},
    }
    for face in ("B", "R"):
        for q in (1, 2):
            target_rank, coupling_rank = expected[face][q]
            assert records[face][q]["target_rank"] == target_rank
            assert records[face][q]["coupling_rank"] == coupling_rank

    print({
        "extension_direction": "0 -> K -> E -> A_core -> 0",
        "transport_type": "Ext lift along F in the first (contravariant) variable",
        "transported_differential": "[[3 phi,0],[C,R_K]]",
        "integral_extension_map": "F_tilde1=diag(I,I_K1), F_tilde0=diag(3I,I_K0)",
        "evaluation": "epsilon_E=(epsilon_A,0), epsilon_E F_tilde0=3 epsilon_L",
        "primitive_rational_normalization": "coupling=3C, f1=(1/3)I on P1, f0=I",
        "consumer": "evaluation modulo 3 on A0; K0 is evaluation-zero",
        "torsion": "H0 Cone(F_tilde)=(Z/3)^m; positive homology zero",
        "records": {
            face: {q: public_record(records[face][q]) for q in (1, 2)}
            for face in ("B", "R")
        },
        "naturality": {face: naturality(face) for face in ("B", "R")},
        "counterexamples": variance_and_denominator_counterexamples(),
        "all_q_scope": "formula-level when labelled quotient and coupling transitions exist; exact regression q=1,2",
        "T4_CONSUMER_EXTENSION_EXT_LIFT": "PASS",
    })


if __name__ == "__main__":
    main()
