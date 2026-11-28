#!/usr/bin/env python3
"""Newton/binomial basis audit on the literal T4 graded packet."""

from __future__ import annotations

from math import factorial, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_actual_multinode_vandermonde_return import (
    shifted_certificate,
    vandermonde,
)
from check_t4_actual_endpoint_finite_ski_audit import build_endpoint
from t4_actual_evaluation_row_intertwining import evaluation_row


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-NEWTON-DIVIDED-POWER-RETURN-AUDIT.md"


def signed_stirling_first(n: int, k: int) -> int:
    """Coefficient of x^k in the falling factorial (x)_n."""
    if n == k == 0:
        return 1
    if n == 0 or k == 0:
        return 0
    return signed_stirling_first(n - 1, k - 1) - (n - 1) * signed_stirling_first(n - 1, k)


def stirling_second(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k == 0:
        return 0
    return stirling_second(n - 1, k - 1) + k * stirling_second(n - 1, k)


def falling_change(rank: int) -> sp.Matrix:
    # Columns are (x)_s in the power basis 1,x,... .
    return sp.Matrix(
        rank,
        rank,
        lambda power, falling: signed_stirling_first(falling, power),
    )


def arithmetic_falling_change(rank: int, offset: int, step: int) -> sp.Matrix:
    """Columns are prod_{j<s}(x-offset-step*j) in the power basis."""
    x = sp.symbols("x")
    columns = []
    for degree in range(rank):
        polynomial = sp.Poly(
            sp.prod(x - offset - step * j for j in range(degree)), x, domain=ZZ
        )
        columns.append(
            sp.Matrix([int(polynomial.nth(power)) for power in range(rank)])
        )
    return sp.Matrix.hstack(*columns)


def power_in_binomial(rank: int) -> sp.Matrix:
    # Columns are x^k in the binomial basis binom(x,s).
    return sp.Matrix(
        rank,
        rank,
        lambda falling, power: factorial(falling) * stirling_second(power, falling),
    )


def pascal(rank: int) -> sp.Matrix:
    return sp.Matrix(
        rank,
        rank,
        lambda node, degree: sp.binomial(node, degree) if degree <= node else 0,
    )


def smith(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i]]


def lcm(values: list[int]) -> int:
    out = 1
    for value in values:
        out = out * value // gcd(out, value)
    return out


def check_rank(rank: int) -> None:
    nodes = list(range(rank))
    vander = vandermonde(nodes, rank)
    change = falling_change(rank)
    diagonal = sp.diag(*(factorial(i) for i in range(rank)))
    pascal_matrix = pascal(rank)

    assert int(change.det()) == 1
    assert vander * change == pascal_matrix * diagonal
    assert smith(vander) == [factorial(i) for i in range(rank)]
    assert smith(3 * vander * change) == [3 * factorial(i) for i in range(rank)]

    binomial_change = change * diagonal.inv()
    assert vander * binomial_change == pascal_matrix
    assert int(pascal_matrix.det()) == 1

    inclusion = power_in_binomial(rank)
    assert inclusion == binomial_change.inv()
    assert smith(inclusion) == [factorial(i) for i in range(rank)]
    assert abs(int(inclusion.det())) == sp.prod(factorial(i) for i in range(rank))

    # The least common scalar clearing the binomial basis is (r-1)!, whereas
    # its determinant-line index is the product of all factorials.
    denominators = []
    for entry in binomial_change:
        denominators.append(int(sp.denom(entry)))
    assert lcm(denominators) == factorial(rank - 1)

    # Literal actual endpoint check, not merely a polynomial model.
    q = rank - 1
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    packet = sp.SparseMatrix.hstack(
        *(shifted_certificate(labels, endpoint.cols, degree) for degree in range(rank))
    )
    evaluations = sp.Matrix.vstack(*(evaluation_row(rows, node, 0, 0) for node in nodes))
    actual = evaluations * endpoint[: len(rows), :] * packet
    assert actual == 3 * vander
    assert actual * change == 3 * pascal_matrix * diagonal

    # Falling changes preserve the constant direction and the literal a=3.
    assert list(change[:, 0]) == [1] + [0] * (rank - 1)
    assert list(binomial_change[:, 0]) == [1] + [0] * (rank - 1)


def check_arithmetic_rank(rank: int, offset: int, step: int) -> None:
    assert step > 0
    nodes = [offset + step * i for i in range(rank)]
    vander = vandermonde(nodes, rank)
    change = arithmetic_falling_change(rank, offset, step)
    diagonal_values = [step**i * factorial(i) for i in range(rank)]
    diagonal = sp.diag(*diagonal_values)
    pascal_matrix = pascal(rank)

    assert int(change.det()) == 1
    assert vander * change == pascal_matrix * diagonal
    assert smith(vander) == diagonal_values

    binomial_change = change * diagonal.inv()
    assert vander * binomial_change == pascal_matrix
    inclusion = binomial_change.inv()
    assert all(entry.q == 1 for entry in inclusion)
    assert smith(inclusion) == diagonal_values
    expected_index = step ** (rank * (rank - 1) // 2) * sp.prod(
        factorial(i) for i in range(rank)
    )
    assert abs(int(vander.det())) == expected_index
    assert abs(int(inclusion.det())) == expected_index
    assert lcm([int(sp.denom(entry)) for entry in binomial_change]) == (
        step ** (rank - 1) * factorial(rank - 1)
    )

    q = rank - 1
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    packet = sp.SparseMatrix.hstack(
        *(shifted_certificate(labels, endpoint.cols, degree) for degree in range(rank))
    )
    evaluations = sp.Matrix.vstack(*(evaluation_row(rows, node, 0, 0) for node in nodes))
    actual = evaluations * endpoint[: len(rows), :] * packet
    assert actual == 3 * vander
    assert actual * change == 3 * pascal_matrix * diagonal


def main() -> None:
    for rank in range(1, 8):
        check_rank(rank)
    for rank in range(1, 7):
        check_arithmetic_rank(rank, offset=-2, step=2)
        check_arithmetic_rank(rank, offset=5, step=3)

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "FALLING_CHANGE_ON_LITERAL_PACKET: UNIMODULAR",
        "BINOMIAL_EVALUATION_MATRIX: UNIT_LOWER_TRIANGULAR",
        "BINOMIAL_OVERLATTICE_INDEX: product_(s=0)^(r-1) s!",
        "MINIMAL_COMMON_BASIS_DENOMINATOR: (r-1)!",
        "DETERMINANT_LINE_RETURN_COST: EXACTLY_VANDERMONDE",
        "EXISTING_T4_HASSE_OWNS_PRODUCTION_BINOMIAL_LATTICE: FALSE",
        "DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor

    print("literal T4 ranks checked: 1..7")
    print("V*C_falling=Pascal*diag(s!): exact")
    print("SNF(V)=SNF(power-to-binomial inclusion)=(0!,...,r-1!): exact")
    print("common basis denominator=(r-1)!, determinant index=product s!: exact")
    print("arithmetic-node offsets -2,5 and steps 2,3 checked: ranks 1..6")
    print("T4_NEWTON_DIVIDED_POWER_RETURN_AUDIT: PASS")


if __name__ == "__main__":
    main()
