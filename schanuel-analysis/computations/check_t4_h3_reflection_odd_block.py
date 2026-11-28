"""Exact reflection odd-block audit for the endpoint polarized family.

No lattice reduction is used.  The checker verifies an all-s integer basis
construction and its determinant/Schur identities at small exact sizes.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_h3_endpoint_polarized_coordinate_dual_family import (
    bordered_matrix,
    column,
    jet_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-REFLECTION-ODD-BLOCK-SCHUR-AUDIT.md"


def polynomial_product(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def polynomial_power(base: list[int], exponent: int) -> list[int]:
    out = [1]
    for _ in range(exponent):
        out = polynomial_product(out, base)
    return out


def shifted_power(shift: int, exponent: int) -> list[int]:
    return [comb(exponent, degree) * (-shift) ** (exponent - degree)
            for degree in range(exponent + 1)]


def reflection_basis(s: int, order: int) -> fmpz_mat:
    """Columns are degree-ordered integral reflection eigenpolynomials."""
    columns: list[list[int]] = []
    if s % 2:
        center = (s - 1) // 2
        columns = [shifted_power(center, degree) for degree in range(order)]
    else:
        left_center = (s - 2) // 2
        # U=(x-a)(a+1-x), V=2x-(s-1), with R(U)=U, R(V)=-V.
        u = polynomial_product([-left_center, 1], [left_center + 1, -1])
        v = [-(s - 1), 2]
        for degree in range(order):
            power = polynomial_power(u, degree // 2)
            columns.append(power if degree % 2 == 0 else polynomial_product(v, power))
    return fmpz_mat([
        [columns[column][row] if row < len(columns[column]) else 0
         for column in range(order)]
        for row in range(order)
    ])


def principal_block(matrix: fmpz_mat, indices: list[int]) -> fmpz_mat:
    return fmpz_mat([[matrix[i, j] for j in indices] for i in indices])


def vector_block(vector: fmpz_mat, indices: list[int]) -> fmpz_mat:
    return fmpz_mat([[vector[i, 0]] for i in indices])


def phase_bordered(gram: fmpz_mat, endpoint: fmpz_mat, functional: fmpz_mat) -> fmpz_mat:
    size = gram.nrows()
    return fmpz_mat([
        [
            gram[row, col]
            if row < size and col < size
            else endpoint[row, 0]
            if row < size
            else -functional[col, 0]
            if col < size
            else 0
            for col in range(size + 1)
        ]
        for row in range(size + 1)
    ])


def ldl_schur(gram: fmpz_mat, functional: fmpz_mat) -> Fraction:
    """Exact dense LDL recurrence for 2-w^T gram^-1 w."""
    size = gram.nrows()
    diagonal: list[Fraction] = []
    lower = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    transformed: list[Fraction] = []
    schur = Fraction(2)
    for i in range(size):
        lower[i][i] = Fraction(1)
        pivot = Fraction(int(gram[i, i])) - sum(
            lower[i][k] * lower[i][k] * diagonal[k] for k in range(i)
        )
        assert pivot > 0
        diagonal.append(pivot)
        for j in range(i + 1, size):
            lower[j][i] = (
                Fraction(int(gram[j, i]))
                - sum(lower[j][k] * lower[i][k] * diagonal[k] for k in range(i))
            ) / pivot
        value = Fraction(int(functional[i, 0])) - sum(
            lower[i][k] * transformed[k] for k in range(i)
        )
        transformed.append(value)
        schur -= value * value / pivot
        assert schur > 0
    return schur


def verify_case(s: int) -> tuple[int, int, int, int]:
    matrix = jet_matrix(s)
    order = matrix.nrows()
    gram = matrix * matrix.transpose()
    determinant = int(gram.det())
    basis = reflection_basis(s, order)
    odd_count = order // 2
    expected_basis_det = 1 if s % 2 else 2 ** odd_count
    assert abs(int(basis.det())) == expected_basis_det

    transformed_gram = basis.transpose() * gram * basis
    even = list(range(0, order, 2))
    odd = list(range(1, order, 2))
    assert all(transformed_gram[i, j] == 0 for i in even for j in odd)
    even_gram = principal_block(transformed_gram, even)
    odd_gram = principal_block(transformed_gram, odd)
    even_det = int(even_gram.det())
    odd_det = int(odd_gram.det())
    assert even_det * odd_det == expected_basis_det**2 * determinant

    left_index = s - 1
    right_index = (s - 1) * s + s - 1
    polarized_u = column(matrix, right_index) + ((-1) ** s) * column(matrix, left_index)
    endpoint = fmpz_mat([[s**degree] for degree in range(order)])
    transformed_u = basis.transpose() * polarized_u
    transformed_endpoint = basis.transpose() * endpoint
    assert all(transformed_u[index, 0] == 0 for index in even)
    odd_u = vector_block(transformed_u, odd)
    odd_endpoint = vector_block(transformed_endpoint, odd)

    even_u_full = column(matrix, right_index) - ((-1) ** s) * column(matrix, left_index)
    transformed_even_u = basis.transpose() * even_u_full
    assert all(transformed_even_u[index, 0] == 0 for index in odd)
    even_u = vector_block(transformed_even_u, even)
    even_endpoint = vector_block(transformed_endpoint, even)

    odd_norm_border = bordered_matrix(odd_gram, odd_u, 2)
    odd_schur_det = int(odd_norm_border.det())
    odd_phase_det = int(phase_bordered(odd_gram, odd_endpoint, odd_u).det())
    assert odd_schur_det > 0

    inverse = gram.inv()
    norm_raw = (polarized_u.transpose() * inverse * fmpq_mat(polarized_u))[0, 0]
    phase_raw = (polarized_u.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    norm = Fraction(2) - Fraction(int(norm_raw.numerator), int(norm_raw.denominator))
    phase = Fraction(int(phase_raw.numerator), int(phase_raw.denominator))
    assert norm == Fraction(odd_schur_det, odd_det)
    assert phase == Fraction(odd_phase_det, odd_det)
    assert ldl_schur(odd_gram, odd_u) == norm

    # e_R=(z_even+z_odd)/2.  Orthogonality gives the exact two-block unit
    # corner formulas; unlike the polarized vector, it is not odd-only.
    even_inverse = even_gram.inv()
    odd_inverse = odd_gram.inv()
    even_correction = (even_u.transpose() * even_inverse * fmpq_mat(even_u))[0, 0]
    odd_correction = (odd_u.transpose() * odd_inverse * fmpq_mat(odd_u))[0, 0]
    even_phase = (even_u.transpose() * even_inverse * fmpq_mat(even_endpoint))[0, 0]
    odd_phase = (odd_u.transpose() * odd_inverse * fmpq_mat(odd_endpoint))[0, 0]
    right_u = column(matrix, right_index)
    unit_norm = 1 - (right_u.transpose() * inverse * fmpq_mat(right_u))[0, 0]
    unit_phase = (right_u.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    assert unit_norm == 1 - (even_correction + odd_correction) / 4
    assert unit_phase == (even_phase + odd_phase) / 2
    return order, expected_basis_det, odd_det, odd_schur_det


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "POLARIZED_FAMILY_LIVES_IN_ODD_BLOCK:                 EXACT",
        "OPTIMAL_INTEGER_REFLECTION_BASIS_2_COST:             0_IF_S_ODD__FLOOR_M2_IF_S_EVEN",
        "ODD_BLOCK_SCHUR_CRAMER_FORMULAS:                     EXACT",
        "UNIT_CORNER_TWO_BLOCK_DECOMPOSITION:                 EXACT",
        "SCALAR_POSITIVE_CONTINUED_FRACTION:                  NOT_OBTAINED",
    ):
        assert marker in text


def main() -> None:
    check_report()
    for s in range(3, 8):
        order, basis_det, odd_det, schur_det = verify_case(s)
        print(
            f"s={s} m={order} detQ={basis_det} "
            f"odd_det_bits={odd_det.bit_length()} schur_det_bits={schur_det.bit_length()}"
        )
    print("PASS: reflection odd-block Schur identities; no LLL")


if __name__ == "__main__":
    main()
