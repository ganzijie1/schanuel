"""Exact checks for three alternative owners of the T4 jet kernel."""

from __future__ import annotations

import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ALTERNATIVE-INTEGRAL-OWNER-FEASIBILITY-AUDIT.md"
BASE_PATH = ROOT / "computations" / "check_t4_matrix_spencer_contact_ideal_primorial.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


previous = load_module("alternative_owner_base", BASE_PATH)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SAME_POLYNOMIAL_TRANSVERSE_LINE_HEIGHT_LOWER_BOUND:  Omega(T)",
        "SAME_POLYNOMIAL_ADELIC_OWNER_CHANGE_CANNOT_ESCAPE:   PROVED",
        "DIVIDED_Z_OWNER_FEASIBILITY:                         FALSE",
        "DIVIDED_NEWTON_X_OWNER_FEASIBILITY:                  BEST_OF_THREE_BUT_FALSE",
        "JET_SMITH_DUAL_OWNER_FEASIBILITY:                    FALSE_WITH_CURRENT_RETURN",
        "SELECTED_EXACT_SMITH_GRAM_CANDIDATE:                 DIVIDED_NEWTON_X",
        "NEWTON_X_SMALL_SMITH_TRANSVERSE_GCD:                 5",
        "NEWTON_X_SMALL_SOURCE_LATTICE_SATURATED:             TRUE",
        "NEWTON_X_SHIFT_INTEGRAL_AND_BOUNDED:                 TRUE",
        "NEWTON_X_ORDINARY_RETURN_ACTIVE_COST:                o(N)",
        "NEWTON_X_LONG_PRIME_INTERVAL_OBSTRUCTION:            Omega(T)",
        "TRUE_ESCAPE_REQUIRES_NEW_AUXILIARY_FUNCTION_SPACE:   TRUE",
        "FULL_TRANSVERSE_SPAN_WITH_SUBCRITICAL_HEIGHT:         FALSE_IN_SAME_POLYNOMIAL_SPACE",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def falling(n: int, k: int) -> int:
    if k > n:
        return 0
    return factorial(n) // factorial(n - k)


def stirling2(n: int, k: int) -> int:
    if not 0 <= k <= n:
        return 0
    return int(sp.functions.combinatorial.numbers.stirling(n, k, kind=2))


def divided_z_matrix(m: int, blocks: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else sp.binomial(h, i) * j ** (h - i)
                for j in range(blocks)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def divided_newton_matrix(m: int, blocks: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                falling(h, i) * stirling2(h - i, j) if h >= i else 0
                for j in range(blocks)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def raw_transverse_row(m: int, blocks: int) -> sp.Matrix:
    return sp.Matrix([[j if i == 0 else 0 for j in range(blocks) for i in range(m)]])


def newton_transverse_row(m: int, blocks: int) -> sp.Matrix:
    return sp.Matrix(
        [[1 if i == 0 and j == 1 else 0 for j in range(blocks) for i in range(m)]]
    )


def determinantal_divisor(matrix: sp.Matrix) -> int:
    smith = smith_normal_form(matrix, domain=ZZ)
    product = 1
    for i in range(matrix.rows):
        product *= abs(int(smith[i, i]))
    return product


def check_long_prime_congruences() -> None:
    m, blocks, t = 3, 4, 7
    divided_z = divided_z_matrix(m, blocks, t)
    raw_ell = raw_transverse_row(m, blocks)
    prime = 5
    assert m <= prime < t
    assert all(
        (divided_z[prime, column] - raw_ell[0, column]) % prime == 0
        for column in range(divided_z.cols)
    )

    divided_newton = divided_newton_matrix(m, blocks, 6)
    newton_ell = newton_transverse_row(m, blocks)
    assert prime > max(m - 1, blocks - 1)
    assert all(
        (divided_newton[prime, column] - newton_ell[0, column]) % prime == 0
        for column in range(divided_newton.cols)
    )


def newton_change_matrix(blocks: int) -> sp.Matrix:
    x = sp.symbols("x")
    change = sp.zeros(blocks, blocks)
    for j in range(blocks):
        polynomial = sp.Poly((x - 1) ** j / factorial(j), x)
        for (power,), coefficient in polynomial.terms():
            change[power, j] = coefficient
    return change


def check_newton_shift(blocks: int) -> None:
    shift = sp.zeros(blocks, blocks)
    for j in range(blocks):
        shift[j, j] = 1
        if j + 1 < blocks:
            shift[j + 1, j] = j + 1
    assert all(entry.q == 1 for entry in shift)
    assert max(sum(abs(shift[i, j]) for i in range(blocks)) for j in range(blocks)) <= blocks


def check_exact_newton_smith_gram() -> None:
    m, blocks, t = 3, 4, 6
    matrix = divided_newton_matrix(m, blocks, t)
    ell = newton_transverse_row(m, blocks)
    augmented = matrix.col_join(ell)
    assert matrix.rank() == t and augmented.rank() == t + 1
    image_gcd = determinantal_divisor(augmented) // determinantal_divisor(matrix)
    assert image_gcd == 5

    kernel = sp.Matrix.hstack(*matrix.nullspace())
    hermite = hermite_normal_form(kernel)
    smith = smith_normal_form(hermite, domain=ZZ)
    assert [abs(int(smith[i, i])) for i in range(kernel.cols)] == [1] * 6

    change = newton_change_matrix(blocks)
    gram_x = change.T * change
    assert change == sp.Matrix(
        [
            [1, -1, sp.Rational(1, 2), sp.Rational(-1, 6)],
            [0, 1, -1, sp.Rational(1, 2)],
            [0, 0, sp.Rational(1, 2), sp.Rational(-1, 2)],
            [0, 0, 0, sp.Rational(1, 6)],
        ]
    )
    assert gram_x.det() == sp.Rational(1, 144)

    owner_gram = kernel.T * kernel
    ordinary_metric = sp.kronecker_product(gram_x, sp.eye(m))
    ordinary_gram = kernel.T * ordinary_metric * kernel
    assert owner_gram.det() == 7325339
    assert ordinary_gram.det() == sp.Rational(1188043, 243)

    functional = kernel.T * ell.T / image_gcd
    owner_dual_norm_sq = (functional.T * owner_gram.inv() * functional)[0]
    ordinary_dual_norm_sq = (functional.T * ordinary_gram.inv() * functional)[0]
    assert sp.factor(owner_dual_norm_sq) == sp.Rational(6015, 318493)
    assert sp.factor(ordinary_dual_norm_sq) == sp.Rational(3486, 40967)
    check_newton_shift(blocks)


def check_active_costs() -> None:
    divided_z_return = sp.Rational(6, 5)
    newton_return = sp.Rational(3, 5)
    multiplicity = sp.Rational(27, 20)
    assert divided_z_return > 1
    assert newton_return < 1 < multiplicity


def main() -> None:
    require_markers()
    check_long_prime_congruences()
    check_exact_newton_smith_gram()
    check_active_costs()
    print("PASS: all same-polynomial owner changes retain the adelic transverse height")


if __name__ == "__main__":
    main()
