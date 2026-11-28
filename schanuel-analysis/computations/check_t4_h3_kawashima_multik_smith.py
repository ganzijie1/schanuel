"""Low-memory exact multi-k / adjacent-n Kawashima endpoint experiment."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_t4_h3_kawashima_2025_newton_log import (
    local_partial_fraction_coefficients,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-MULTIK-ADJACENT-SMITH-EXPERIMENT.md"

EXPECTED = {
    3: (6, 3, 1, 1, 1),
    4: (11, 6, 1, 1, 12),
    5: (12, 6, 1, 1, 210),
    6: (16, 9, 1, 5, 1_680),
    7: (16, 8, 5, 5, 244_625),
    8: (21, 12, 1, 5_103, 223_092_870),
    9: (20, 10, 21, 5_103, None),
    10: (26, 15, 7, 448, None),
}

FIXED_GRADE = {
    3: 2,
    4: 3,
    5: 3,
    6: 40,
    7: 80,
    8: 25_515,
    9: 25_515,
    10: 9_029_615_616,
}


def primitive_integer_row(values: list[Fraction]) -> list[int]:
    denominator = reduce(lcm, (value.denominator for value in values), 1)
    integers = [int(value * denominator) for value in values]
    content = reduce(gcd, (abs(value) for value in integers), 0)
    return [value // content for value in integers]


def pade_row(s: int, q: int, k: int) -> tuple[list[Fraction], list[Fraction], int]:
    """Low-degree coordinates, all degree-s boundary channels, and order."""
    roots = {h: s for h in range(q)} | {q: k}
    partial = {
        root: local_partial_fraction_coefficients(root, multiplicity, roots)
        for root, multiplicity in roots.items()
    }
    polynomials: list[list[Fraction]] = []
    for j in range(s):
        polynomial = [Fraction(0)] * (q + 1)
        for h in range(q + 1):
            coefficient = partial[h].get(j + 1, Fraction(0)) / factorial(j)
            for degree in range(h + 1):
                polynomial[degree] += coefficient * comb(h, degree)
        polynomials.append(polynomial)

    shift = s - q
    low = [Fraction(0)] * (s * s)
    boundary = [Fraction(0)] * s
    for j, polynomial in enumerate(polynomials):
        for degree, coefficient in enumerate(polynomial):
            shifted_degree = degree + shift
            if shifted_degree < s:
                low[j * s + shifted_degree] = coefficient
            elif shifted_degree == s:
                boundary[j] = coefficient
            else:
                raise AssertionError("degree exceeded the single boundary layer")
    assert boundary[k - 1] != 0
    assert all(boundary[j] == 0 for j in range(k, s))
    order = s * q + k - 1 + shift
    return low, boundary, order


def rational_certificate_space(
    s: int, q_values: list[int]
) -> tuple[sp.Matrix, list[tuple[int, int, int]]]:
    target = s * s // 2
    rows: list[tuple[list[Fraction], list[Fraction], int]] = []
    labels: list[tuple[int, int, int]] = []
    for q in q_values:
        if not 1 <= q <= s:
            continue
        for k in range(1, s + 1):
            low, boundary, order = pade_row(s, q, k)
            if order >= target:
                rows.append((low, boundary, order))
                labels.append((q, k, order))
    boundary_matrix = sp.Matrix(
        [[sp.Rational(row[1][j].numerator, row[1][j].denominator)
          for row in rows] for j in range(1, s)]
    )
    coefficient_kernel = boundary_matrix.nullspace()
    assert coefficient_kernel
    kernel = sp.Matrix.hstack(*coefficient_kernel)
    ambient = sp.Matrix(
        [[sp.Rational(value.numerator, value.denominator)
          for value in row[0] + [row[1][0]]] for row in rows]
    ).T
    certificates = ambient * kernel
    certificates = sp.Matrix.hstack(*certificates.columnspace())
    return certificates, labels


def integer_constraint_matrix(space: sp.Matrix) -> list[list[int]]:
    constraints = space.T.nullspace()
    return [
        primitive_integer_row([Fraction(value) for value in constraint])
        for constraint in constraints
    ]


def lattice_index_from_columns(columns: list[list[int]]) -> int:
    # columns is an m x n full-row-rank matrix.  The row HNF of its transpose
    # gives a basis of the generated column lattice in Z^m.
    row_count = len(columns)
    column_count = len(columns[0])
    transpose = fmpz_mat(column_count, row_count,
                         [columns[i][j] for j in range(column_count)
                          for i in range(row_count)])
    hnf = transpose.hnf()
    basis = [[int(hnf[i, j]) for j in range(row_count)]
             for i in range(row_count)]
    determinant = abs(int(sp.Matrix(basis).det()))
    assert determinant
    return determinant


def endpoint_grade(space: sp.Matrix) -> tuple[int, list[list[int]]]:
    constraints = integer_constraint_matrix(space)
    if not constraints:
        return 1, constraints
    hy = [row[:-1] for row in constraints]
    augmented = [row[:] for row in constraints]
    index = lattice_index_from_columns(hy)
    augmented_index = lattice_index_from_columns(augmented)
    assert index % augmented_index == 0
    return index // augmented_index, constraints


def dot(left: list[Fraction], right: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(left, right)), Fraction(0))


def nearest_integer(value: Fraction) -> int:
    quotient, remainder = divmod(value.numerator, value.denominator)
    return quotient + (2 * remainder >= value.denominator)


def babai_reduce(target: list[int], basis: list[list[int]]) -> list[int]:
    """Return a lattice vector close to target using exact Gram--Schmidt."""
    if not basis:
        return [0] * len(target)
    orthogonal: list[list[Fraction]] = []
    for row in basis:
        star = [Fraction(value) for value in row]
        for previous in orthogonal:
            coefficient = dot([Fraction(value) for value in row], previous) / dot(previous, previous)
            star = [value - coefficient * old for value, old in zip(star, previous)]
        orthogonal.append(star)
    residual = [Fraction(value) for value in target]
    lattice = [0] * len(target)
    for row, star in reversed(list(zip(basis, orthogonal))):
        coefficient = nearest_integer(dot(residual, star) / dot(star, star))
        lattice = [value + coefficient * old for value, old in zip(lattice, row)]
        residual = [value - coefficient * old for value, old in zip(residual, row)]
    return lattice


def linf_value(vector: list[int], basis_row: list[int], coefficient: int) -> int:
    return max(abs(value + coefficient * step)
               for value, step in zip(vector, basis_row))


def best_line_step(vector: list[int], basis_row: list[int]) -> int:
    ratios = [Fraction(-value, step) for value, step in zip(vector, basis_row) if step]
    if not ratios:
        return 0
    low = min(value.numerator // value.denominator for value in ratios) - 2
    high = max(-((-value.numerator) // value.denominator) for value in ratios) + 2
    while high - low > 12:
        third = (high - low) // 3
        left = low + third
        right = high - third
        if linf_value(vector, basis_row, left) <= linf_value(vector, basis_row, right):
            high = right - 1
        else:
            low = left + 1
    return min(range(low, high + 1), key=lambda value: linf_value(vector, basis_row, value))


def short_grade_certificate(
    constraints: list[list[int]], grade: int
) -> tuple[int, list[int]]:
    """Find a short visible point at the exact endpoint grade."""
    if not constraints:
        return grade, [grade]
    equation_count = len(constraints)
    variable_count = len(constraints[0]) - 1
    hy = [row[:-1] for row in constraints]
    endpoint_column = [row[-1] for row in constraints]
    transpose = fmpz_mat(
        variable_count,
        equation_count,
        [hy[i][j] for j in range(variable_count) for i in range(equation_count)],
    )
    hnf, transform = transpose.hnf(transform=True)
    square = fmpz_mat(
        equation_count,
        equation_count,
        [int(hnf[i, j]) for i in range(equation_count)
         for j in range(equation_count)],
    )
    rhs = fmpz_mat(equation_count, 1, [-grade * value for value in endpoint_column])
    rational_solution = square.transpose().solve(rhs)
    z0 = [int(rational_solution[i, 0]) for i in range(equation_count)]
    assert all(rational_solution[i, 0].denominator == 1 for i in range(equation_count))
    z = fmpz_mat(variable_count, 1, z0 + [0] * (variable_count - equation_count))
    particular_matrix = transform.transpose() * z
    particular = [int(particular_matrix[i, 0]) for i in range(variable_count)]

    kernel = [
        [int(transform[row, column]) for column in range(variable_count)]
        for row in range(equation_count, variable_count)
    ]
    if kernel:
        reduced_matrix = fmpz_mat(len(kernel), variable_count,
                                  [value for row in kernel for value in row]).lll()
        reduced = [[int(reduced_matrix[i, j]) for j in range(variable_count)]
                   for i in range(len(kernel))]
        close = babai_reduce([-value for value in particular], reduced)
        candidate = [value + step for value, step in zip(particular, close)]
        for _ in range(8):
            changed = False
            for row in reduced:
                coefficient = best_line_step(candidate, row)
                if coefficient:
                    improved = [value + coefficient * step
                                for value, step in zip(candidate, row)]
                    if max(map(abs, improved)) < max(map(abs, candidate)):
                        candidate = improved
                        changed = True
            if not changed:
                break
    else:
        candidate = particular
    full = candidate + [grade]
    assert all(sum(a * b for a, b in zip(row, full)) == 0 for row in constraints)
    return max(abs(value) for value in full), full


def single_k1_height(s: int, q: int) -> tuple[int, int]:
    low, boundary, _ = pade_row(s, q, 1)
    vector = primitive_integer_row(low + [boundary[0]])
    return abs(vector[-1]), max(abs(value) for value in vector)


def verify_case(s: int, radius: int, find_short: bool = False) -> tuple[int, int, int, int, int]:
    q0 = s // 2
    q_values = list(range(max(1, q0 - radius), min(s, q0 + radius) + 1))
    space, labels = rational_certificate_space(s, q_values)
    grade, _ = endpoint_grade(space)
    visible = [single_k1_height(s, q) for q in q_values
               if s * q + (s - q) >= s * s // 2]
    visible_grade = reduce(gcd, (item[0] for item in visible), 0)
    if find_short:
        _, constraints = endpoint_grade(space)
        visible_height, _ = short_grade_certificate(constraints, grade)
    else:
        visible_height = min(item[1] for item in visible)
    return len(labels), space.cols, grade, visible_grade, visible_height


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ADJACENT_N_ENDPOINT_GRADE_IDEAL_S3_TO_S10:           EXACT",
        "RESIDUAL_SMITH_OBSTRUCTION_S_7_9_10:                 5,21,7",
        "VISIBLE_HEIGHTS_ARE_GLOBAL_MINIMA:                    NOT_CLAIMED",
    ):
        assert marker in report
    print("s mode rows dim exact_grade k1_gcd visible_height")
    for s in range(3, 11):
        q0 = s // 2
        fixed_grade, fixed_height = single_k1_height(s, q0)
        assert fixed_grade == FIXED_GRADE[s]
        print(s, "same", s, 1, fixed_grade, fixed_grade, fixed_height)
        result = verify_case(s, 1, find_short=(s <= 8))
        expected = EXPECTED[s]
        assert result[:4] == expected[:4]
        if s <= 8:
            assert result[4] == expected[4]
        else:
            result = result[:4] + (None,)
        print(s, "adjacent", *result)
    print("PASS: exact adjacent-n endpoint ideals for s=3..10")


if __name__ == "__main__":
    main()
