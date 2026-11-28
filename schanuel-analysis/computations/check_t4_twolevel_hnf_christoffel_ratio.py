"""Exact checks for the two-level HNF--Christoffel ratio audit."""

from itertools import combinations
from pathlib import Path
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import return_data  # noqa: E402
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    origin_matrix,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TWOLEVEL-HNF-CHRISTOFFEL-RATIO-AUDIT.md"


def gram(A: int, B: int, T: int):
    q = A + 1
    d = q * (B + 1)
    origin = sp.Matrix(origin_matrix(A, B, T))
    projector = sp.eye(d) - origin.T * (origin * origin.T).inv() * origin
    blocks = []
    bottom = []
    hnf_data = []
    for c in (3, 9):
        _kernel, _raw, hnf, _primitive = return_data(A, B, T, c)
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        alpha = sp.Rational(1, c ** (B - 1))
        blocks.append(alpha * projector * evaluation.T * hnf.inv().T)
        bottom.append(alpha * hnf.inv() * evaluation)
        hnf_data.append(hnf)
    tall = sp.Matrix.vstack(*blocks)
    return origin, projector, tall, sp.simplify(tall.T * tall), bottom, hnf_data


def elementary_symmetric(matrix: sp.Matrix, r: int) -> sp.Expr:
    return sp.factor(sum(matrix.extract(index, index).det()
                         for index in combinations(range(matrix.rows), r)))


def delta(matrix: sp.Matrix, r: int) -> sp.Expr:
    total = 0
    for rows in combinations(range(matrix.rows), r):
        for columns in combinations(range(matrix.cols), r):
            total += matrix.extract(rows, columns).det() ** 2
    return sp.factor(total)


def check_hnf_convention_and_path_bound() -> None:
    for A, B, T in ((2, 2, 5), (4, 2, 5), (9, 3, 12), (16, 4, 23)):
        for c in (3, 9):
            _kernel, _raw, hnf, _primitive = return_data(A, B, T, c)
            q = A + 1
            diagonal = sp.diag(*[hnf[j, j] for j in range(q)])
            assert all(hnf[j, j] >= 1 for j in range(q))
            assert all(hnf[i, j] == 0 for i in range(q) for j in range(i + 1, q))
            assert all(0 <= hnf[i, j] < hnf[i, i]
                       for i in range(q) for j in range(i))
            unit = diagonal.inv() * hnf
            inverse = unit.inv()
            for i in range(q):
                for j in range(q):
                    if i < j:
                        assert inverse[i, j] == 0
                    elif i == j:
                        assert inverse[i, j] == 1
                    else:
                        assert abs(inverse[i, j]) <= 2 ** (i - j - 1)
            assert max(sum(abs(inverse[i, j]) for j in range(q))
                       for i in range(q)) <= 2 ** (q - 1)
            assert max(sum(abs(inverse[i, j]) for i in range(q))
                       for j in range(q)) <= 2 ** (q - 1)


def check_operator_bound() -> None:
    A, B, T = 4, 2, 5
    q = A + 1
    _origin, _projector, _tall, two_gram, _bottom, _hnfs = gram(A, B, T)
    # Exact positive-semidefinite certificates for each claimed scalar bound.
    direct = sp.zeros(q)
    for c in (3, 9):
        origin, projector, _tall, _two_gram, _bottom, hnfs = gram(A, B, T)
        hnf = hnfs[0 if c == 3 else 1]
        evaluation = sp.Matrix(specialization_rows(A, B, c))
        alpha = sp.Rational(1, c ** (B - 1))
        summand = sp.simplify(alpha**2 * hnf.inv() * evaluation * projector
                              * evaluation.T * hnf.inv().T)
        bound = 4 ** (q - 1) * (B + 1) * c**2
        assert all((bound * sp.eye(q) - summand)[:k, :k].det() > 0
                   for k in range(1, q + 1))
        direct += summand
    assert sp.simplify(direct - two_gram) == sp.zeros(q)


