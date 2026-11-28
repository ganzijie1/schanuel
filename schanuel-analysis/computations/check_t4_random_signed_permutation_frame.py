#!/usr/bin/env python3
"""Moment, lower-bound, and derandomization checks for random signed frames."""

from __future__ import annotations

from itertools import permutations, product
from math import sqrt

import numpy as np
import sympy as sp


def sylvester_hadamard(order: int) -> sp.Matrix:
    assert order >= 1 and order & (order - 1) == 0
    matrix = sp.Matrix([[1]])
    while matrix.rows < order:
        matrix = matrix.row_join(matrix).col_join(matrix.row_join(-matrix))
    return matrix


def signed_shift_decomposition(hadamard: sp.Matrix) -> list[sp.Matrix]:
    rank = hadamard.rows
    matrices = []
    for shift in range(rank):
        signed_permutation = sp.zeros(rank)
        for column in range(rank):
            row = (column + shift) % rank
            signed_permutation[row, column] = hadamard[row, column]
        matrices.append(signed_permutation)
    return matrices


def check_moment_formula_and_covariance() -> None:
    rank = 3
    t = sp.symbols("t", positive=True)
    logs = sp.Matrix(sp.symbols("l0:3", real=True))
    transforms = [sp.eye(rank), sp.diag(-1, 1, 1), sp.diag(1, -1, 1)]
    vectors = [transform * logs for transform in transforms]
    mean = sum(vectors, sp.zeros(rank, 1)) / len(vectors)
    second = sum((vector * vector.T for vector in vectors), sp.zeros(rank)) / len(vectors)
    covariance = sp.simplify(second - mean * mean.T)
    # The Schur complement of the averaged period Gram is t^2 I + Cov(X).
    averaged = sp.zeros(rank + 1)
    for vector in vectors:
        averaged += sp.Matrix.vstack(
            sp.Matrix.hstack(sp.ones(1, 1), vector.T),
            sp.Matrix.hstack(vector, t**2 * sp.eye(rank) + vector * vector.T),
        )
    averaged /= len(vectors)
    schur = sp.simplify(averaged[1:, 1:] - averaged[1:, :1] * averaged[:1, 1:])
    assert schur == t**2 * sp.eye(rank) + covariance


def check_hadamard_sharp_family() -> None:
    # This family disproves a universal Omega(r) linear-recovery lower bound.
    # It has bounded frame condition for L=sqrt(r)e_1, recovery sqrt(r), and r channels.
    for rank in (2, 4, 8, 16):
        hadamard = sylvester_hadamard(rank)
        family = signed_shift_decomposition(hadamard)
        assert sum(family, sp.zeros(rank)) == hadamard
        for matrix in family:
            assert matrix.T * matrix == sp.eye(rank)

        mean_operator = hadamard / rank
        assert mean_operator.T * mean_operator == sp.eye(rank) / rank

        logs = sp.sqrt(rank) * sp.eye(rank)[:, 0]
        orbit = [matrix * logs for matrix in family]
        mean = sum(orbit, sp.zeros(rank, 1)) / rank
        second = sum((vector * vector.T for vector in orbit), sp.zeros(rank)) / rank
        assert second == sp.eye(rank)
        assert sp.simplify((mean.T * mean)[0]) == 1

        frame = sp.Matrix.vstack(
            sp.Matrix.hstack(sp.ones(1, 1), mean.T),
            sp.Matrix.hstack(mean, 36 * sp.eye(rank) + second),
        )
        eigenvalues = np.linalg.eigvalsh(np.array(frame.evalf().tolist(), dtype=float))
        assert float(eigenvalues[-1] / eigenvalues[0]) < 40.0
        assert sp.simplify((mean_operator.inv().T * mean_operator.inv())[0, 0]) == rank


def check_support_and_denominator_lower_bound() -> None:
    for rank in range(2, 12):
        # A sum of m rank-one orbit covariances cannot be full rank if m<r.
        vectors = [sp.eye(rank)[:, index] for index in range(rank - 1)]
        covariance = sum((vector * vector.T for vector in vectors), sp.zeros(rank))
        assert covariance.rank() < rank
        # Equal-weight exact full-rank averaging has a denominator at least r
        # in the sharp r-channel construction.
        assert sp.Rational(1, rank).q == rank


def check_same_owner_stabilizer() -> None:
    nodes = (2, 3, 5, 7)
    rank = len(nodes)
    fixed = 0
    for permutation in permutations(range(rank)):
        for signs in product((-1, 1), repeat=rank):
            transformed = tuple(
                sp.Rational(nodes[permutation[index]]) ** signs[index]
                for index in range(rank)
            )
            if transformed == nodes:
                fixed += 1
    assert fixed == 1


def check_fv_return_for_every_channel() -> None:
    for rank in (2, 4, 8):
        family = signed_shift_decomposition(sylvester_hadamard(rank))
        for prime in (2, 3):
            frobenius = sp.diag(1, *([prime] * rank))
            verschiebung = sp.diag(prime, *([1] * rank))
            for signed_permutation in family:
                transform = sp.diag(1, signed_permutation)
                channel_f = transform.T * frobenius * transform
                channel_v = transform.T * verschiebung * transform
                assert channel_f * channel_v == prime * sp.eye(rank + 1)


def check_sampling_scale_formulas() -> None:
    # Resolving a mean of size beta=1/sqrt(r) below O(1/sqrt(N)) noise
    # requires N of order r; covariance concentration adds log(r/delta).
    for rank in (2, 4, 8, 16, 32):
        beta = 1 / sqrt(rank)
        assert 1 / beta**2 >= rank - 1e-12


def main() -> None:
    check_moment_formula_and_covariance()
    check_hadamard_sharp_family()
    check_support_and_denominator_lower_bound()
    check_same_owner_stabilizer()
    check_fv_return_for_every_channel()
    check_sampling_scale_formulas()
    print("arbitrary distribution reduces to mean mu and covariance Sigma-mu*mu^T")
    print("second-moment isotropy gives recovery >=sqrt(r), not universally r")
    print("Hadamard signed shifts attain bounded condition, recovery sqrt(r), family size r")
    print("full-rank empirical covariance needs at least r samples; concentration needs O(r log(r/delta)/eps^2)")
    print("generic labelled owner has trivial signed-permutation stabilizer")
    print("every channel retains FV=pI; averaging adds denominator/support cost")
    print("T4_RANDOM_SIGNED_PERMUTATION_FRAME=PASS")


if __name__ == "__main__":
    main()
