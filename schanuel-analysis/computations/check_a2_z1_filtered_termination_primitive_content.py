"""Low-memory exact checks for the A2 filtered-termination audit.

Nothing in this file promotes a bounded symbolic or local scan to an
all-order theorem.
"""

from __future__ import annotations

import os

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from check_a2_z1_multilevel_darboux_lift import scaled_second_darboux


def determinant_polynomial(order: int) -> sp.Poly:
    q = sp.symbols("q")
    size = 3 * order
    rows = [
        [
            q ** (j * m) * m**a * j**k
            for m in range(order)
            for k in range(3)
        ]
        for j in range(order)
        for a in range(3)
    ]
    matrix = DomainMatrix.from_list_sympy(size, size, rows)
    return sp.Poly(matrix.det().as_expr(), q)


def primitive_lowest_coefficient(poly: sp.Poly) -> tuple[int, int]:
    terms = poly.terms()
    content = abs(int(sp.gcd_list([coefficient for _, coefficient in terms])))
    lowest_order = min(monomial[0] for monomial, _ in terms)
    coefficient = int(dict(terms)[(lowest_order,)])
    return lowest_order, coefficient // content


def valuation(value: int, prime: int, precision: int) -> int:
    value %= prime**precision
    if value == 0:
        return precision
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def local_smith_valuations(matrix, prime: int, precision: int) -> list[int]:
    """Smith valuations below precision via DVR row/column elimination."""

    modulus = prime**precision
    work = [[entry % modulus for entry in row] for row in matrix]
    size = len(work)
    answer: list[int] = []
    for corner in range(size):
        best = min(
            (
                valuation(work[i][j], prime, precision),
                i,
                j,
            )
            for i in range(corner, size)
            for j in range(corner, size)
        )
        value, pivot_row, pivot_column = best
        if value == precision:
            answer.extend([precision] * (size - corner))
            break
        work[corner], work[pivot_row] = work[pivot_row], work[corner]
        for row in work:
            row[corner], row[pivot_column] = row[pivot_column], row[corner]

        power = prime**value
        reduced_modulus = prime ** (precision - value)
        unit = work[corner][corner] // power % reduced_modulus
        unit_inverse = pow(unit, -1, reduced_modulus)

        for row_index in range(corner + 1, size):
            assert work[row_index][corner] % power == 0
            multiplier = (
                work[row_index][corner] // power * unit_inverse
            ) % reduced_modulus
            work[row_index] = [
                (left - multiplier * right) % modulus
                for left, right in zip(work[row_index], work[corner])
            ]
        for column_index in range(corner + 1, size):
            assert work[corner][column_index] % power == 0
            multiplier = (
                work[corner][column_index] // power * unit_inverse
            ) % reduced_modulus
            for row_index in range(size):
                work[row_index][column_index] = (
                    work[row_index][column_index]
                    - multiplier * work[row_index][corner]
                ) % modulus
        answer.append(value)
    return answer


def even_second_darboux(order_half: int, prime: int, precision: int):
    scaled, pole_order, _ = scaled_second_darboux(
        2 * order_half, prime, precision
    )
    pole = prime**pole_order
    modulus = prime**precision
    assert all(entry % pole == 0 for row in scaled for entry in row)
    return [[entry // pole % modulus for entry in row] for row in scaled]


def main() -> None:
    # Exact symbolic finite certificates.  Orders through seven keep the
    # checker comfortably below the memory cost of a large corpus process.
    expected_orders = {3: 9, 4: 22, 5: 43, 6: 72, 7: 119}
    for order, expected_q_order in expected_orders.items():
        poly = determinant_polynomial(order)
        q_order, primitive_constant = primitive_lowest_coefficient(poly)
        assert q_order == expected_q_order
        assert abs(primitive_constant) == 1
        # This is the exact implication used at integer base two.
        assert (primitive_constant % 2) == 1

    # Optional extended symbolic certificate.  This is disabled by default
    # to keep the routine friendly to a workspace with other large jobs.
    # It both verifies n=8 and refutes the overstrong unit claim at n=9.
    if os.environ.get("A2_EXTENDED_SYMBOLIC") == "1":
        for order, expected_q_order, expected_absolute_constant in (
            (8, 183, 1),
            (9, 268, 81),
        ):
            poly = determinant_polynomial(order)
            q_order, primitive_constant = primitive_lowest_coefficient(poly)
            assert q_order == expected_q_order
            assert abs(primitive_constant) == expected_absolute_constant
            assert primitive_constant % 2 == 1

    # All-real-base poisedness is false already at n=5.
    q = sp.symbols("q")
    bad_factor = sp.Poly(
        q**8
        - 2 * q**7
        - 8 * q**6
        - 14 * q**5
        - 26 * q**4
        - 14 * q**3
        - 8 * q**2
        - 2 * q
        + 1,
        q,
    )
    assert determinant_polynomial(5).rem(bad_factor).is_zero
    real_roots = [
        float(sp.re(root))
        for root in sp.nroots(bad_factor)
        if abs(float(sp.im(root))) < 1e-10 and float(sp.re(root)) > 1
    ]
    assert len(real_roots) == 1 and 4.65 < real_roots[0] < 4.66

    # Basis-independent local invariant factors: the d=8 exception is one
    # valuation-two factor, while nearby legal samples have only 0/1 layers.
    for half_order, prime, expected in (
        (3, 7, {0: 3, 1: 3}),
        (7, 127, {0: 7, 1: 7}),
        (8, 17, {0: 8, 1: 7, 2: 1}),
        (9, 73, {0: 9, 1: 9}),
        (12, 13, {0: 12, 1: 12}),
    ):
        matrix = even_second_darboux(half_order, prime, precision=4)
        values = local_smith_valuations(matrix, prime, precision=4)
        histogram = {value: values.count(value) for value in set(values)}
        assert histogram == expected

    print(
        "A2 filtered-termination audit passed: primitive-content implication "
        "proved, bounded certificates exact, all-order termination remains open."
    )


if __name__ == "__main__":
    main()
