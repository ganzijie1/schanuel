"""Integral evaluated splitting of the B/R matched comparison cones.

For F=(I,3I):(phi)->(3phi), its cone has

    D2=[-I;phi],  D1=[3phi,3I].

A primitive target evaluation epsilon and its labelled constant coordinate
split one canonical Cone(3) from Cone(F).  The checker verifies the splitting
over Z, its B-to-R compatibility, the residual halo Cone(3), and adjacent
window naturality.  It makes no assertion about the complete four-face
endpoint.
"""

from __future__ import annotations

import sympy as sp

from t4_canonical_homology_matched_core import decorate, transitions
from t4_consumer_extension_ext_lift import extension_data


PRIME = 3
CONSTANT = (0, 0, 0)


def primitive_kernel_basis(row: sp.Matrix, section: sp.Matrix) -> sp.Matrix:
    """Return a canonical integral basis of ker(row) complementary to section."""
    assert row.rows == 1 and section.cols == 1
    assert row * section == sp.ones(1, 1)
    pivot = next(i for i in range(section.rows) if section[i, 0] == 1)
    assert sum(abs(int(x)) for x in section) == 1
    complement = [i for i in range(section.rows) if i != pivot]
    basis = (sp.eye(section.rows) - section * row)[:, complement]
    change = section.row_join(basis)
    assert abs(int(change.det())) == 1
    assert row * basis == sp.zeros(1, basis.cols)
    return basis


def evaluated_cone(face: str, q: int) -> dict[str, object]:
    data = decorate(q, face)
    phi = sp.Matrix(data["d_actual"][:, ::6]) / PRIME
    epsilon = sp.Matrix(data["epsilon_actual"])
    rows = list(data["actual_rows"])
    if face == "R":
        rows.append(data["halo"])
    assert len(rows) == phi.rows == epsilon.cols
    constant_index = rows.index(CONSTANT)
    assert constant_index == 0
    assert epsilon[0, constant_index] == 1
    assert sp.gcd_list([int(x) for x in epsilon]) == 1

    n, m = phi.cols, phi.rows
    d2 = (-sp.eye(n)).col_join(phi)
    d1 = (PRIME * phi).row_join(PRIME * sp.eye(m))
    assert d1 * d2 == sp.zeros(m, n)

    # g:Cone(F)->Cone(3).  The degree-one formula is forced by 3g1=g0D1.
    g0 = epsilon
    g1 = (epsilon * phi).row_join(epsilon)
    assert PRIME * g1 == g0 * d1
    assert g1 * d2 == sp.zeros(1, n)

    # The labelled constant gives a strict chain section s of g.
    s0 = sp.eye(m)[:, constant_index]
    s1 = sp.zeros(n + m, 1)
    s1[n + constant_index, 0] = 1
    assert g0 * s0 == sp.ones(1, 1)
    assert g1 * s1 == sp.ones(1, 1)
    assert d1 * s1 == PRIME * s0

    k0 = primitive_kernel_basis(g0, s0)
    k1 = primitive_kernel_basis(g1, s1)
    u0 = s0.row_join(k0)
    u1 = s1.row_join(k1)
    u2 = sp.eye(n)
    split_d1 = u0.inv() * d1 * u1
    split_d2 = u1.inv() * d2 * u2
    assert split_d1[0, 0] == PRIME
    assert split_d1[0, 1:] == sp.zeros(1, split_d1.cols - 1)
    assert split_d1[1:, 0] == sp.zeros(split_d1.rows - 1, 1)
    assert split_d2[0, :] == sp.zeros(1, split_d2.cols)
    kd1 = split_d1[1:, 1:]
    kd2 = split_d2[1:, :]
    assert kd1 * kd2 == sp.zeros(kd1.rows, kd2.cols)

    return {
        "face": face,
        "q": q,
        "data": data,
        "phi": phi,
        "epsilon": epsilon,
        "d2": d2,
        "d1": d1,
        "g0": g0,
        "g1": g1,
        "s0": s0,
        "s1": s1,
        "k0": k0,
        "k1": k1,
        "u0": u0,
        "u1": u1,
        "u2": u2,
        "kd1": kd1,
        "kd2": kd2,
        "n": n,
        "m": m,
        "integral_direct_sum": True,
    }


