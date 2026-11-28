"""Low-memory audit of the R-face integral extension obstruction.

The large Kronecker system for d_K H1-H0 d_P=C is unnecessary modulo two.
Over a field its obstruction is the induced map H1(P)->H0(K).  This checker
constructs that map directly and also tests two contractible stabilizations.
"""

from __future__ import annotations

import sympy as sp
from flint import nmod_mat

from t4_canonical_homology_matched_core import (
    decorate,
    source_section,
    target_section,
)
from t4_production_conormal_window_embedding import source_labels


def mod2(matrix: sp.MatrixBase) -> nmod_mat:
    return nmod_mat([[int(value) % 2 for value in row] for row in matrix.tolist()], 2)


def first_columns(matrix: nmod_mat, number: int) -> nmod_mat:
    return nmod_mat(
        [[matrix[i, j] for j in range(number)] for i in range(matrix.nrows())], 2
    )


def direct_sum(left: nmod_mat, right: nmod_mat) -> nmod_mat:
    result = nmod_mat(left.nrows() + right.nrows(), left.ncols() + right.ncols(), 2)
    for i in range(left.nrows()):
        for j in range(left.ncols()):
            result[i, j] = left[i, j]
    for i in range(right.nrows()):
        for j in range(right.ncols()):
            result[left.nrows() + i, left.ncols() + j] = right[i, j]
    return result


def packet(q: int) -> dict:
    data = decorate(q, "R")
    d_l = sp.Matrix(data["d_literal"])
    j0 = sp.Matrix(data["j0"])
    j1 = sp.Matrix(data["j1"])
    shifted = list(range(0, data["d_actual"].cols, 6))
    h = sp.Matrix((3 * j1).extract(shifted, range(j1.cols)))
    s1 = source_section(data)
    s0 = target_section(data, "R")

    extra1 = [i for i in range(h.cols) if not any(s1[i, j] for j in range(s1.cols))]
    extra0 = [i for i in range(j0.cols) if not any(s0[i, j] for j in range(s0.cols))]
    b1 = (sp.eye(h.cols) - s1 * h)[:, extra1]
    d_k = (d_l * b1).extract(extra0, range(b1.cols))
    d_p = sp.Matrix(data["d_actual"][:, ::6]) / 3
    coupling = ((sp.eye(d_l.rows) - s0 * j0) * d_l * s1).extract(
        extra0, range(s1.cols)
    )
    labels = source_labels(q, modes=2, orders=3)
    label_index = {label: i for i, label in enumerate(labels)}
    extra_row_labels = [data["rows"][i] for i in extra0]

    dk2, dp2, c2 = mod2(d_k), mod2(d_p), mod2(coupling)
    assert dk2.rank() == 0  # Every canonical kernel differential entry is even.

    nullspace, nullity = dp2.nullspace()
    cycles = first_columns(nullspace, nullity)
    obstruction = c2 * cycles  # H0(K)=K0 because d_K=0 modulo two.

    # There are q explicit, disjoint obstruction cycles.  The formula uses
    # global labels and hence is compatible with every adjacent inclusion.
    explicit_cycles = nmod_mat(dp2.ncols(), q, 2)
    for r in range(q):
        for label in ((r, 0, 0), (r, 0, 2), (r, 1, 0), (r + 1, 1, 1)):
            explicit_cycles[label_index[label], r] = 1
    assert dp2 * explicit_cycles == nmod_mat(dp2.nrows(), q, 2)
    explicit_images = c2 * explicit_cycles
    assert explicit_images.rank() == q
    for r in range(q):
        expected_row = extra_row_labels.index((r + 2, 0, 2))
        support = [i for i in range(explicit_images.nrows()) if explicit_images[i, r]]
        assert support == [expected_row]

    # Direct computation agrees: the complete induced obstruction has rank q.
    assert obstruction.rank() == q

    # Killing the already-present zero halo by adjoining a source mapping by
    # one to it leaves H1(P), and therefore the obstruction, unchanged.
    halo_row = dp2.nrows() - 1
    halo_column = nmod_mat(dp2.nrows(), 1, 2)
    halo_column[halo_row, 0] = 1
    dp_halo = nmod_mat(
        [[dp2[i, j] for j in range(dp2.ncols())] + [halo_column[i, 0]]
         for i in range(dp2.nrows())],
        2,
    )
    c_halo = nmod_mat(
        [[c2[i, j] for j in range(c2.ncols())] + [0] for i in range(c2.nrows())],
        2,
    )
    halo_nullspace, halo_nullity = dp_halo.nullspace()
    halo_cycles = first_columns(halo_nullspace, halo_nullity)
    assert c_halo * halo_cycles != nmod_mat(c2.nrows(), halo_nullity, 2)
    assert (c_halo * halo_cycles).rank() == q

    # An evaluation-zero contractible direct summand in K contributes no H0.
    # Its Hom contribution is acyclic, so it cannot change the old class.
    dk_stable = direct_sum(dk2, nmod_mat([[1]], 2))
    c_stable = nmod_mat(
        [[c2[i, j] for j in range(c2.ncols())] for i in range(c2.nrows())]
        + [[0 for _ in range(c2.ncols())]],
        2,
    )
    left_nullspace, left_nullity = dk_stable.transpose().nullspace()
    left = first_columns(left_nullspace, left_nullity).transpose()
    stable_obstruction = left * c_stable * cycles
    assert stable_obstruction.rank() == q

    epsilon_k = sp.Matrix(data["epsilon_literal"]) * (
        sp.eye(j0.cols) - s0 * j0
    )[:, extra0]
    assert epsilon_k == sp.zeros(1, len(extra0))

    return {
        "q": q,
        "dK_shape": d_k.shape,
        "dP_shape": d_p.shape,
        "dK_mod2_rank": dk2.rank(),
        "H1P_mod2_dimension": nullity,
        "extension_obstruction_rank": obstruction.rank(),
        "explicit_independent_cycles": q,
        "halo_kill_pair_obstruction_rank": (c_halo * halo_cycles).rank(),
        "evaluation_zero_K_stabilization_obstruction_rank": stable_obstruction.rank(),
    }


def main() -> None:
    # Keep this regression deliberately small.  The displayed z_r formula
    # explains the stable pattern; finite regression is not an all-q proof.
    records = [packet(q) for q in range(1, 5)]
    assert [record["extension_obstruction_rank"] for record in records] == list(
        range(1, 5)
    )
    print("records=", records)
    print("stable_formula=z_r maps to the tail class (r+2,0,2), 0<=r<q")
    print("coupling_naturality_does_not_supply_natural_nullhomotopies=True")
    print("twice_class_integrally_zero_q1=ARCHIVED_EXACT_HNF_RESULT_NOT_RECOMPUTED")
    print("twice_class_integrally_zero_general_q=OPEN")
    print("T4_R_MOD2_EXTENSION_OBSTRUCTION=PASS")


if __name__ == "__main__":
    main()
