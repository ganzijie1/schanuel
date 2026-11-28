"""Low-memory checker for the adjacent-window weighted T2 assembly.

The generic assembly identities are checked exactly in dimension three.
The actual changing-mode attachment is checked separately on the calibrated
10-dimensional transfer and its 45-dimensional second compound.
"""

from pathlib import Path

import sympy as sp

from t2_corrected_mode_spectral import calibrated_data, corrected_step
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


def compound2(matrix):
    pairs = [(i, j) for i in range(matrix.rows) for j in range(i + 1, matrix.rows)]
    return sp.Matrix([
        [matrix[i, k] * matrix[j, l] - matrix[i, l] * matrix[j, k]
         for k, l in pairs]
        for i, j in pairs
    ])


def exact_prototype():
    # Independent rational transfers and positive local Grams.
    t0 = sp.Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    t1 = sp.Matrix([[2, 0, 1], [1, 1, 0], [0, 1, 1]])
    g0 = sp.diag(2, 3, 5)
    g1 = sp.diag(7, 11, 13)
    g2 = sp.diag(17, 19, 23)
    hp = sp.Matrix([[3, 1], [1, 2]])
    zero32 = sp.zeros(3, 2)

    # x=(c,r1,h), A1 x=(c,T0*c+r1).
    a1 = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.eye(3), sp.zeros(3), zero32),
        sp.Matrix.hstack(t0, sp.eye(3), zero32),
    )
    gw1 = sp.diag(g0, g1)
    k1 = sp.diag(sp.zeros(6), hp)
    gf1 = a1.T * gw1 * a1 + k1
    expected1 = sp.Matrix.vstack(
        sp.Matrix.hstack(g0 + t0.T * g1 * t0, t0.T * g1, sp.zeros(3, 2)),
        sp.Matrix.hstack(g1 * t0, g1, sp.zeros(3, 2)),
        sp.Matrix.hstack(sp.zeros(2, 3), sp.zeros(2, 3), hp),
    )
    assert gf1 == expected1
    assert a1.rank() == 6 and len(a1.nullspace()) == 2
    assert all(vector[:6, :] == sp.zeros(6, 1) for vector in a1.nullspace())
    assert gf1.is_positive_definite

    # Three windows: rows are c, T0*c+r1, T1*T0*c+T1*r1+r2.
    z32 = sp.zeros(3, 2)
    a2 = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.eye(3), sp.zeros(3), sp.zeros(3), z32),
        sp.Matrix.hstack(t0, sp.eye(3), sp.zeros(3), z32),
        sp.Matrix.hstack(t1 * t0, t1, sp.eye(3), z32),
    )
    gw2 = sp.diag(g0, g1, g2)
    k2 = sp.diag(sp.zeros(9), hp)
    gf2 = a2.T * gw2 * a2 + k2
    assert a2.rank() == 9 and len(a2.nullspace()) == 2
    assert gf2.is_positive_definite

    # Exact endpoint and summed-energy telescopes.
    p = [sp.eye(3), t0, t1 * t0]
    e0 = g0 - t0.T * g1 * t0
    e1 = g1 - t1.T * g2 * t1
    assert p[2].T * g2 * p[2] == g0 - e0 - p[1].T * e1 * p[1]
    cap_assembly = sum((q.T * g * q for q, g in zip(p, (g0, g1, g2))), sp.zeros(3))
    weighted_defects = 2 * e0 + p[1].T * e1 * p[1]
    assert cap_assembly == 3 * g0 - weighted_defects
    return a1.shape, a2.shape


def actual_changing_mode():
    # calibrated_data first verifies three exact raw 20x20 solves.
    upper, graph = calibrated_data()
    j = sp.Integer(3)
    e = sp.Integer(8)
    mode = corrected_step(upper, graph, e)
    color = diagonal_powers((j + 1) / j, UPPER_COL_J)
    vector_step = color * mode
    layer_step = compound2(vector_step)
    assert layer_step.shape == (45, 45)

    # Exterior determinant formula det(wedge^2 R)=det(R)^9.
    assert sp.factor(layer_step.det(method="domain-ge") - vector_step.det() ** 9) == 0

    # The changing-mode step is not an isometry of the two local identity
    # Grams.  One exact diagonal witness avoids a floating-point inference.
    defect_diagonal = [sp.factor(1 - layer_step[:, q].dot(layer_step[:, q]))
                       for q in range(45)]
    assert any(value != 0 for value in defect_diagonal)
    return sum(value != 0 for value in layer_step), next(
        (index, value) for index, value in enumerate(defect_diagonal) if value != 0
    )


def main():
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "A_n^T G_W A_n+K",
        "ker A_n=H",
        "P_n^T G_n P_n",
        "sum P_k^T E_k P_k",
        "not another local condition",
    ):
        assert anchor in report

    adjacent_shape, three_window_shape = exact_prototype()
    nonzeros, defect_witness = actual_changing_mode()
    print({
        "adjacent_assembly_shape": adjacent_shape,
        "three_window_assembly_shape": three_window_shape,
        "kernel_is_exactly_invisible_stabilization": True,
        "positive_kernel_complement": True,
        "same_object_gram_identity": True,
        "cap_to_bottom_defect_telescope": True,
        "actual_changing_mode_instance": {"j": 3, "e": 8},
        "actual_layer_step_nonzeros": nonzeros,
        "local_identity_metric_defect_witness": defect_witness,
        "finite_sample_used_as_global_theorem": False,
        "actual_stabilized_source_identified": False,
        "T2_WEIGHTED_ASSEMBLY_ADJACENT_WINDOW": "PASS",
    })


if __name__ == "__main__":
    main()
