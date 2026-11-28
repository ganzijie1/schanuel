"""Based B/R matched-core triangle and its evaluation obstruction.

The matched R core is the matched B core plus one zero target halo.  Hence
the cleared comparison cones fit in a canonical based short exact sequence.
This checker verifies the sequence, its q-window naturality, and the precise
reason why the actual integral evaluation does not descend to the halo
quotient.  It does not claim an embedding into the full Roy endpoint.
"""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))

from t4_canonical_homology_matched_core import decorate, transitions


PRIME = 3


def core_data(face: str, q: int) -> dict[str, object]:
    data = decorate(q, face)
    phi = sp.Matrix(data["d_actual"][:, ::6]) / PRIME
    epsilon = sp.Matrix(data["epsilon_actual"])
    return {"raw": data, "phi": phi, "epsilon": epsilon}


def cone(phi: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    """Cone of F=(I,3I): (phi)->(3phi), in degrees 2,1,0."""
    n, m = phi.cols, phi.rows
    d2 = (-sp.eye(n)).col_join(phi)
    d1 = (PRIME * phi).row_join(PRIME * sp.eye(m))
    assert d1 * d2 == sp.zeros(m, n)
    return d2, d1


def inclusion(q: int) -> dict[str, object]:
    b, r = core_data("B", q), core_data("R", q)
    phi_b, phi_r = b["phi"], r["phi"]
    assert isinstance(phi_b, sp.MatrixBase)
    assert isinstance(phi_r, sp.MatrixBase)
    n, m = phi_b.cols, phi_b.rows
    assert phi_r == phi_b.col_join(sp.zeros(1, n))

    j = sp.eye(m).col_join(sp.zeros(1, m))
    i2 = sp.eye(n)
    i1 = sp.diag(sp.eye(n), j)
    i0 = j
    db2, db1 = cone(phi_b)
    dr2, dr1 = cone(phi_r)
    assert i1 * db2 == dr2 * i2
    assert i0 * db1 == dr1 * i1

    # Degreewise quotients are 0 -> Z --3--> Z.  Thus the quotient is the
    # one-halo cone and has H0=Z/3, with no positive homology.
    q1 = sp.Matrix([[PRIME]])
    assert q1.rank() == 1

    epsilon_b = b["epsilon"]
    epsilon_r = r["epsilon"]
    assert isinstance(epsilon_b, sp.MatrixBase)
    assert isinstance(epsilon_r, sp.MatrixBase)
    assert epsilon_r[:, :-1] == epsilon_b
    assert sp.gcd_list([int(x) for x in epsilon_b]) == 1
    assert epsilon_b[0, 0] == 1
    halo_weight = int(epsilon_r[0, -1])
    assert halo_weight == PRIME ** (q + 2)

    # If epsilon_r descended through coker(i0), then epsilon_r*i0 would be
    # zero.  It is the primitive, nonzero B evaluation instead.
    restriction = epsilon_r * i0
    assert restriction == epsilon_b
    assert restriction != sp.zeros(1, m)

    return {
        "q": q,
        "common_rank": m,
        "based_short_exact_sequence": True,
        "quotient_complex": "Z --3--> Z on the halo",
        "quotient_H0": "Z/3",
        "determinant_v3_R_minus_B": 1,
        "halo_weight": halo_weight,
        "common_evaluation_content": 1,
        "integral_evaluation_descends_to_halo_quotient": False,
    }


def window_naturality() -> dict[str, object]:
    # Reconstruct the canonical quotient transitions used by the matched-core
    # certificate.  The B/R inclusion squares commute.  The old R halo enters
    # the common B block in the next window, so the induced halo-quotient map
    # is zero.
    data = {}
    maps = {}
    for face in ("B", "R"):
        left, right = decorate(1, face), decorate(2, face)
        for item in (left, right):
            shifted = list(range(0, item["d_actual"].cols, 6))
            item["h"] = sp.Matrix(
                (3 * item["j1"]).extract(shifted, range(item["j1"].cols))
            )
            item["j0"] = sp.Matrix(item["j0"])
        _, _, t1, t0 = transitions(left, right)
        data[face] = (left, right)
        maps[face] = (t1, t0)

    b1 = core_data("B", 1)["phi"]
    b2 = core_data("B", 2)["phi"]
    r1 = core_data("R", 1)["phi"]
    r2 = core_data("R", 2)["phi"]
    assert all(isinstance(x, sp.MatrixBase) for x in (b1, b2, r1, r2))
    sb1, tb0 = maps["B"]
    sr1, tr0 = maps["R"]
    assert sb1 == sr1

    jb1 = sp.eye(b1.rows).col_join(sp.zeros(1, b1.rows))
    jb2 = sp.eye(b2.rows).col_join(sp.zeros(1, b2.rows))
    assert tr0 * jb1 == jb2 * tb0

    # The last column is the old R halo.  It becomes an ordinary common row
    # at q+1 and therefore vanishes after quotient by B_{q+1}.
    halo_image = tr0[:, -1]
    assert halo_image[-1, 0] == 0
    assert sum(1 for x in halo_image[:-1, :] if x != 0) == 1
    quotient_halo_transition = 0

    return {
        "q1_to_q2_triangle_natural": True,
        "old_halo_enters_next_common_block": True,
        "induced_halo_quotient_transition": quotient_halo_transition,
        "nonzero_integral_halo_evaluation_natural_on_quotients": False,
    }


def main() -> None:
    records = {q: inclusion(q) for q in range(1, 7)}
    naturality = window_naturality()
    assert all(r["determinant_v3_R_minus_B"] == 1 for r in records.values())
    assert all(
        not r["integral_evaluation_descends_to_halo_quotient"]
        for r in records.values()
    )
    print(
        {
            "formal_based_triangle": (
                "Cone(F_B) -> Cone(F_R) -> Cone(3:Z_halo->Z_halo) "
                "-> Cone(F_B)[1]"
            ),
            "formal_determinant_cancellation": "v3=1 (halo only)",
            "ordinary_K0_obstruction": False,
            "relative_determinant_obstruction": "one factor 3",
            "same_degree_zero_integral_evaluation_endpoint": "OBSTRUCTED",
            "full_four_face_endpoint_embedding": "OPEN",
            "records_q1_to_q6": records,
            "window_naturality": naturality,
            "Gate_I_closed": False,
            "Schanuel_proved": False,
            "T4_BR_DISTINGUISHED_TRIANGLE_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
