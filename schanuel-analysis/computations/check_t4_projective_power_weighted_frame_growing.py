"""Exact checks for the projective power-weighted growing-frame audit."""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import (  # noqa: E402
    return_data,
)
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    origin_matrix,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PROJECTIVE-POWER-WEIGHTED-FRAME-GROWING-AUDIT.md"


def positive_definite_by_sylvester(matrix: sp.Matrix) -> bool:
    return all(matrix[:k, :k].det() > 0 for k in range(1, matrix.rows + 1))


def frame(A: int, B: int, T: int, c: int):
    kernel, _raw, hnf, primitive = return_data(A, B, T, c)
    f = sp.simplify(primitive * (kernel * kernel.T).inv() * primitive.T)
    return kernel, hnf, f


def two_level_gram(A: int, B: int, T: int) -> sp.Matrix:
    gram = sp.zeros(A + 1)
    for c in (3, 9):
        _kernel, _hnf, f = frame(A, B, T, c)
        gram += sp.Rational(1, c ** (2 * (B - 1))) * f
    return sp.simplify(gram)


def check_growing_shape_certificates() -> None:
    cases = (
        (4, 2, 5, sp.Rational(1, 100), sp.Integer(25)),
        (9, 3, 12, sp.Rational(1, 100), sp.Integer(13)),
        (16, 4, 23, sp.Rational(1, 10000), sp.Integer(15)),
    )
    for A, B, T, lower, upper in cases:
        gram = two_level_gram(A, B, T)
        identity = sp.eye(A + 1)
        assert positive_definite_by_sylvester(gram - lower * identity)
        assert positive_definite_by_sylvester(upper * identity - gram)


def check_two_level_projector_and_schur_forms() -> None:
    A, B, T = 3, 3, 7
    origin = sp.Matrix(origin_matrix(A, B, T))
    dimension = (A + 1) * (B + 1)
    projector = sp.simplify(
        sp.eye(dimension) - origin.T * (origin * origin.T).inv() * origin
    )

    weighted_rows = []
    direct_sum_origin = sp.diag(origin, origin)
    direct_sum_projector = sp.diag(projector, projector)
    gram = sp.zeros(A + 1)
    for c in (3, 9):
        _kernel, hnf, f = frame(A, B, T, c)
        alpha = sp.Rational(1, c ** (B - 1))
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        v = sp.simplify(alpha * hnf.inv() * evaluation)
        weighted_rows.append(v)
        gram += alpha**2 * f

    wide = sp.Matrix.hstack(*weighted_rows)
    assert sp.simplify(gram - wide * direct_sum_projector * wide.T) == sp.zeros(A + 1)

    schur = sp.simplify(
        wide * wide.T
        - wide
        * direct_sum_origin.T
        * (direct_sum_origin * direct_sum_origin.T).inv()
        * direct_sum_origin
        * wide.T
    )
    assert schur == gram


def check_b1_symbolic_counterexample() -> None:
    c = sp.symbols("c", integer=True, positive=True)
    kernel = sp.Matrix(
        [
            [0, 0, 1, 0, 0, 0],
            [-1, -1, 0, 1, 0, 0],
            [0, -1, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1],
        ]
    )
    evaluation = sp.Matrix(
        [
            [1, 0, 0, c, 0, 0],
            [0, 1, 0, 0, c, 0],
            [0, 0, 1, 0, 0, c],
        ]
    )
    hnf = sp.Matrix([[c - 1, 0, 0], [c - 2, c - 1, 0], [0, 0, 1]])
    primitive = sp.simplify(hnf.inv() * evaluation * kernel.T)
    assert primitive == sp.Matrix(
        [[0, 1, 0, 0], [0, -1, 1, 0], [1, 0, 0, c]]
    )
    f = sp.simplify(primitive * (kernel * kernel.T).inv() * primitive.T)
    expected = sp.Matrix(
        [
            [sp.Rational(2, 5), sp.Rational(-3, 5), 0],
            [sp.Rational(-3, 5), sp.Rational(7, 5), 0],
            [0, 0, 1 + c**2],
        ]
    )
    assert f == expected

    # Check the exact geometric sum and the two upper-block eigenvalues.
    L = sp.symbols("L", integer=True, positive=True)
    last_entry = L + sp.Rational(9, 8) * (9**L - 1)
    assert sp.simplify(
        last_entry.subs(L, 5) - (5 + sum(9**n for n in range(1, 6)))
    ) == 0
    top = sp.Matrix([[sp.Rational(2, 5), sp.Rational(-3, 5)],
                     [sp.Rational(-3, 5), sp.Rational(7, 5)]])
    eigenvalues = set(top.eigenvals())
    assert eigenvalues == {
        sp.Rational(9, 10) - sp.sqrt(61) / 10,
        sp.Rational(9, 10) + sp.sqrt(61) / 10,
    }

    # Concrete return_data agrees with the symbolic HNF family for odd c.
    for value in (3, 5, 9, 27, 81):
        actual_kernel, _raw, actual_hnf, actual_primitive = return_data(2, 1, 2, value)
        assert actual_kernel == kernel
        assert actual_hnf == hnf.subs(c, value)
        assert actual_primitive == primitive.subs(c, value)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "PROJECTIVE ANALYTIC TWO-PART REDUCTION:              EXACT",
        "THREE GROWING-SHAPE TWO-LEVEL CERTIFICATES:          PASS",
        "ORIGINAL B=1 POWER EXPONENT:                         FALSE",
        "ALL-B EXPONENT CORRECTION:                           beta=max(1,B-1)",
        "TWO-LEVEL HNF-PROJECTOR COERCIVITY:                  OPEN_EXPLICIT_RATIO",
        "UNIFORM POWER-WEIGHTED UPPER BOUND:                  PROVED_HNF_PATH_BOUND",
        "PROJECTIVE_POWER_WEIGHTED_FRAME:                     NOT_CONSTRUCTED",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_growing_shape_certificates()
    check_two_level_projector_and_schur_forms()
    check_b1_symbolic_counterexample()
    check_report_contract()
    print("T4_PROJECTIVE_POWER_WEIGHTED_FRAME_GROWING=PASS")
    print("THREE_GROWING_SHAPE_TWO_LEVEL_CERTIFICATES=PASS")
    print("B1_ORIGINAL_POWER_EXPONENT=FALSE")
    print("ALL_B_EXPONENT_CORRECTION=MAX_1_B_MINUS_1")
    print("TWO_LEVEL_HNF_PROJECTOR_COERCIVITY=OPEN_EXPLICIT_RATIO")
    print("UNIFORM_POWER_WEIGHTED_UPPER=PROVED_HNF_PATH_BOUND")
    print("PROJECTIVE_POWER_WEIGHTED_FRAME=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
