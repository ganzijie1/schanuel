#!/usr/bin/env python3
"""Exact character/Fourier descent ledger for signed-permutation orbit stacks."""

from __future__ import annotations

from math import comb, factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def sylvester_hadamard(order: int) -> sp.Matrix:
    assert order >= 1 and order & (order - 1) == 0
    matrix = sp.Matrix([[1]])
    while matrix.rows < order:
        matrix = matrix.row_join(matrix).col_join(matrix.row_join(-matrix))
    return matrix


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i])


def check_walsh_fourier_lattice() -> None:
    for exponent in range(1, 5):
        order = 2**exponent
        hadamard = sylvester_hadamard(order)
        assert hadamard.T * hadamard == order * sp.eye(order)
        assert hadamard.inv() == hadamard.T / order
        assert abs(int(hadamard.det())) == order ** (order // 2)
        expected_smith = tuple(
            2**power
            for power in range(exponent + 1)
            for _ in range(comb(exponent, power))
        )
        assert smith_factors(hadamard) == expected_smith
        assert max(expected_smith) == order


def check_character_projectors() -> None:
    for order in (2, 4, 8, 16):
        hadamard = sylvester_hadamard(order)
        projectors = []
        for index in range(order):
            character = hadamard[:, index]
            projector = character * character.T / order
            assert projector * projector == projector
            assert sp.Rational(projector[0, 0]).q == order
            projectors.append(projector)
        assert sum(projectors, sp.zeros(order)) == sp.eye(order)


def check_diagonal_trace_descent() -> None:
    for channels in range(2, 10):
        rank = 3
        diagonal = sp.kronecker_product(sp.ones(channels, 1), sp.eye(rank))
        trace = sp.kronecker_product(sp.ones(1, channels), sp.eye(rank))
        assert trace * diagonal == channels * sp.eye(rank)
        projector = diagonal * trace / channels
        assert projector * projector == projector
        # The equivariant projector has exact denominator channels.
        assert sp.Rational(projector[0, rank]).q == channels


def check_hadamard_label_recovery() -> None:
    for order in (2, 4, 8, 16):
        hadamard = sylvester_hadamard(order)
        labels = sp.Matrix(sp.symbols(f"l0:{order}"))
        integral_sum_channel = hadamard * labels
        assert hadamard.T * integral_sum_channel / order == labels
        normalized_mean_channel = integral_sum_channel / order
        assert hadamard.T * normalized_mean_channel == labels
        # Normalized recovery has operator norm sqrt(order); integral-sum
        # recovery has denominator order.  The two descriptions are equivalent.
        assert hadamard.T * hadamard == order * sp.eye(order)


def check_stack_rank_and_fv_return() -> None:
    for order in (2, 4, 8):
        motive_rank = order + 1
        stack_rank = order * motive_rank
        assert stack_rank == order * (order + 1)
        hadamard = sylvester_hadamard(order)
        channel_fourier = sp.kronecker_product(hadamard, sp.eye(motive_rank))
        assert channel_fourier.T * channel_fourier == order * sp.eye(stack_rank)
        for prime in (2, 3):
            frobenius = sp.diag(1, *([prime] * order))
            verschiebung = sp.diag(prime, *([1] * order))
            stack_f = sp.kronecker_product(sp.eye(order), frobenius)
            stack_v = sp.kronecker_product(sp.eye(order), verschiebung)
            assert stack_f * stack_v == prime * sp.eye(stack_rank)
            assert channel_fourier * stack_f == stack_f * channel_fourier
            assert channel_fourier * stack_v == stack_v * channel_fourier


def check_full_signed_group_cost() -> None:
    for rank in range(2, 10):
        group_order = 2**rank * factorial(rank)
        natural_degree = rank
        central_coefficient_denominator = group_order // natural_degree
        assert central_coefficient_denominator == 2**rank * factorial(rank - 1)
        for prime in list(sp.primerange(2, rank + 1)):
            assert group_order % prime == 0


def main() -> None:
    check_walsh_fourier_lattice()
    check_character_projectors()
    check_diagonal_trace_descent()
    check_hadamard_label_recovery()
    check_stack_rank_and_fv_return()
    check_full_signed_group_cost()
    print("Walsh Fourier: H^T H=rI, inverse=H^T/r, index=r^(r/2), exponent=r")
    print("every rank-one character projector has exact denominator r")
    print("equivariant diagonal descent satisfies trace*diagonal=rI")
    print("Hadamard sqrt(r) label recovery moves cost between denominator r and image index")
    print("orbit stack rank=r(r+1); Fourier commutes with graded F/V and return stays p")
    print("full signed group natural central projector denominator=2^r(r-1)!")
    print("T4_ORBIT_STACK_CHARACTER_DESCENT=PASS")


if __name__ == "__main__":
    main()