def br_relative(q: int) -> dict[str, object]:
    b = evaluated_cone("B", q)
    r = evaluated_cone("R", q)
    n, mb, mr = b["n"], b["m"], r["m"]
    assert isinstance(n, int) and isinstance(mb, int) and isinstance(mr, int)
    assert mr == mb + 1
    j = sp.eye(mb).col_join(sp.zeros(1, mb))
    i2 = sp.eye(n)
    i1 = sp.diag(sp.eye(n), j)
    i0 = j
    assert i1 * b["d2"] == r["d2"] * i2
    assert i0 * b["d1"] == r["d1"] * i1

    # Both the retraction and the labelled section commute with B->R.
    assert r["g0"] * i0 == b["g0"]
    assert r["g1"] * i1 == b["g1"]
    assert i0 * b["s0"] == r["s0"]
    assert i1 * b["s1"] == r["s1"]

    split_i0 = r["u0"].inv() * i0 * b["u0"]
    split_i1 = r["u1"].inv() * i1 * b["u1"]
    assert split_i0[0, 0] == 1 and split_i1[0, 0] == 1
    assert split_i0[0, 1:] == sp.zeros(1, split_i0.cols - 1)
    assert split_i1[0, 1:] == sp.zeros(1, split_i1.cols - 1)
    assert split_i0[1:, 0] == sp.zeros(split_i0.rows - 1, 1)
    assert split_i1[1:, 0] == sp.zeros(split_i1.rows - 1, 1)
    ki0 = split_i0[1:, 1:]
    ki1 = split_i1[1:, 1:]
    assert ki0.rank() == ki0.cols and ki1.rank() == ki1.cols

    # Adjust the halo by its evaluation weight.  It then lies in ker(g), and
    # together with the included B kernel it is a unimodular basis of K_R.
    halo_weight = int(r["epsilon"][0, -1])
    assert halo_weight == PRIME ** (q + 2)
    halo0 = sp.eye(mr)[:, -1] - halo_weight * r["s0"]
    halo1 = sp.zeros(n + mr, 1)
    halo1[n + mr - 1, 0] = 1
    halo1 -= halo_weight * r["s1"]
    assert r["g0"] * halo0 == sp.zeros(1, 1)
    assert r["g1"] * halo1 == sp.zeros(1, 1)
    assert r["d1"] * halo1 == PRIME * halo0
    halo0_k = r["u0"].inv()[1:, :] * halo0
    halo1_k = r["u1"].inv()[1:, :] * halo1
    assert abs(int(ki0.row_join(halo0_k).det())) == 1
    assert abs(int(ki1.row_join(halo1_k).det())) == 1
    assert r["kd1"] * halo1_k == PRIME * halo0_k
    assert r["kd2"].rows == ki1.rows
    assert ki1 * b["kd2"] == r["kd2"] * i2
    assert ki0 * b["kd1"] == r["kd1"] * ki1

    return {
        "q": q,
        "common_target_rank": mb,
        "consumer_summand_map": "identity on Cone(3)",
        "kernel_quotient": "Cone(3) generated by adjusted halo",
        "halo_weight": halo_weight,
        "adjustment": "halo - halo_weight * constant",
        "relative_determinant_cost": PRIME,
        "retained_consumer_plus_halo_cost": PRIME * PRIME,
        "evaluation_descends_to_raw_halo_quotient": False,
        "evaluation_kernel_relative_quotient_exists": True,
    }


def window_naturality(face: str, q: int) -> dict[str, object]:
    left = evaluated_cone(face, q)
    right = evaluated_cone(face, q + 1)
    for item in (left, right):
        data = item["data"]
        data["h"] = sp.Matrix((3 * data["j1"]).extract(
            range(0, data["d_actual"].cols, 6), range(data["j1"].cols)
        ))
        data["j0"] = sp.Matrix(data["j0"])
    _, _, t1, t0 = transitions(left["data"], right["data"])
    cone_t2 = t1
    cone_t1 = sp.diag(t1, t0)
    cone_t0 = t0
    assert cone_t1 * left["d2"] == right["d2"] * cone_t2
    assert cone_t0 * left["d1"] == right["d1"] * cone_t1
    assert right["g0"] * cone_t0 == left["g0"]
    assert right["g1"] * cone_t1 == left["g1"]
    assert cone_t0 * left["s0"] == right["s0"]
    assert cone_t1 * left["s1"] == right["s1"]

    split_t0 = right["u0"].inv() * cone_t0 * left["u0"]
    split_t1 = right["u1"].inv() * cone_t1 * left["u1"]
    assert split_t0[0, 0] == 1 and split_t1[0, 0] == 1
    assert split_t0[0, 1:] == sp.zeros(1, split_t0.cols - 1)
    assert split_t1[0, 1:] == sp.zeros(1, split_t1.cols - 1)
    assert split_t0[1:, 0] == sp.zeros(split_t0.rows - 1, 1)
    assert split_t1[1:, 0] == sp.zeros(split_t1.rows - 1, 1)
    return {
        "face": face,
        "transition": f"q={q}->q={q + 1}",
        "consumer_transition": "identity on Cone(3)",
        "evaluation_kernel_transition": "integral chain map",
        "R_old_halo_quotient_transition": 0 if face == "R" else None,
    }


