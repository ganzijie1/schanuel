"""Exact single-window audit of the canonical B/R extension class.

This deliberately does not solve the large simultaneous q=1 -> q=2 system.
It tests each canonical packet over Q and Z, and records that choosing the
nullhomotopies naturally across windows remains a separate open problem.
"""

from __future__ import annotations

import sympy as sp
from flint import fmpz_mat, nmod_mat

from t4_canonical_homology_matched_core import (
    decorate,
    source_section,
    target_section,
)


def packet(q: int, face: str) -> dict:
    data = decorate(q, face)
    d_l = sp.Matrix(data["d_literal"])
    j0 = sp.Matrix(data["j0"])
    j1 = sp.Matrix(data["j1"])
    shifted = list(range(0, data["d_actual"].cols, 6))
    h = sp.Matrix((3 * j1).extract(shifted, range(j1.cols)))
    s1 = source_section(data)
    s0 = target_section(data, face)

    extra1 = [i for i in range(h.cols) if not any(s1[i, j] for j in range(s1.cols))]
    extra0 = [i for i in range(j0.cols) if not any(s0[i, j] for j in range(s0.cols))]
    b1 = (sp.eye(h.cols) - s1 * h)[:, extra1]
    b0 = (sp.eye(j0.cols) - s0 * j0)[:, extra0]
    assert b1.extract(extra1, range(b1.cols)) == sp.eye(len(extra1))
    assert b0.extract(extra0, range(b0.cols)) == sp.eye(len(extra0))

    d_k = (d_l * b1).extract(extra0, range(b1.cols))
    d_p = sp.Matrix(data["d_actual"][:, ::6]) / 3
    c_lower = ((sp.eye(d_l.rows) - s0 * j0) * d_l * s1).extract(
        extra0, range(s1.cols)
    )
    assert d_l * b1 == b0 * d_k
    assert d_l * s1 == s0 * d_p + b0 * c_lower

    # Column-major vectorization of d_K H1 - H0 d_P = C_lower.
    hom_d = sp.kronecker_product(sp.eye(d_p.cols), d_k).row_join(
        -sp.kronecker_product(d_p.T, sp.eye(d_k.rows))
    )
    rhs = sp.Matrix.vstack(*[c_lower[:, j] for j in range(c_lower.cols)])

    left = sp.Matrix.hstack(*d_k.T.nullspace()).T
    cycles = sp.Matrix.hstack(*d_p.nullspace())
    homology_projection = left * c_lower * cycles
    assert homology_projection == sp.zeros(left.rows, cycles.cols)

    epsilon_k = sp.Matrix(data["epsilon_literal"]) * b0
    assert epsilon_k == sp.zeros(1, b0.cols)
    return {
        "face": face,
        "q": q,
        "d_k": d_k,
        "d_p": d_p,
        "c_lower": c_lower,
        "hom_d": hom_d,
        "rhs": rhs,
        "homology_projection_shape": homology_projection.shape,
        "epsilon_k": epsilon_k,
    }


def row_hnf_membership(matrix: sp.Matrix, rhs: sp.Matrix) -> bool:
    """Test rhs in the integral column lattice of matrix, without a witness."""
    mt = fmpz_mat([[int(v) for v in row] for row in matrix.T.tolist()])
    hnf = mt.hnf()
    rows = [
        [int(hnf[i, j]) for j in range(hnf.ncols())]
        for i in range(hnf.nrows())
        if any(hnf[i, j] for j in range(hnf.ncols()))
    ]
    basis = sp.Matrix(rows)
    pivots = basis.rref()[1]
    square = fmpz_mat(
        [[int(basis[i, j]) for i in range(basis.rows)] for j in pivots]
    )
    target = fmpz_mat([[int(rhs[j])] for j in pivots])
    coordinates = square.solve(target)
    z = sp.Matrix(
        [[sp.Rational(int(coordinates[i, 0].numerator), int(coordinates[i, 0].denominator))
          for i in range(coordinates.nrows())]]
    )
    assert z * basis == rhs.T
    return all(coordinates[i, 0].denominator == 1 for i in range(coordinates.nrows()))


def mod2_obstruction(matrix: sp.Matrix, rhs: sp.Matrix) -> tuple[int, int]:
    a = fmpz_mat([[int(v) for v in row] for row in matrix.tolist()])
    ab = fmpz_mat([[int(v) for v in row] for row in matrix.row_join(rhs).tolist()])
    rank = nmod_mat(a, 2).rank()
    augmented_rank = nmod_mat(ab, 2).rank()
    return rank, augmented_rank


def main() -> None:
    records = {}
    for face in ("B", "R"):
        records[face] = {}
        for q in (1, 2):
            data = packet(q, face)
            # Vanishing homology projection is the exact two-term Q criterion.
            rational_solution = True
            mod2 = mod2_obstruction(data["hom_d"], data["rhs"])
            if face == "B":
                integral_solution = row_hnf_membership(data["hom_d"], data["rhs"])
                assert integral_solution
            else:
                assert mod2[1] == mod2[0] + 1
                integral_solution = False
            records[face][q] = {
                "Q_solution": rational_solution,
                "Z_solution": integral_solution,
                "homology_projection_shape": data["homology_projection_shape"],
                "mod2_rank_and_augmented_rank": mod2,
                "evaluation_condition_automatic": True,
            }

    assert records["B"][1]["mod2_rank_and_augmented_rank"] == (63, 63)
    assert records["B"][2]["mod2_rank_and_augmented_rank"] == (129, 129)
    assert records["R"][1]["mod2_rank_and_augmented_rank"] == (99, 100)
    assert records["R"][2]["mod2_rank_and_augmented_rank"] == (169, 170)
    print("records=", records)
    print("q1_to_q2_natural_nullhomotopy=OPEN")
    print("T4_CANONICAL_EXTENSION_CLASS_SOLVER=PASS")


if __name__ == "__main__":
    main()
