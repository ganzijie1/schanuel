"""Screen rational ansatzes for the three kernel Sylvester splittings.

For each extension block solve

    C4(e) X(e) - X(e-2) Ci(e) = Ei(e)

with X=P/q and polynomial P of bounded degree.  Overdetermined evaluation
modulo a prime gives rigorous nonexistence certificates for inconsistent
ansatzes.  A consistent modular candidate is only a filter and must still be
reconstructed and verified over Q(e).
"""

from __future__ import annotations

import argparse

import sympy as sp

from t2_defect_exterior_module import IncrementalRank, PRIME, residue
from t2_kernel_invariant_flag import constant_flag_basis
from t2_weighted_kernel_block import polynomial_kernel_solution


def common_denominator(matrix):
    result = sp.Integer(1)
    for value in matrix:
        result = sp.lcm(result, sp.denom(sp.cancel(value)))
    return sp.factor(result)


def matrix_residue(matrix, variable, value):
    return [[residue(matrix[i, j].subs(variable, value))
             for j in range(matrix.cols)] for i in range(matrix.rows)]


def scalar_residue(polynomial, variable, value):
    return residue(polynomial.subs(variable, value))


def ansatz_consistent(degree, sample_data):
    unknowns = 4 * (degree + 1)
    coefficient_rank = IncrementalRank(unknowns)
    augmented_rank = IncrementalRank(unknowns + 1)
    used = 0
    for value, left, right, target, q, q_previous in sample_data:
        inverse_q = pow(q, -1, PRIME)
        inverse_previous = pow(q_previous, -1, PRIME)
        powers = [pow(value, power, PRIME) for power in range(degree + 1)]
        previous_powers = [
            pow(value - 2, power, PRIME) for power in range(degree + 1)
        ]
        for row in range(2):
            for column in range(2):
                equation = [0] * unknowns
                for source_row in range(2):
                    for power in range(degree + 1):
                        index = (source_row * 2 + column) * (degree + 1) + power
                        equation[index] = (
                            equation[index]
                            + left[row][source_row] * powers[power] * inverse_q
                        ) % PRIME
                for source_column in range(2):
                    for power in range(degree + 1):
                        index = (row * 2 + source_column) * (degree + 1) + power
                        equation[index] = (
                            equation[index]
                            - previous_powers[power] * inverse_previous
                            * right[source_column][column]
                        ) % PRIME
                coefficient_rank.add(equation)
                augmented_rank.add(equation + [target[row][column]])
        used += 1
    return {
        "degree": degree,
        "unknowns": unknowns,
        "sample_points": used,
        "coefficient_rank": coefficient_rank.rank,
        "augmented_rank": augmented_rank.rank,
        "consistent_mod_prime": coefficient_rank.rank == augmented_rank.rank,
        "solution_dimension_if_consistent": unknowns - coefficient_rank.rank,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=12)
    args = parser.parse_args()
    variable, _, _, numerator, denominator = polynomial_kernel_solution()
    basis = constant_flag_basis()
    transformed = (basis.inv() * numerator * basis / denominator).applyfunc(
        sp.factor
    )
    blocks = [transformed[2*i:2*i+2, 2*i:2*i+2] for i in range(4)]
    extensions = [transformed[:2, 2*i:2*i+2] for i in range(1, 4)]
    q4 = common_denominator(blocks[0])
    results = []
    for index, (block, extension) in enumerate(zip(blocks[1:], extensions), 1):
        qi = common_denominator(block)
        candidates = {
            "one": sp.Integer(1),
            "q4": q4,
            "qi": qi,
            "q4_qi": sp.factor(q4 * qi),
            "q4_shifted": sp.factor(q4.subs(variable, variable + 2)),
            "qi_shifted": sp.factor(qi.subs(variable, variable + 2)),
            "all_poles": sp.factor(
                q4 * qi * q4.subs(variable, variable + 2)
                * qi.subs(variable, variable + 2)
            ),
        }
        block_results = []
        base_samples = []
        for value in range(6, 42):
            try:
                base_samples.append((
                    value,
                    matrix_residue(blocks[0], variable, value),
                    matrix_residue(block, variable, value),
                    matrix_residue(extension, variable, value),
                ))
            except ZeroDivisionError:
                continue
        for name, candidate in candidates.items():
            sample_data = []
            for value, left, right, target in base_samples:
                q = scalar_residue(candidate, variable, value)
                q_previous = scalar_residue(candidate, variable, value - 2)
                if q and q_previous:
                    sample_data.append(
                        (value, left, right, target, q, q_previous)
                    )
            first_consistent = None
            audits = []
            for degree in range(args.max_degree + 1):
                audit = ansatz_consistent(degree, sample_data)
                audits.append(audit)
                if audit["consistent_mod_prime"]:
                    first_consistent = degree
                    break
            block_results.append({
                "denominator_name": name,
                "denominator": candidate,
                "first_consistent_degree": first_consistent,
                "audits": audits,
            })
        results.append({
            "extension_block": index,
            "extension_generic_rank": extension.rank(),
            "q4": q4,
            "qi": qi,
            "denominator_searches": block_results,
        })
    print({
        "prime": PRIME,
        "max_degree": args.max_degree,
        "results": results,
        "warning": "modular consistency requires exact reconstruction",
    })


if __name__ == "__main__":
    main()
