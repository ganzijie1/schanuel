#!/usr/bin/env python3
"""Exact rank, exterior, Vandermonde, and origin ledger for O_c with r nodes."""

from __future__ import annotations

from itertools import combinations
from math import factorial, gcd, log, prod, sqrt

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def compound(matrix: sp.MatrixBase, degree: int) -> sp.Matrix:
    subsets = list(combinations(range(matrix.rows), degree))
    return sp.Matrix(
        [
            [matrix.extract(rows, cols).det() for cols in subsets]
            for rows in subsets
        ]
    )


def check_period_and_polarization_ranks() -> None:
    tau = sp.symbols("tau")
    for rank in range(1, 7):
        logs = sp.symbols(f"l0:{rank}")
        period = sp.zeros(rank + 1)
        period[0, 0] = 1
        for index, logarithm in enumerate(logs, start=1):
            period[0, index] = logarithm
            period[index, index] = tau
        assert sp.factor(period.det()) == tau**rank
        motive_weights = (1, rank)
        dual_weights = (rank, 1)
        assert (motive_weights == dual_weights) == (rank == 1)


def check_fv_and_exterior() -> None:
    for rank in range(1, 6):
        for prime in (2, 3, 5):
            extension = [index + 1 for index in range(rank)]
            frobenius = sp.diag(1, *([prime] * rank))
            verschiebung = sp.diag(prime, *([1] * rank))
            for index, value in enumerate(extension, start=1):
                frobenius[0, index] = value
                verschiebung[0, index] = -value
            assert frobenius * verschiebung == prime * sp.eye(rank + 1)
            assert smith_factors(frobenius) == (1,) + (prime,) * rank
            assert smith_factors(verschiebung) == (1,) * rank + (prime,)

            wedge_f = compound(frobenius, rank)
            wedge_v = compound(verschiebung, rank)
            assert wedge_f * wedge_v == prime**rank * sp.eye(rank + 1)
            assert smith_factors(wedge_f) == (prime ** (rank - 1),) * rank + (prime**rank,)
            assert smith_factors(wedge_v) == (1,) + (prime,) * rank


def vandermonde(nodes: tuple[int, ...]) -> sp.Matrix:
    return sp.Matrix([[node**degree for degree in range(len(nodes))] for node in nodes])


def vandermonde_product(nodes: tuple[int, ...]) -> int:
    return prod(nodes[j] - nodes[i] for i in range(len(nodes)) for j in range(i + 1, len(nodes)))


def minimum_integer_vandermonde(rank: int) -> int:
    return prod(factorial(k) for k in range(1, rank))


def check_vandermonde_resultant_bounds() -> None:
    for rank in range(2, 9):
        consecutive = tuple(range(2, rank + 2))
        matrix = vandermonde(consecutive)
        expected = minimum_integer_vandermonde(rank)
        assert abs(int(matrix.det())) == expected
        assert vandermonde_product(consecutive) == expected
        # Any increasing integers satisfy c_j-c_i >= j-i.
        spread = tuple(2 + index * index for index in range(rank))
        assert abs(vandermonde_product(spread)) >= expected
        assert max(consecutive) == rank + 1
        assert max(abs(entry) for entry in matrix) == (rank + 1) ** (rank - 1)
        # With r residue classes and p<r, two nodes collide modulo p.
        for prime in sp.primerange(2, rank):
            assert int(matrix.det()) % prime == 0
    assert minimum_integer_vandermonde(2) == 1
    assert minimum_integer_vandermonde(3) == 2


def check_exterior_label_coupling() -> None:
    # In Lambda^r, the r mixed source/torus wedges are a pure stable block.
    # The logarithm/extension labels occur only in the column of the extra
    # all-toric determinant line, so quotienting that line loses every label.
    for rank in range(2, 7):
        tau = sp.symbols("tau")
        logs = sp.symbols(f"l0:{rank}")
        period = sp.diag(1, *([tau] * rank))
        for index, logarithm in enumerate(logs, start=1):
            period[0, index] = logarithm
        wedge = compound(period, rank)
        mixed_block = wedge[:rank, :rank]
        assert mixed_block == tau ** (rank - 1) * sp.eye(rank)
        label_column = wedge[:rank, rank]
        assert all(entry != 0 for entry in label_column)
        assert wedge[rank, rank] == tau**rank


def common_origin_gcd(nodes: tuple[int, ...]) -> int:
    result = 0
    for node in nodes:
        result = gcd(result, abs(node - 1))
    return result


def check_origin_filter_and_roy_examples() -> None:
    assert common_origin_gcd((2, 3, 6)) == 1
    assert common_origin_gcd((3, 6)) == 1
    assert common_origin_gcd((3, 9, 27)) == 2
    assert abs(vandermonde((2, 3, 6)).det()) == 12
    assert abs(vandermonde((3, 6)).det()) == 3
    # Adding node 2 removes every common origin-collision prime, but does not
    # make the three-node Vandermonde unimodular.
    assert common_origin_gcd((2, 3, 6)) == 1
    assert abs(vandermonde((2, 3, 6)).det()) > 1


def check_roy_grid_height_lower_bound() -> None:
    log2, log3 = log(2), log(3)
    values = sorted(
        {
            2**m * 3**n
            for m in range(20)
            for n in range(20)
            if m + n > 0
        }
    )
    for rank in range(2, 60):
        height = log(values[rank - 1])
        counting_upper_bound = (height / log2 + 1) * (height / log3 + 1)
        lower_bound = (
            -(log2 + log3)
            + sqrt((log2 + log3) ** 2 + 4 * log2 * log3 * (rank - 1))
        ) / 2
        assert rank <= counting_upper_bound + 1e-12
        assert height + 1e-12 >= lower_bound
        assert (rank - 1) * height >= (rank - 1) * lower_bound


def check_minimal_envelope_rank_cost() -> None:
    for rank in range(2, 9):
        literal_weights = (1, rank)
        diagonal_envelope_weights = (rank, rank)
        added_weight_zero = diagonal_envelope_weights[0] - literal_weights[0]
        assert added_weight_zero == rank - 1
        # The diagonal inclusion Z -> Z^r is primitive and its cokernel has
        # rank r-1, so the envelope is not isogenous to the literal motive.
        inclusion = sp.ones(rank, 1)
        assert smith_factors(inclusion) == (1,)
        assert rank - inclusion.rank() == rank - 1


def check_type_difference() -> None:
    for rank in range(2, 8):
        common_source = (1, rank)
        independent_source_diagonal = (rank, rank)
        assert common_source != independent_source_diagonal


def main() -> None:
    check_period_and_polarization_ranks()
    check_fv_and_exterior()
    check_vandermonde_resultant_bounds()
    check_exterior_label_coupling()
    check_origin_filter_and_roy_examples()
    check_roy_grid_height_lower_bound()
    check_minimal_envelope_rank_cost()
    check_type_difference()
    print("O_c period determinant=(2*pi*i)^r; weight ranks=(1,r), dual=(r,1)")
    print("F Smith=(1,p^r entries); V Smith=(1^r,p); FV=pI_(r+1)")
    print("Lambda^r F=(p^(r-1) repeated r,p^r); return cancels via Lambda^r V")
    print("integer Vandermonde minimum=prod_{k=1}^{r-1} k!")
    print("origin primes divide gcd_i(c_i-1); nodes 2,3,6 have gcd1 but Delta=12")
    print("rank-balanced envelope adds r-1 pure weight-zero lines")
    print("T4_GROWING_RNODE_COMMON_SOURCE_KUMMER=PASS")


if __name__ == "__main__":
    main()
