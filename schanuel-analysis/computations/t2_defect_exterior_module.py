"""Modular dimension scan for the transported defect four-covectors.

The scalar defect certificate is a pairing in exterior degree four.  Rather
than construct a 210 x 210 compound matrix, this script transports its 4 x 10
row representative through the actual regular solves and computes the 210
Plucker coordinates only at sampled stages.  The resulting ranks measure the
smallest constant linear space containing the sampled nonautonomous orbit.
They are obstruction/evidence, not an all-parameter recurrence theorem.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import combinations

import sympy as sp

from t2_defect_quotient_minor import (
    QUOTIENT,
    missing_coordinate_constraints,
    regular_solution,
)
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


PRIME = 1_000_003
FOUR_SUBSETS = list(combinations(range(10), 4))


def residue(value, prime=PRIME):
    numerator = int(sp.numer(value)) % prime
    denominator = int(sp.denom(value)) % prime
    if denominator == 0:
        raise ZeroDivisionError("denominator vanishes modulo the scan prime")
    return numerator * pow(denominator, -1, prime) % prime


def modular_matrix(matrix, prime=PRIME):
    return [[residue(matrix[i, j], prime) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def multiply(left, right, prime=PRIME):
    return [[
        sum(left[i][k] * right[k][j] for k in range(len(right))) % prime
        for j in range(len(right[0]))
    ] for i in range(len(left))]


def determinant4(matrix, columns, prime=PRIME):
    work = [[matrix[i][j] % prime for j in columns] for i in range(4)]
    result = 1
    for column in range(4):
        pivot = next((r for r in range(column, 4) if work[r][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result = result * value % prime
        inverse = pow(value, -1, prime)
        for row in range(column + 1, 4):
            scale = work[row][column] * inverse % prime
            for j in range(column, 4):
                work[row][j] = (work[row][j] - scale * work[column][j]) % prime
    return result % prime


def plucker4(matrix):
    return [determinant4(matrix, columns) for columns in FOUR_SUBSETS]


class IncrementalRank:
    def __init__(self, dimension, prime=PRIME):
        self.dimension = dimension
        self.prime = prime
        self.pivots = {}

    @property
    def rank(self):
        return len(self.pivots)

    def add(self, vector):
        row = [entry % self.prime for entry in vector]
        for pivot in sorted(self.pivots):
            if row[pivot]:
                scale = row[pivot]
                basis = self.pivots[pivot]
                row = [
                    (left - scale * right) % self.prime
                    for left, right in zip(row, basis)
                ]
        pivot = next((i for i, entry in enumerate(row) if entry), None)
        if pivot is None:
            return False
        inverse = pow(row[pivot], -1, self.prime)
        row = [(entry * inverse) % self.prime for entry in row]
        # Maintain reduced pivots so later scans are deterministic.
        for old_pivot, basis in list(self.pivots.items()):
            if basis[pivot]:
                scale = basis[pivot]
                self.pivots[old_pivot] = [
                    (left - scale * right) % self.prime
                    for left, right in zip(basis, row)
                ]
        self.pivots[pivot] = row
        return True


@lru_cache(maxsize=None)
def modular_regular_outgoing(color, left_mode):
    return modular_matrix(regular_solution(color, left_mode)[:10, :])


def initial_covector(B, recovered=False):
    constraints, defect_outgoing = missing_coordinate_constraints(B)
    color = (B + 1) // 2
    if recovered:
        assert B % 2 == 0
        gauge = diagonal_powers(sp.Integer(color + 1), UPPER_COL_J)
        quotient_rows = QUOTIENT * gauge * defect_outgoing
    else:
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        quotient_rows = QUOTIENT * gauge
    return modular_matrix(constraints.col_join(quotient_rows))


def backward_orbit(B, recovered=False):
    """Return defect-to-top Plucker samples, including both endpoints."""
    color = (B + 1) // 2
    covector = initial_covector(B, recovered)
    result = [(color, plucker4(covector))]
    for current in range(color - 1, 1, -1):
        left_mode = 2 * (B - current)
        covector = multiply(
            covector, modular_regular_outgoing(current, left_mode)
        )
        result.append((current, plucker4(covector)))
    return result


def polynomial_vector_recurrence_scan(parameters, vectors, max_order=3,
                                      max_degree=3):
    """Find finite-window polynomial-coefficient vector recurrences."""
    results = []
    for order in range(1, max_order + 1):
        for degree in range(max_degree + 1):
            unknowns = (order + 1) * (degree + 1)
            equations = IncrementalRank(unknowns)
            for start in range(len(vectors) - order):
                parameter = parameters[start] % PRIME
                powers = [pow(parameter, k, PRIME) for k in range(degree + 1)]
                for coordinate in range(len(FOUR_SUBSETS)):
                    row = []
                    for shift in range(order + 1):
                        value = vectors[start + shift][coordinate]
                        row.extend(value * power % PRIME for power in powers)
                    equations.add(row)
            results.append({
                "order": order,
                "coefficient_degree": degree,
                "unknown_coefficients": unknowns,
                "equation_rank": equations.rank,
                "nonzero_recurrence_exists": equations.rank < unknowns,
            })
    return results


def scan_branch(values, recovered=False):
    all_orbits = IncrementalRank(len(FOUR_SUBSETS))
    top_endpoints = IncrementalRank(len(FOUR_SUBSETS))
    top_vectors = []
    records = []
    for B in values:
        orbit = backward_orbit(B, recovered)
        path_rank = IncrementalRank(len(FOUR_SUBSETS))
        new_global = 0
        for _, vector in orbit:
            path_rank.add(vector)
            new_global += int(all_orbits.add(vector))
        top_endpoints.add(orbit[-1][1])
        top_vectors.append(orbit[-1][1])
        records.append({
            "B": B,
            "orbit_length": len(orbit),
            "individual_orbit_rank": path_rank.rank,
            "new_aggregate_directions": new_global,
            "aggregate_orbit_rank": all_orbits.rank,
            "top_endpoint_span_rank": top_endpoints.rank,
        })
    return {
        "recovered": recovered,
        "ambient_exterior_dimension": len(FOUR_SUBSETS),
        "aggregate_orbit_rank": all_orbits.rank,
        "top_endpoint_span_rank": top_endpoints.rank,
        "polynomial_vector_recurrence_scan":
            polynomial_vector_recurrence_scan(values, top_vectors),
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=20)
    args = parser.parse_args()
    odd = list(range(5, args.max_B + 1, 2))
    even = list(range(6, args.max_B + 1, 2))
    print({"branch": "odd_immediate", **scan_branch(odd)}, flush=True)
    print({"branch": "even_immediate", **scan_branch(even)}, flush=True)
    print({
        "branch": "even_recovered",
        **scan_branch(even, recovered=True),
    }, flush=True)


if __name__ == "__main__":
    main()
