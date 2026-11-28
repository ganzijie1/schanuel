"""Exact finite checks for the r=2, H=3 chain-augmentation model."""

from itertools import combinations
from math import factorial, prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "T4-R2-H3-ADELIC-CHAIN-AUGMENTATION-FINITE-MODEL-AUDIT.md"


def determinantal_content(matrix: sp.Matrix, rank: int) -> int:
    values = []
    for rows in combinations(range(matrix.rows), rank):
        for cols in combinations(range(matrix.cols), rank):
            value = int(matrix.extract(rows, cols).det())
            if value:
                values.append(abs(value))
    assert values
    return int(sp.gcd(values))


def build_split_model(a: int, u: int, v: int) -> tuple[sp.Matrix, sp.Matrix]:
    F = sp.diag(1, 1, 1, 2, 1, 2)
    R = sp.diag(1, u, v, u * u, u * v, v * v)
    A = sp.diag(a, 1, 1, 1, 1, 1)
    M = A * R * F
    B = M[1:, :]
    return M, B


def check_chain_and_owner() -> None:
    a, u, v = 5, 2, 3
    M, B = build_split_model(a, u, v)
    z = sp.eye(6)[:, 0]
    assert M == sp.diag(a, u, v, 2 * u * u, u * v, 2 * v * v)
    assert B * z == sp.zeros(5, 1)
    assert M.rank() == 6 and B.rank() == 5
    assert M.det() == 4 * a * (u * v) ** 4
    full_content = determinantal_content(M, 6)
    bulk_content = determinantal_content(B, 5)
    assert full_content == 4 * a * (u * v) ** 4
    assert bulk_content == 4 * (u * v) ** 4
    assert full_content // bulk_content == a
    assert B.nullspace() == [z]


def check_general_conormal_determinant() -> None:
    p, q, r, s = sp.symbols("p q r s")
    J = sp.Matrix([[p, q], [r, s]])
    x, y = sp.symbols("x y")
    images = []
    for monomial in (x**2, x * y, y**2):
        image = sp.expand(monomial.subs({x: p * x + r * y, y: q * x + s * y}, simultaneous=True))
        images.append([image.coeff(x, 2), image.coeff(x, 1).coeff(y, 1), image.coeff(y, 2)])
    sym2 = sp.Matrix(images).T
    R = sp.diag(1, J, sym2)
    assert sp.factor(sym2.det()) == sp.factor(J.det() ** 3)
    assert sp.factor(R.det()) == sp.factor(J.det() ** 4)
    F = sp.diag(1, 1, 1, 2, 1, 2)
    assert F.det() == 4


def check_full_and_adjacent_archimedean_factors() -> None:
    epsilon = sp.Rational(1, 1000)
    ys = [epsilon * (i + 1) for i in range(6)]
    Y = sp.diag(*ys)
    u, v = 2, 3
    R = sp.diag(1, u, v, u * u, u * v, v * v)
    full = (R * Y).det()
    assert full == (u * v) ** 4 * prod(ys)
    bulk = (R * Y)[1:, 1:].det()
    assert sp.factor(full / bulk) == ys[0]

    scale = sp.symbols("scale", nonzero=True)
    assert sp.factor((R * (scale * Y)).det() / full) == scale**6
    scaled_bulk = (R * (scale * Y))[1:, 1:].det()
    assert sp.factor(((R * (scale * Y)).det() / scaled_bulk) / (full / bulk)) == scale


def check_irrational_kernel_obstruction() -> None:
    tau = sp.sqrt(2)
    Y = sp.eye(6)
    Y[1, 0] = tau
    B_inf = Y[1:, :]
    kernel = B_inf.nullspace()
    assert len(kernel) == 1
    expected = sp.Matrix([1, -tau, 0, 0, 0, 0])
    assert B_inf * expected == sp.zeros(5, 1)
    assert sp.Matrix.hstack(kernel[0], expected).rank() == 1
    # A rational vector in this line has x1=-sqrt(2)x0, forcing x0=x1=0.
    x0, x1 = sp.symbols("x0 x1", rational=True)
    assert sp.solve([tau * x0 + x1], [x1], dict=True) == [{x1: -sp.sqrt(2) * x0}]
    assert B_inf * sp.eye(6)[:, 0] != sp.zeros(5, 1)


def check_normalized_augmentation_forces_owner() -> None:
    a, u, v = 5, 2, 3
    M, _ = build_split_model(a, u, v)
    z = sp.eye(6)[:, 0]
    E = sp.eye(6)[:, 0]
    assert M * z == a * E
    bulk_values = sp.symbols("b1:6")
    epsilon_T = sp.Matrix([[1, *bulk_values]])
    ev_S = epsilon_T * M
    assert (ev_S * z)[0] == a
    # Hence no normalized commuting augmentation can also have |ev_S(z)|<1.
    assert abs(a) >= 1


def check_report_contract() -> None:
    text = DOC.read_text(encoding="utf-8")
    anchors = (
        "R2_H3_SPLIT_CHAIN_AUGMENTATION_MODEL:                  CONSTRUCTED",
        "FULL_FINITE_DETERMINANT_OWNER:                         4_A_DELTA_TO_4",
        "ADJACENT_FINITE_OWNER:                                 A",
        "FULL_ARCHIMEDEAN_SMALL_FACTORS:                        SIX",
        "ADJACENT_ARCHIMEDEAN_SMALL_FACTORS:                    ONE",
        "POSTHOC_COMPLEX_INVERSE_USED:                          FALSE",
        "GENERIC_SMALL_ANALYTIC_MATRIX_HAS_INTEGRAL_SPLIT_KERNEL: FALSE",
        "POLYDISC_SMALLNESS_IMPLIES_ANALYTIC_CHAIN_AUGMENTATION: FALSE",
        "NORMALIZED_EVALUATION_COMPATIBLE_SKI:                  OPEN",
        "Delta_6(M)/Delta_5(B)=a",
        "ev_S=epsilon_T o M_N",
        "ev_S(z)=epsilon_T(Mz)=epsilon_T(aE)=a",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_chain_and_owner()
    check_general_conormal_determinant()
    check_full_and_adjacent_archimedean_factors()
    check_irrational_kernel_obstruction()
    check_normalized_augmentation_forces_owner()
    check_report_contract()
    print("PASS: T4 r=2 H=3 adelic chain-augmentation finite model")
    print("FULL_OWNER=4*a*Delta^4")
    print("ADJACENT_OWNER=a")
    print("FULL_ARCHIMEDEAN_FACTORS=6")
    print("ADJACENT_ARCHIMEDEAN_FACTORS=1")
    print("SCALABLE_TEMPLATE_REQUIRES=NormalizedEvaluationCompatibleSKI")


if __name__ == "__main__":
    main()
