#!/usr/bin/env python3
"""Smith-valuation profile of the cutoff-two tanh amplitude pencil."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_N = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_N)


def amplitude_components(L: int, prime: int, cutoff: int = 2):
    """Return A_h with M(lambda)=sum_h lambda^h A_h modulo prime."""
    rows, _data = _N.selected_rows(L)
    cols = _N.columns(L)
    maximum = max(q for q, _n in rows)
    coefficients = _N.tanh_power_coefficients(2 * L, maximum, prime)
    matrices = [nmod_mat(len(rows), len(cols), prime) for _ in range(cutoff + 1)]
    for column, (e, r, k, ell) in enumerate(cols):
        units = _N.unit_coefficients(e, r)
        for h in range(min(cutoff, len(units) - 1) + 1):
            unit = units[h] % prime
            if not unit:
                continue
            for row, (q, n) in enumerate(rows):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                value = unit * coefficients[u][k] * coefficients[v][ell]
                if value % prime:
                    matrices[h][row, column] = value % prime
    return matrices


def toeplitz_truncation(components, order: int, prime: int):
    """Matrix of M(lambda) on (F[lambda]/lambda^order)^N."""
    nrows = components[0].nrows()
    ncols = components[0].ncols()
    result = nmod_mat(order * nrows, order * ncols, prime)
    for block_row in range(order):
        for block_col in range(block_row + 1):
            degree = block_row - block_col
            if degree >= len(components):
                continue
            block = components[degree]
            for i in range(nrows):
                for j in range(ncols):
                    value = block[i, j]
                    if value:
                        result[block_row * nrows + i, block_col * ncols + j] = value
    return result


def leading_columns(matrix, count: int, prime: int):
    result = nmod_mat(matrix.nrows(), count, prime)
    for i in range(matrix.nrows()):
        for j in range(count):
            value = matrix[i, j]
            if value:
                result[i, j] = value
    return result


def submatrix(matrix, rows, columns, prime: int):
    result = nmod_mat(len(rows), len(columns), prime)
    for i, source_i in enumerate(rows):
        for j, source_j in enumerate(columns):
            value = matrix[source_i, source_j]
            if value:
                result[i, j] = value
    return result


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        for j in range(reduced.ncols()):
            if reduced[i, j]:
                pivots.append(j)
                break
    assert len(pivots) == rank
    return pivots


def consistent_particular_solver(a0, prime: int):
    """Return a solver for consistent a0*x=b with free variables zero."""
    columns = pivot_columns(a0)
    rows = pivot_columns(a0.transpose())
    square = submatrix(a0, rows, columns, prime)
    assert square.nrows() == square.ncols() == len(columns)

    def solve(rhs):
        rhs_rows = submatrix(rhs, rows, range(rhs.ncols()), prime)
        pivot_solution = square.solve(rhs_rows)
        solution = nmod_mat(a0.ncols(), rhs.ncols(), prime)
        for i, target_i in enumerate(columns):
            for j in range(rhs.ncols()):
                value = pivot_solution[i, j]
                if value:
                    solution[target_i, j] = value
        assert a0 * solution == rhs
        return solution

    return solve


def first_obstruction(components, prime: int):
    """Return ker(A0)->coker(A0) obstruction data for A1."""
    right_full, right_nullity = components[0].nullspace()
    left_full, left_nullity = components[0].transpose().nullspace()
    assert right_nullity == left_nullity
    right = leading_columns(right_full, right_nullity, prime)
    left = leading_columns(left_full, left_nullity, prime)
    obstruction = left.transpose() * components[1] * right
    rank = obstruction.rank()
    return {
        "leading_nullity": right_nullity,
        "first_obstruction_rank": rank,
        "smith_exponents_at_least_2": right_nullity - rank,
    }


def lifting_tail_count(components, prime: int, chain_order: int):
    """Number of Smith exponents at least chain_order+1."""
    assert chain_order >= 1
    a0 = components[0]
    left_full, leading_nullity = a0.transpose().nullspace()
    left = leading_columns(left_full, leading_nullity, prime)
    toeplitz = toeplitz_truncation(components, chain_order, prime)
    chains_full, chain_nullity = toeplitz.nullspace()
    chains = leading_columns(chains_full, chain_nullity, prime)
    n = a0.ncols()
    obstruction = nmod_mat(leading_nullity, chain_nullity, prime)
    # The next coefficient is A1*x_(s-1)+A2*x_(s-2).
    for chain in range(chain_nullity):
        forcing = nmod_mat(n, 1, prime)
        for degree in range(1, min(len(components), chain_order + 1)):
            block = chain_order - degree
            vector = nmod_mat(n, 1, prime)
            for i in range(n):
                value = chains[block * n + i, chain]
                if value:
                    vector[i, 0] = value
            forcing += components[degree] * vector
        projected = left.transpose() * forcing
        for i in range(leading_nullity):
            value = projected[i, 0]
            if value:
                obstruction[i, chain] = value
    rank = obstruction.rank()
    return {
        "chain_order": chain_order,
        "chain_nullity": chain_nullity,
        "lifting_obstruction_rank": rank,
        "smith_exponents_at_least_next": leading_nullity - rank,
    }


def recursive_smith_tails(components, prime: int, maximum_order: int):
    """Lift formal kernel chains without forming large block Toeplitz matrices."""
    a0 = components[0]
    n = a0.ncols()
    right_full, d0 = a0.nullspace()
    left_full, left_nullity = a0.transpose().nullspace()
    assert d0 == left_nullity
    right = leading_columns(right_full, d0, prime)
    left = leading_columns(left_full, d0, prime)
    solve_particular = consistent_particular_solver(a0, prime)

    # K_s stores a basis of solutions modulo lambda^s in stacked blocks.
    chains = right
    tails = [d0]
    nullities = [d0]
    obstruction_ranks = []
    for order in range(1, maximum_order):
        chain_count = chains.ncols()
        forcing = nmod_mat(n, chain_count, prime)
        for degree in range(1, min(len(components), order + 1)):
            block = order - degree
            vectors = submatrix(
                chains,
                range(block * n, (block + 1) * n),
                range(chain_count),
                prime,
            )
            forcing += components[degree] * vectors
        obstruction = left.transpose() * forcing
        kernel_full, liftable_count = obstruction.nullspace()
        liftable = leading_columns(kernel_full, liftable_count, prime)
        obstruction_rank = obstruction.rank()
        tail = d0 - obstruction_rank
        obstruction_ranks.append(obstruction_rank)
        tails.append(tail)

        old_blocks = chains * liftable
        lifted_forcing = forcing * liftable
        negative_forcing = nmod_mat(n, liftable_count, prime)
        for i in range(n):
            for j in range(liftable_count):
                value = lifted_forcing[i, j]
                if value:
                    negative_forcing[i, j] = (-int(value)) % prime
        particular = solve_particular(negative_forcing)
        following = nmod_mat((order + 1) * n, liftable_count + d0, prime)
        for i in range(order * n):
            for j in range(liftable_count):
                value = old_blocks[i, j]
                if value:
                    following[i, j] = value
        for i in range(n):
            for j in range(liftable_count):
                value = particular[i, j]
                if value:
                    following[order * n + i, j] = value
            for j in range(d0):
                value = right[i, j]
                if value:
                    following[order * n + i, liftable_count + j] = value
        chains = following
        nullities.append(chains.ncols())
        if tail == 0:
            break
    return {
        "recursive_nullities": nullities,
        "recursive_smith_tail_counts": tails,
        "recursive_obstruction_ranks": obstruction_ranks,
        "recursive_determinant_valuation": sum(tails)
        if tails[-1] == 0
        else None,
    }


def parity_state_profile(L: int, components, prime: int):
    rows, _data = _N.selected_rows(L)
    cols = _N.columns(L)
    row_states = {
        state: [i for i, (q, n) in enumerate(rows) if (q % 2, n % 2) == state]
        for state in ((0, 0), (0, 1), (1, 0), (1, 1))
    }
    column_states = {}
    for state in ((0, 0), (0, 1), (1, 0), (1, 1)):
        indices = []
        for i, (e, r, k, ell) in enumerate(cols):
            w = r + k + ell
            m = e + k - ell
            if (w % 2, m % 2) == state:
                indices.append(i)
        column_states[state] = indices

    blocks = []
    for column_state in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for degree, matrix in enumerate(components):
            row_state = (column_state[0] ^ (degree % 2), column_state[1])
            block = submatrix(
                matrix,
                row_states[row_state],
                column_states[column_state],
                prime,
            )
            blocks.append(
                {
                    "degree": degree,
                    "column_state": column_state,
                    "row_state": row_state,
                    "rows": block.nrows(),
                    "columns": block.ncols(),
                    "rank": block.rank(),
                }
            )
    return {
        "row_state_sizes": {str(key): len(value) for key, value in row_states.items()},
        "column_state_sizes": {
            str(key): len(value) for key, value in column_states.items()
        },
        "parity_blocks": blocks,
    }


def parity_sector_components(L: int, components, prime: int, parity: int):
    rows, _data = _N.selected_rows(L)
    cols = _N.columns(L)
    row_indices = [i for i, (_q, n) in enumerate(rows) if n % 2 == parity]
    column_indices = []
    for i, (e, _r, k, ell) in enumerate(cols):
        if (e + k - ell) % 2 == parity:
            column_indices.append(i)
    assert len(row_indices) == len(column_indices)
    return [
        submatrix(matrix, row_indices, column_indices, prime)
        for matrix in components
    ]


def sector_smith_profiles(L: int, components, prime: int, maximum_order: int):
    result = {}
    for parity in (0, 1):
        sector = parity_sector_components(L, components, prime, parity)
        result[str(parity)] = {
            "size": sector[0].nrows(),
            **recursive_smith_tails(sector, prime, maximum_order),
        }
    return {"angular_parity_smith_profiles": result}


def profile(
    L: int,
    prime: int,
    maximum_order: int,
    obstruction_only: bool = False,
    lift_order: int | None = None,
    recursive_orders: int | None = None,
    state_profile: bool = False,
    sector_recursive_orders: int | None = None,
):
    components = amplitude_components(L, prime)
    size = components[0].nrows()
    assert size == components[0].ncols()
    obstruction = first_obstruction(components, prime)
    if obstruction_only:
        result = {
            "L": L,
            "size": size,
            "component_ranks": [matrix.rank() for matrix in components],
            **obstruction,
            "prime": prime,
        }
        if lift_order is not None:
            result.update(lifting_tail_count(components, prime, lift_order))
        if recursive_orders is not None:
            result.update(recursive_smith_tails(components, prime, recursive_orders))
        if state_profile:
            result.update(parity_state_profile(L, components, prime))
        if sector_recursive_orders is not None:
            result.update(
                sector_smith_profiles(L, components, prime, sector_recursive_orders)
            )
        return result
    nullities = []
    increments = []
    previous = 0
    for order in range(1, maximum_order + 1):
        matrix = toeplitz_truncation(components, order, prime)
        nullity = order * size - matrix.rank()
        nullities.append(nullity)
        increments.append(nullity - previous)
        previous = nullity
        if len(increments) >= 2 and increments[-1] == increments[-2] == 0:
            break
    return {
        "L": L,
        "size": size,
        "component_ranks": [matrix.rank() for matrix in components],
        "truncated_nullities": nullities,
        "smith_tail_counts": increments,
        "determinant_lambda_valuation": nullities[-1]
        if increments and increments[-1] == 0
        else None,
        "prime": prime,
        **obstruction,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--maximum-order", type=int, default=8)
    parser.add_argument("--obstruction-only", action="store_true")
    parser.add_argument("--lift-order", type=int)
    parser.add_argument("--recursive-orders", type=int)
    parser.add_argument("--state-profile", action="store_true")
    parser.add_argument("--sector-recursive-orders", type=int)
    args = parser.parse_args()
    for degree in args.degrees:
        print(
            profile(
                degree,
                args.prime,
                args.maximum_order,
                obstruction_only=args.obstruction_only,
                lift_order=args.lift_order,
                recursive_orders=args.recursive_orders,
                state_profile=args.state_profile,
                sector_recursive_orders=args.sector_recursive_orders,
            ),
            flush=True,
        )
