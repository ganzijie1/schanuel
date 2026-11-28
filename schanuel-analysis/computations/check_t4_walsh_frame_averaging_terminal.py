#!/usr/bin/env python3
"""Low-memory checks for Walsh/sign/permutation averaging of Kummer frames."""

from __future__ import annotations

from math import ceil, log2

import sympy as sp


def walsh_signs(rank: int) -> sp.Matrix:
    """Rows of the smallest power-of-two Walsh table with r nontrivial columns."""
    order = 2 ** ceil(log2(rank + 1))
    rows = []
    for point in range(order):
        row = []
        for character in range(1, rank + 1):
            parity = (point & character).bit_count() % 2
            row.append(-1 if parity else 1)
        rows.append(row)
    return sp.Matrix(rows)


def period(rank: int, t: sp.Expr, logs: tuple[sp.Expr, ...]) -> sp.Matrix:
    matrix = sp.diag(1, *([t] * rank))
    for index, logarithm in enumerate(logs, start=1):
        matrix[0, index] = logarithm
    return matrix


def cyclic_permutation(rank: int, shift: int) -> sp.Matrix:
    permutation = sp.zeros(rank)
    for index in range(rank):
        permutation[(index + shift) % rank, index] = 1
    return permutation


def check_walsh_orthogonality() -> None:
    for rank in range(1, 17):
        signs = walsh_signs(rank)
        order = signs.rows
        assert order < 2 * (rank + 1)
        assert signs.T * signs == order * sp.eye(rank)
        assert sp.ones(1, order) * signs == sp.zeros(1, rank)


def check_signed_and_permuted_average() -> None:
    for rank in range(1, 7):
        t = sp.symbols("t", positive=True)
        logs = sp.symbols(f"l0:{rank}", real=True)
        pmat = period(rank, t, logs)
        gram = pmat.T * pmat
        signs = walsh_signs(rank)
        signed_sum = sp.zeros(rank + 1)
        for row in range(signs.rows):
            signature = sp.diag(1, *list(signs.row(row)))
            signed_sum += signature.T * gram * signature
        signed_average = sp.simplify(signed_sum / signs.rows)
        expected_signed = sp.diag(1, *[t**2 + logarithm**2 for logarithm in logs])
        assert signed_average == expected_signed

        permuted_sum = sp.zeros(rank + 1)
        for shift in range(rank):
            permutation = sp.diag(1, cyclic_permutation(rank, shift))
            permuted_sum += permutation.T * signed_average * permutation
        average = sp.simplify(permuted_sum / rank)
        radius2 = sum(logarithm**2 for logarithm in logs)
        expected = sp.diag(1, *([t**2 + radius2 / rank] * rank))
        assert average == expected
        assert all(sp.diff(entry, logarithm) == 0 for entry in average for logarithm in logs) is False
        # Linear labels and cross-products have disappeared; only R^2 remains.
        assert all(sp.diff(average[0, j], logs[j - 1]) == 0 for j in range(1, rank + 1))


def check_hyperbolic_average_and_full_tightening() -> None:
    for rank in range(2, 6):
        t = sp.symbols("t", positive=True)
        logs = sp.symbols(f"l0:{rank}", real=True)
        radius2 = sum(logarithm**2 for logarithm in logs)
        radial = radius2 / rank

        # After Walsh and toric permutations on both dual halves.
        averaged_hyperbolic = sp.diag(
            1,
            *([t**2 + radial] * rank),
            t**2 + radius2,
            *([1] * rank),
        )
        dimension = 2 * (rank + 1)
        swap = sp.zeros(dimension)
        size = rank + 1
        swap[:size, size:] = sp.eye(size)
        swap[size:, :size] = sp.eye(size)
        swap_average = sp.simplify((averaged_hyperbolic + swap.T * averaged_hyperbolic * swap) / 2)
        assert swap_average[0, 0] == (1 + t**2 + radius2) / 2
        assert swap_average[1, 1] == (1 + t**2 + radial) / 2

        # Averaging over all coordinate permutations is exactly scalar/tight,
        # but those permutations mix source, toric, original, and dual grades.
        scalar = sp.simplify(sp.trace(averaged_hyperbolic) / dimension)
        assert scalar == sp.simplify((1 + t**2) / 2 + radius2 / (rank + 1))


def check_output_actions_do_not_help() -> None:
    for rank in range(1, 5):
        t = sp.Integer(6)
        logs = tuple(sp.Integer(index + 1) for index in range(rank))
        pmat = period(rank, t, logs)
        gram = pmat.T * pmat
        # A representative orthogonal output signature leaves B^*B unchanged.
        output_signature = sp.diag(*[(-1) ** index for index in range(rank + 1)])
        assert (output_signature * pmat).T * (output_signature * pmat) == gram


def check_biased_label_retention_cost() -> None:
    for rank in range(2, 9):
        t = sp.symbols("t", positive=True)
        logs = sp.symbols(f"l0:{rank}", real=True)
        pmat = period(rank, t, logs)
        gram = pmat.T * pmat
        radius2 = sum(logarithm**2 for logarithm in logs)
        radial_average = sp.diag(1, *([t**2 + radius2 / rank] * rank))
        family = walsh_signs(rank).rows * rank
        biased = sp.simplify((family * radial_average + gram) / (family + 1))
        # All linear labels survive only through the distinguished channel,
        # suppressed by exactly 1/(family+1).
        for index, logarithm in enumerate(logs, start=1):
            assert sp.diff(biased[0, index], logarithm) == sp.Rational(1, family + 1)
        assert family < 2 * rank * (rank + 1)


def check_fv_and_denominator_ledger() -> None:
    for rank in range(1, 9):
        walsh_order = walsh_signs(rank).rows
        family = walsh_order * rank
        assert family >= rank
        # Normalized averaging introduces 1/family; using the integral sum
        # moves the same factor to synthesis/reconstruction.
        assert sp.Rational(1, family).q == family
        for prime in (2, 3):
            frobenius = sp.diag(1, *([prime] * rank))
            verschiebung = sp.diag(prime, *([1] * rank))
            assert frobenius * verschiebung == prime * sp.eye(rank + 1)
            # Toric signed permutations commute with the graded F and V.
            signature = sp.diag(1, *([(-1) ** index for index in range(rank)]))
            assert signature * frobenius == frobenius * signature
            assert signature * verschiebung == verschiebung * signature


def main() -> None:
    check_walsh_orthogonality()
    check_signed_and_permuted_average()
    check_hyperbolic_average_and_full_tightening()
    check_output_actions_do_not_help()
    check_biased_label_retention_cost()
    check_fv_and_denominator_ledger()
    print("output signatures leave B^*B unchanged")
    print("Walsh+cyclic family size <2r(r+1), Gram=diag(1,(t^2+||L||^2/r)I_r)")
    print("balanced hyperbolic average retains only ||L||^2 and remains rank-conditioned")
    print("full coordinate averaging is tight but mixes weights and keeps only trace/radius")
    print("distinguished label channel survives with strength 1/(family+1)")
    print("normalized average or integral synthesis pays denominator=family; F/V return unchanged")
    print("T4_WALSH_FRAME_AVERAGING_TERMINAL=PASS")


if __name__ == "__main__":
    main()