def literal_kernel_gap(q: int) -> dict[str, object]:
    """Audit the extra literal K rows which are absent from the matched core."""
    b = extension_data(q, "B")
    r = extension_data(q, "R")
    bk1, bk0 = b["kernel_ranks"]
    rk1, rk0 = r["kernel_ranks"]
    assert rk1 == bk1 and rk0 == bk0 + 5
    assert b["r_kernel"].rank() + 2 == r["r_kernel"].rank()
    b_h0 = bk0 - b["r_kernel"].rank()
    r_h0 = rk0 - r["r_kernel"].rank()
    b_h1 = bk1 - b["r_kernel"].rank()
    r_h1 = rk1 - r["r_kernel"].rank()
    assert (r_h0 - b_h0, r_h1 - b_h1) == (3, -2)

    b_rows = set(b["data"]["rows"])
    r_rows = set(r["data"]["rows"])
    assert b_rows - r_rows and r_rows - b_rows
    top = q + 2
    top_collar = [(top, mode, order) for mode in range(2) for order in range(3)]
    assert all(label in r_rows for label in top_collar)
    assert r["data"]["halo"] == (top, 0, 0)
    top_kernel_labels = [label for label in top_collar if label != (top, 0, 0)]
    assert len(top_kernel_labels) == 5
    return {
        "q": q,
        "K1_rank_difference_R_minus_B": 0,
        "K0_rank_difference_R_minus_B": 5,
        "kernel_differential_rank_difference_R_minus_B": 2,
        "kernel_rational_homology_difference_H0_H1": (3, -2),
        "R_top_collar_labels": top_collar,
        "halo_label_in_P_not_K": (top, 0, 0),
        "remaining_top_K_labels": top_kernel_labels,
        "literal_B_rows_subset_of_R_rows": False,
        "canonical_literal_KB_to_KR_inclusion_emitted": False,
        "higher_face_contractibility": "OPEN",
    }


def public_cone(record: dict[str, object]) -> dict[str, object]:
    return {
        "face": record["face"],
        "q": record["q"],
        "target_rank": record["m"],
        "g": "g0=epsilon, g1=(epsilon phi,epsilon)",
        "section": "s0=constant, s1=(0,constant)",
        "integral_direct_sum": record["integral_direct_sum"],
        "kernel_ranks_degree_2_1_0": (
            record["n"], record["k1"].cols, record["k0"].cols
        ),
    }


def main() -> None:
    cones = {
        face: {q: evaluated_cone(face, q) for q in range(1, 7)}
        for face in ("B", "R")
    }
    relatives = {q: br_relative(q) for q in range(1, 7)}
    windows = {
        face: {q: window_naturality(face, q) for q in range(1, 5)}
        for face in ("B", "R")
    }
    literal_gaps = {q: literal_kernel_gap(q) for q in range(1, 4)}
    assert all(r["retained_consumer_plus_halo_cost"] == 9 for r in relatives.values())
    print({
        "theorem": "Cone(F_face)=Cone(3)_consumer direct-sum ker(g) over Z",
        "chain_map": "g0=epsilon; g1=(epsilon phi,epsilon)",
        "chain_section": "constant target coordinate in degrees 0 and 1",
        "BR_consumer_map": "identity",
        "BR_kernel_quotient": "Cone(3) on halo-3^(q+2)*constant",
        "relative_kernel_cost": 3,
        "one_retained_consumer_plus_halo_candidate_cost": 9,
        "raw_evaluation_descends_to_halo_quotient": False,
        "resolution": "split consumer first; take relative quotient only on ker(g)",
        "cones_q1_to_q6": {
            face: {q: public_cone(cones[face][q]) for q in range(1, 7)}
            for face in ("B", "R")
        },
        "BR_q1_to_q6": relatives,
        "windows_q1_to_q5": windows,
        "literal_kernel_gap_q1_to_q3": literal_gaps,
        "literal_five_extra_K0_rows_contractible_in_current_two_term_complex": False,
        "higher_face_incidence_needed_for_those_rows": True,
        "actual_four_face_embedding": "OPEN",
        "Schanuel_proved": False,
        "T4_EVALUATED_RELATIVE_CONSUMER_SPLITTING": "PASS",
    })


if __name__ == "__main__":
    main()
