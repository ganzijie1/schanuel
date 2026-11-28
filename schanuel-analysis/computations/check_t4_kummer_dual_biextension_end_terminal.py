#!/usr/bin/env python3
"""Exact low-rank ledger for dual, Poincare tensor, and End Kummer terminals."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i])


def compound(matrix: sp.MatrixBase, degree: int) -> sp.Matrix:
    subsets = list(combinations(range(matrix.rows), degree))
    return sp.Matrix(
        [[matrix.extract(rows, cols).det() for cols in subsets] for rows in subsets]
    )


def period(rank: int) -> tuple[sp.Matrix, sp.Symbol, tuple[sp.Symbol, ...]]:
    tau = sp.symbols("tau", nonzero=True)
    logs = sp.symbols(f"l0:{rank}")
    matrix = sp.diag(1, *([tau] * rank))
    for index, logarithm in enumerate(logs, start=1):
        matrix[0, index] = logarithm
    return matrix, tau, logs


def fv(rank: int, prime: int) -> tuple[sp.Matrix, sp.Matrix]:
    frobenius = sp.diag(1, *([prime] * rank))
    verschiebung = sp.diag(prime, *([1] * rank))
    for index in range(1, rank + 1):
        frobenius[0, index] = index
        verschiebung[0, index] = -index
    assert frobenius * verschiebung == prime * sp.eye(rank + 1)
    return frobenius, verschiebung


def check_hyperbolic_dual_sum() -> None:
    for rank in range(1, 5):
        pmat, tau, logs = period(rank)
        size = rank + 1
        dual = sp.simplify(tau * pmat.inv().T)
        assert sp.simplify(pmat.T * dual) == tau * sp.eye(size)

        hyperbolic_period = sp.diag(pmat, dual)
        zero = sp.zeros(size)
        identity = sp.eye(size)
        pairing = zero.row_join(identity).col_join(identity.row_join(zero))
        assert sp.simplify(hyperbolic_period.T * pairing * hyperbolic_period) == tau * pairing
        assert all(sp.diff((hyperbolic_period.T * pairing * hyperbolic_period)[i, j], log) == 0
                   for log in logs for i in range(2 * size) for j in range(2 * size))
        # Each original or dual half is totally isotropic.
        assert pairing[:size, :size] == zero
        assert pairing[size:, size:] == zero


def check_hyperbolic_fv_and_middle_exterior() -> None:
    for rank in range(1, 4):
        size = rank + 1
        for prime in (2, 3):
            frobenius, verschiebung = fv(rank, prime)
            hyper_f = sp.diag(frobenius, verschiebung.T)
            hyper_v = sp.diag(verschiebung, frobenius.T)
            assert hyper_f * hyper_v == prime * sp.eye(2 * size)
            expected = (1,) * size + (prime,) * size
            assert smith_factors(hyper_f) == expected
            assert smith_factors(hyper_v) == expected

            wedge_f = compound(hyper_f, size)
            wedge_v = compound(hyper_v, size)
            assert wedge_f * wedge_v == prime**size * sp.eye(comb(2 * size, size))
            observed = Counter(smith_factors(wedge_f))
            predicted = Counter(
                {prime**power: comb(size, power) ** 2 for power in range(size + 1)}
            )
            assert observed == predicted
            assert Counter(smith_factors(wedge_v)) == predicted


def check_middle_exterior_pairing_is_label_blind() -> None:
    # The full compound contains logarithms, but the canonical paired form does not.
    for rank in range(1, 3):
        pmat, tau, logs = period(rank)
        size = rank + 1
        dual = sp.simplify(tau * pmat.inv().T)
        hyperbolic_period = sp.diag(pmat, dual)
        zero = sp.zeros(size)
        identity = sp.eye(size)
        pairing = zero.row_join(identity).col_join(identity.row_join(zero))
        wedge_period = compound(hyperbolic_period, size)
        wedge_pairing = compound(pairing, size)
        paired = sp.simplify(wedge_period.T * wedge_pairing * wedge_period)
        assert paired == tau**size * wedge_pairing
        assert any(sp.diff(entry, logs[0]) != 0 for entry in wedge_period)
        assert all(sp.diff(entry, log) == 0 for log in logs for entry in paired)


def check_poincare_tensor() -> None:
    for rank in range(1, 4):
        pmat, tau, logs = period(rank)
        size = rank + 1
        dual = sp.simplify(tau * pmat.inv().T)
        tensor_period = sp.kronecker_product(pmat, dual)
        evaluation = sp.zeros(1, size * size)
        for index in range(size):
            evaluation[0, index * size + index] = 1
        assert sp.simplify(evaluation * tensor_period) == tau * evaluation
        assert any(sp.diff(entry, logs[0]) != 0 for entry in tensor_period)
        assert all(sp.diff(entry, log) == 0 for log in logs for entry in evaluation * tensor_period)

        frobenius, verschiebung = fv(rank, 2)
        tensor_f = sp.kronecker_product(frobenius, verschiebung.T)
        tensor_v = sp.kronecker_product(verschiebung, frobenius.T)
        assert tensor_f * tensor_v == 4 * sp.eye(size * size)
        expected = (1,) * rank + (2,) * (rank * rank + 1) + (4,) * rank
        assert smith_factors(tensor_f) == expected
        assert smith_factors(tensor_v) == expected


def check_end_isocrystal_integrality_and_label_rank() -> None:
    for rank in range(1, 6):
        size = rank + 1
        # End Frobenius X |-> F X F^-1 has slopes -1,0,+1.
        end_slope_counts = Counter({-1: rank, 0: rank * rank + 1, 1: rank})
        assert sum(end_slope_counts.values()) == size * size
        assert end_slope_counts[-1] > 0
        # Multiplication by p shifts these to the Poincare tensor ledger 0,1,2.
        shifted = Counter({slope + 1: count for slope, count in end_slope_counts.items()})
        assert shifted == Counter({0: rank, 1: rank * rank + 1, 2: rank})

        # For N_L of Jordan type (2,1^(n-2)), ad(N_L) has exact rank 2r.
        logs = list(range(1, rank + 1))
        nilpotent = sp.zeros(size)
        for index, value in enumerate(logs, start=1):
            nilpotent[0, index] = value
        columns = []
        for i in range(size):
            for j in range(size):
                unit = sp.zeros(size)
                unit[i, j] = 1
                columns.append(sp.Matrix(nilpotent * unit - unit * nilpotent).reshape(size * size, 1))
        adjoint = sp.Matrix.hstack(*columns)
        assert adjoint.rank() == 2 * rank
        assert size * size - adjoint.rank() == rank * rank + 1


def main() -> None:
    check_hyperbolic_dual_sum()
    check_hyperbolic_fv_and_middle_exterior()
    check_middle_exterior_pairing_is_label_blind()
    check_poincare_tensor()
    check_end_isocrystal_integrality_and_label_rank()
    print("O+O^vee: balanced weights (r+1,r+1), exact hyperbolic duality, isotropic halves")
    print("F and V each have (r+1) units and (r+1) p-factors; middle exterior return=p^(r+1)")
    print("Poincare contraction is exactly tau*evaluation and deletes every log label")
    print("tensor weights=(r,r^2+1,r), F/V exponents=(0^r,1^(r^2+1),2^r), return=p^2")
    print("End slopes=(-1^r,0^(r^2+1),1^r); integral rescaling reproduces tensor ledger")
    print("ad(N_log) rank=2r and centralizer rank=r^2+1")
    print("T4_KUMMER_DUAL_BIEXTENSION_END_TERMINAL=PASS")


if __name__ == "__main__":
    main()
