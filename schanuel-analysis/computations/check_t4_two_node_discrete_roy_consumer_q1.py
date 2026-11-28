#!/usr/bin/env python3
"""Finite exact q=1 audit for the candidate two-node Roy consumer (3,6)."""

from __future__ import annotations

from math import gcd, lcm

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_actual_endpoint_finite_ski_audit import COEFFICIENTS, build_endpoint
from t4_actual_evaluation_row_intertwining import evaluation_row


MK = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def shifted_certificate(labels, source_size: int, degree: int) -> sp.SparseMatrix:
    entries = {}
    for coefficient, (mode, order) in zip(COEFFICIENTS, MK):
        if coefficient:
            entries[(6 * labels.index((degree, mode, order)), 0)] = coefficient
    return sp.SparseMatrix(source_size, 1, entries)


def nonzero_smith(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def rank_mod_p(matrix: sp.MatrixBase, prime: int) -> int:
    rows = [[int(matrix[i, j]) % prime for j in range(matrix.cols)] for i in range(matrix.rows)]
    rank = 0
    for col in range(matrix.cols):
        pivot = next((r for r in range(rank, matrix.rows) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, prime)
        rows[rank] = [(inv * value) % prime for value in rows[rank]]
        for r in range(matrix.rows):
            if r != rank and rows[r][col]:
                scale = rows[r][col]
                rows[r] = [
                    (value - scale * pivot_value) % prime
                    for value, pivot_value in zip(rows[r], rows[rank])
                ]
        rank += 1
    return rank


def check_raw_same_orbit() -> None:
    Z, W, U, V = sp.symbols("Z W U V")

    def derivation(expr):
        return sp.expand(sp.diff(expr, Z) + W * sp.diff(expr, W))

    def shift(expr):
        return sp.expand(expr.subs({Z: Z + U, W: 2 * W}, simultaneous=True))

    # T_U commutes with D before specialization.  Check a basis sufficient
    # for the finite degree-two model and two jet levels.
    for i in range(3):
        for j in range(3):
            expr = Z**i * W**j
            for _h in range(3):
                assert sp.expand(derivation(shift(expr)) - shift(derivation(expr))) == 0
                left = shift(expr).subs({Z: V, W: 3}, simultaneous=True)
                right = expr.subs({Z: U + V, W: 6}, simultaneous=True)
                assert sp.expand(left - right) == 0
                # Both values descend through the same sample relation
                # G=U-(V^2-1); no separate quotient is introduced.
                assert sp.expand((left - right).subs(U, V**2 - 1)) == 0
                expr = derivation(expr)


def check_raw_crt_and_resultant() -> tuple[sp.Matrix, sp.Matrix]:
    T = sp.symbols("T")
    nodes = (3, 6)
    vandermonde = sp.Matrix([[1, node] for node in nodes])
    actual_packet = 3 * vandermonde

    assert int(vandermonde.det()) == 3
    assert abs(int(sp.resultant(T - 3, T - 6, T))) == 3
    assert nonzero_smith(vandermonde) == [1, 3]
    assert nonzero_smith(actual_packet) == [3, 9]
    assert int(actual_packet.det()) == 27
    assert gcd(*(abs(int(value)) for value in actual_packet)) == 3

    inverse = vandermonde.inv()
    denominator = 1
    for value in inverse:
        denominator = lcm(denominator, int(sp.denom(value)))
    assert denominator == 3
    assert vandermonde.adjugate() * actual_packet == 9 * sp.eye(2)
    return vandermonde, actual_packet


def check_all_finite_residues(vandermonde: sp.Matrix, actual_packet: sp.Matrix) -> None:
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    for prime in primes:
        raw_rank = rank_mod_p(vandermonde, prime)
        actual_rank = rank_mod_p(actual_packet, prime)
        nodes_coincide = (3 - 6) % prime == 0
        if prime == 3:
            assert nodes_coincide
            assert raw_rank == 1
            assert actual_rank == 0
        else:
            assert not nodes_coincide
            assert raw_rank == actual_rank == 2
    # In particular, the separate origin-collision primes do not survive
    # jointly: node 3 is bad at 2 and node 6 at 5, but both matrices are
    # invertible at each of those primes.
    assert rank_mod_p(actual_packet, 2) == 2
    assert rank_mod_p(actual_packet, 5) == 2


def check_literal_actual_q1(vandermonde: sp.Matrix, actual_packet: sp.Matrix) -> None:
    q = 1
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    target_indices = [rows.index((degree, 0, 0)) for degree in range(2)]
    target_packet = sp.SparseMatrix(
        endpoint.rows,
        2,
        {(index, column): 1 for column, index in enumerate(target_indices)},
    )
    source_packet = sp.SparseMatrix.hstack(
        shifted_certificate(labels, endpoint.cols, 0),
        shifted_certificate(labels, endpoint.cols, 1),
    )

    assert endpoint * source_packet == 3 * target_packet
    assert target_packet.T * endpoint * source_packet == 3 * sp.eye(2)

    two_rows = sp.Matrix.vstack(
        evaluation_row(rows, 3, 0, 0),
        evaluation_row(rows, 6, 0, 0),
    )
    evaluated = two_rows * endpoint[: len(rows), :] * source_packet
    assert evaluated == actual_packet
    assert evaluated == 3 * vandermonde

    # The declared one-node endpoint is only the first row and has rank one.
    declared = evaluation_row(rows, 3, 0, 0) * endpoint[: len(rows), :] * source_packet
    assert declared == sp.Matrix([[3, 9]])
    assert declared.rank() == 1
    assert nonzero_smith(declared) == [3]


def main() -> None:
    check_raw_same_orbit()
    vandermonde, actual_packet = check_raw_crt_and_resultant()
    check_all_finite_residues(vandermonde, actual_packet)
    check_literal_actual_q1(vandermonde, actual_packet)
    print("raw node matrix V=[[1,3],[1,6]], SNF=(1,3), resultant=3")
    print("literal actual q=1 matrix 3V, SNF=(3,9), determinant=27")
    print("local ranks: p=3 raw/actual=1/0; p!=3 raw/actual=2/2")
    print("minimal interpolation return denominator=3")
    print("T4_TWO_NODE_DISCRETE_ROY_CONSUMER_Q1=PASS")


if __name__ == "__main__":
    main()