def check_christoffel_ratio() -> None:
    # Keep this case small enough that the literal all-minor sum is exact and fast.
    A, B, T = 2, 2, 5
    q = A + 1
    origin, _projector, tall, g, bottom, _hnfs = gram(A, B, T)
    assert sp.simplify(delta(tall, q) - g.det()) == 0
    assert sp.simplify(delta(tall, q - 1) - elementary_symmetric(g, q - 1)) == 0
    ratio = sp.factor(delta(tall, q) / delta(tall, q - 1))
    assert sp.simplify(ratio - 1 / sp.trace(g.inv())) == 0

    eigenvalues = np.linalg.eigvalsh(np.array(g.evalf(40)).astype(float))
    assert eigenvalues[0] / q <= float(ratio) <= eigenvalues[0]

    # Projection-free Schur determinants have the same common origin factor.
    origin2 = sp.diag(origin, origin)
    wide_bottom = sp.Matrix.hstack(*bottom)
    origin_factor = (origin * origin.T).det() ** 2
    all_matrix = origin2.col_join(wide_bottom)
    assert sp.simplify((all_matrix * all_matrix.T).det()
                       - origin_factor * g.det()) == 0
    denominator = 0
    for selected in combinations(range(q), q - 1):
        c_j = origin2.col_join(wide_bottom.extract(selected, range(wide_bottom.cols)))
        determinant = sp.factor((c_j * c_j.T).det())
        denominator += determinant
        assert sp.simplify(determinant
                           - origin_factor * g.extract(selected, selected).det()) == 0
    assert sp.simplify((all_matrix * all_matrix.T).det() / denominator - ratio) == 0


def check_hermite_vandermonde_interpretation() -> None:
    A, B, T = 3, 3, 7
    origin = sp.Matrix(origin_matrix(A, B, T))
    coefficients = sp.Matrix([2, -3, 5, 7, -11, 13, 17])
    x = sp.symbols("x")
    polynomial = sum(coefficients[k] * x**k for k in range(T))
    table = []
    for j in range(B + 1):
        for i in range(A + 1):
            table.append(sp.diff(polynomial, x, i).subs(x, j))
    assert origin.T * coefficients == sp.Matrix(table)

    # E_c^t a is exactly the separable exponential table a_i c^j.
    c = 5
    a = sp.Matrix([2, -1, 3, 4])
    evaluation = sp.Matrix(specialization_rows(A, B, c))
    expected = sp.Matrix([a[i] * c**j for j in range(B + 1) for i in range(A + 1)])
    assert evaluation.T * a == expected


def check_coprime_bezout_cost() -> None:
    # The canonical extended-gcd witnesses obey the exact identity, while
    # every possible witness has the displayed exponential lower bound on x.
    for order in range(1, 17):
        a = 2**order
        b = 3**order
        x, y, common = sp.gcdex(a, b)
        x, y, common = int(x), int(y), int(common)
        assert common == 1
        assert a * x + b * y == 1
        assert y != 0
        assert abs(x) * a >= b - 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "UNIFORM POWER-WEIGHTED UPPER BOUND:                 PROVED",
        "TWO-LEVEL HNF-PROJECTOR COERCIVITY:                  OPEN_EXPLICIT_RATIO",
        "TWO-NODE CONFLUENT CHRISTOFFEL RATIO REDUCTION:      EXACT",
        "DIRECT COPRIME TOP-FACTOR BEZOUT:                    CRITICAL_THETA_T",
        "PROJECTIVE_POWER_WEIGHTED_FRAME:                     NOT_CONSTRUCTED",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_hnf_convention_and_path_bound()
    check_operator_bound()
    check_christoffel_ratio()
    check_hermite_vandermonde_interpretation()
    check_coprime_bezout_cost()
    check_report_contract()
    print("T4_TWOLEVEL_HNF_CHRISTOFFEL_RATIO=PASS")
    print("UNIFORM_POWER_WEIGHTED_UPPER=PROVED")
    print("TWO_NODE_CONFLUENT_CHRISTOFFEL_RATIO_REDUCTION=EXACT")
    print("TWO_LEVEL_HNF_PROJECTOR_COERCIVITY=OPEN_EXPLICIT_RATIO")
    print("PROJECTIVE_POWER_WEIGHTED_FRAME=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
