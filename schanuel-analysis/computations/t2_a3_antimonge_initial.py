"""Q-adic initial determinant of the fixed A=3 six-row endpoint minor.

Every raw-mode entry is a scalar times Q^(color*mode).  Integer Hungarian
potentials expose all tight edges at the minimum transport cost.  The
determinant of the tight scalar matrix is the coefficient of the lowest
Q-power.  This is a bounded structural audit, not a uniform proof.
"""

import argparse
from collections import deque
from math import comb, factorial

from flint import nmod_mat


PRIME = 1_000_003
INFINITY = 10**12


def bulk_coefficient(color, shift, source_degree, output_degree):
    delta = output_degree - source_degree
    if 0 <= delta <= shift:
        return comb(shift, delta) * (-color) ** (shift - delta)
    return 0


def finite_coefficient(color, shift, source_degree, output_degree):
    result = 0
    for degree in range(source_degree + 1):
        if degree + shift <= 3 and output_degree <= degree + shift:
            result += (
                comb(source_degree, degree)
                * color ** (source_degree - degree)
                * comb(degree + shift, output_degree)
                * (-color) ** (degree + shift - output_degree)
            )
    return result


def raw_minor(B, modulus=PRIME):
    c = B + 1
    omitted = {
        (2, 0, 0),
        (3, 0, 0), (3, 0, 1),
        (4, 0, 0), (4, 0, 1), (4, 0, 2),
    }
    rows = [
        (u_degree, color, jet)
        for u_degree in range(5)
        for color in range(c)
        for jet in range(4)
        if (u_degree, color, jet) not in omitted
    ]
    bulk = [
        (False, mode, multiplier, jet)
        for mode in range(2 * c)
        for multiplier in range(2)
        for jet in range(4)
    ]
    endpoint_modes = list(range(1, B)) + list(range(c, 2 * B + 1))
    endpoint = [
        (True, mode, multiplier, 3)
        for mode in endpoint_modes
        for multiplier in range(2)
    ]
    columns = bulk + endpoint
    assert len(rows) == len(columns)

    size = len(rows)
    coefficients = [[0] * size for _ in range(size)]
    costs = [[INFINITY] * size for _ in range(size)]
    for i, (u_degree, color, output_jet) in enumerate(rows):
        for j, (is_endpoint, mode, multiplier, source_jet) in enumerate(columns):
            shift = u_degree - multiplier
            if not 0 <= shift <= 3:
                continue
            coefficient = bulk_coefficient(
                color, shift, source_jet, output_jet
            )
            if is_endpoint:
                coefficient = (
                    finite_coefficient(color, shift, source_jet, output_jet)
                    - coefficient
                )
            coefficient *= mode**shift
            coefficient %= modulus
            coefficient *= pow(factorial(shift), -1, modulus)
            coefficient %= modulus
            if coefficient:
                coefficients[i][j] = coefficient
                costs[i][j] = color * mode
    return rows, columns, coefficients, costs


def hungarian(costs):
    """Minimum assignment and dual potentials for a square integer matrix."""
    n = len(costs)
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for row in range(1, n + 1):
        p[0] = row
        minimum = [INFINITY] * (n + 1)
        used = [False] * (n + 1)
        column0 = 0
        while True:
            used[column0] = True
            row0 = p[column0]
            delta = INFINITY
            column1 = 0
            for column in range(1, n + 1):
                if used[column]:
                    continue
                current = costs[row0 - 1][column - 1] - u[row0] - v[column]
                if current < minimum[column]:
                    minimum[column] = current
                    way[column] = column0
                if minimum[column] < delta:
                    delta = minimum[column]
                    column1 = column
            if delta >= INFINITY // 2:
                raise ArithmeticError("support has no perfect matching")
            for column in range(n + 1):
                if used[column]:
                    u[p[column]] += delta
                    v[column] -= delta
                else:
                    minimum[column] -= delta
            column0 = column1
            if p[column0] == 0:
                break
        while True:
            column1 = way[column0]
            p[column0] = p[column1]
            column0 = column1
            if column0 == 0:
                break
    assignment = [-1] * n
    for column in range(1, n + 1):
        assignment[p[column] - 1] = column - 1
    value = sum(costs[row][column] for row, column in enumerate(assignment))
    return value, assignment, u[1:], v[1:]


def tight_components(tight):
    rows = len(tight)
    columns = len(tight[0])
    adjacency = [[] for _ in range(rows + columns)]
    for i in range(rows):
        for j in range(columns):
            if tight[i][j]:
                adjacency[i].append(rows + j)
                adjacency[rows + j].append(i)
    seen = [False] * (rows + columns)
    profiles = []
    for start in range(rows + columns):
        if seen[start] or not adjacency[start]:
            continue
        queue = deque([start])
        seen[start] = True
        row_count = 0
        column_count = 0
        while queue:
            vertex = queue.popleft()
            if vertex < rows:
                row_count += 1
            else:
                column_count += 1
            for neighbor in adjacency[vertex]:
                if not seen[neighbor]:
                    seen[neighbor] = True
                    queue.append(neighbor)
        profiles.append((row_count, column_count))
    return sorted(profiles)


def audit(B, modulus=PRIME):
    _, _, coefficients, costs = raw_minor(B, modulus)
    valuation, assignment, row_potential, column_potential = hungarian(costs)
    size = len(costs)
    tight = [[False] * size for _ in range(size)]
    initial = [[0] * size for _ in range(size)]
    for row in range(size):
        for column in range(size):
            if (
                costs[row][column] < INFINITY
                and costs[row][column]
                == row_potential[row] + column_potential[column]
            ):
                tight[row][column] = True
                initial[row][column] = coefficients[row][column]
    initial_matrix = nmod_mat(initial, modulus)
    initial_rank = initial_matrix.rank()
    determinant = int(initial_matrix.det()) if initial_rank == size else 0
    assigned_tight = all(tight[row][column]
                         for row, column in enumerate(assignment))
    result = {
        "A": 3,
        "B": B,
        "size": size,
        "minimum_Q_exponent": valuation,
        "tight_edges": sum(sum(row) for row in tight),
        "tight_component_profiles": tight_components(tight),
        "assigned_edges_tight": assigned_tight,
        "initial_rank": initial_rank,
        "initial_coefficient_mod_p": determinant,
        "initial_coefficient_nonzero": determinant != 0,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=6)
    parser.add_argument("--modulus", type=int, default=PRIME)
    args = parser.parse_args()
    for B in range(2, args.max_b + 1):
        audit(B, args.modulus)
