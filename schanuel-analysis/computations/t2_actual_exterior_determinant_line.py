"""Exact checker for the actual T2 exterior determinant-line metric pattern."""

from pathlib import Path

import sympy as sp

from t2_bottom_plucker_content import induced_covectors


def compound2(matrix):
    pairs = [(i, j) for i in range(matrix.rows) for j in range(i + 1, matrix.rows)]
    return sp.Matrix([
        [matrix[i, k] * matrix[j, l] - matrix[i, l] * matrix[j, k]
         for k, l in pairs]
        for i, j in pairs
    ])


def wedge2_vector(x, y):
    return sp.Matrix([
        x[i] * y[j] - x[j] * y[i]
        for i in range(x.rows) for j in range(i + 1, x.rows)
    ])


def generic_line_telescope():
    # A small exact analogue of central map, two regular compounds and bottom.
    g0 = sp.diag(2, 3, 5)
    g1 = sp.diag(7, 11, 13)
    g2 = sp.diag(17, 19, 23)
    c0 = compound2(g0)
    c1 = compound2(g1)
    c2 = compound2(g2)
    r0 = sp.Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    r1 = sp.Matrix([[2, 0, 1], [1, 1, 0], [0, 1, 1]])
    t0 = compound2(r0)
    t1 = compound2(r1)

    # The central image v0 is supplied directly; q_top records the metric on
    # its one-dimensional preimage line.
    v0 = wedge2_vector(sp.Matrix([1, 2, 0]), sp.Matrix([0, 1, 3]))
    qtop = sp.Integer(29)
    v1 = t0 * v0
    v2 = t1 * v1
    q0 = (v0.T * c0 * v0)[0]
    q1 = (v1.T * c1 * v1)[0]
    q2 = (v2.T * c2 * v2)[0]
    beta = sp.Matrix([[2, -1, 3]])
    delta = (beta * v2)[0]

    central_norm2 = q0 / qtop
    step_norms2 = (q1 / q0, q2 / q1)
    bottom_norm2 = delta**2 / q2
    assert sp.factor(
        central_norm2 * sp.prod(step_norms2) * bottom_norm2
        - delta**2 / qtop
    ) == 0

    e0 = c0 - t0.T * c1 * t0
    e1 = c1 - t1.T * c2 * t1
    assert q1 == q0 - (v0.T * e0 * v0)[0]
    assert q2 == q1 - (v1.T * e1 * v1)[0]
    return delta, qtop, (q0, q1, q2)


def actual_bottom_norm():
    t = sp.symbols("t", positive=True, integer=True)
    covectors = induced_covectors(t)
    # Cauchy--Binet: the squared Euclidean norm of wedge^2 C is det(CC^T).
    norm2 = sp.factor((covectors * covectors.T).det())
    expected = sp.Rational(4, 59049) * (
        378770 * t**8 + 48897 * t**6 + 50193 * t**4
        + 50193 * t**2 + 36081
    )
    assert sp.factor(norm2 - expected) == 0
    minors_norm2 = sum(
        covectors.extract([0, 1], [i, j]).det() ** 2
        for i in range(10) for j in range(i + 1, 10)
    )
    assert sp.factor(minors_norm2 - norm2) == 0
    assert sp.degree(norm2, t) == 8
    coefficients = sp.Poly(expected, t).all_coeffs()
    assert all(coefficient >= 0 for coefficient in coefficients)
    assert coefficients[0] > 0 and coefficients[-1] > 0
    return norm2


def main():
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "det S_top(B) -> wedge^4 X_pre",
        "D_B does not annihilate",
        "rank D_B=28",
        "q_(k+1)/q_k",
        "|Delta_B|^2/q_top",
        "Rayleigh defect on the actual Pluecker orbit",
        "No full-source determinant",
    ):
        assert anchor in report

    delta, qtop, orbit_norms = generic_line_telescope()
    bottom_norm2 = actual_bottom_norm()
    print({
        "typed_source": "det S_top(B)",
        "central_map": "wedge^4 -> wedge^2",
        "bulk_maps": "true changing-mode second compounds",
        "bottom_map": "wedge^2 of the two actual bottom covectors",
        "exact_test_closure_scalar": delta,
        "exact_test_top_gram": qtop,
        "exact_test_orbit_grams": orbit_norms,
        "line_metric_potential_telescopes": True,
        "actual_bottom_dual_norm_squared": bottom_norm2,
        "actual_bottom_dual_norm_degree": 8,
        "central_actual_line_nonvanishing_proved_all_B": False,
        "bottom_closure_nonvanishing_proved_all_B": False,
        "full_raw_source_transverse_complement_attached": False,
        "finite_sample_used_as_global_theorem": False,
        "T2_ACTUAL_EXTERIOR_DETERMINANT_LINE": "PASS",
    })


if __name__ == "__main__":
    main()
