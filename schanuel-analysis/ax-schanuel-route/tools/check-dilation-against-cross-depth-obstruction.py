#!/usr/bin/env python3
"""Project Hermite-dilation boundary defects onto Note 1071's obstruction shell.

The computation is done in raw exponential t-coordinates.  On every Ferrers
fibre used here the Newton/T-coordinate change is unitriangular, hence all
reported row spaces and rank increments agree with the coordinates of 1071.

For lambda=2 the honest source operator is especially sparse:

    C[j,v] = [z^j] ((1+z)^2-1)^v
           = binom(v,j-v) 2^(2v-j),       v <= j <= 2v.

The factor 2^(a-u) is included on the (u,a,r)-block.  If A is a row space
containing a row x, then the dilation residue 2^(d-q)x-xC has the same class
as -xC modulo A.  Consequently rank([A;XC])-rank(A) is the canonical defect
rank, with no choice of a quotient complement.
"""

from functools import lru_cache
from math import comb
import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


DEFAULT_PRIMES = (1_000_003, 1_000_033)


def load_ledger():
    path = Path(__file__).with_name("check-cross-depth-lift-ledger.py")
    spec = importlib.util.spec_from_file_location("cross_depth_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEDGER = load_ledger()


def row_basis(rows, prime):
    if not rows:
        return []
    matrix = nmod_mat(rows, prime)
    indices = LEDGER.pivot_columns(matrix.transpose())
    return [rows[i] for i in indices]


def rank_increment(base, extra, prime):
    base_rank = nmod_mat(base, prime).rank() if base else 0
    return nmod_mat(base + extra, prime).rank() - base_rank


def transform_row(row, types, blocks, prime, dilation=2):
    """Return row*C_lambda^hon in source coordinates."""
    type_index = {kind: i for i, kind in enumerate(types)}
    output = [0] * len(row)
    type_count = len(types)
    for u in range(blocks):
        offset = u * type_count
        for j_index, (a, r, j) in enumerate(types):
            value = row[offset + j_index]
            if not value:
                continue
            scale = pow(dilation, a, prime) * pow(
                pow(dilation, u, prime), -1, prime) % prime
            # General finite binomial formula for integer dilation.
            for v in range(j + 1):
                if j < v or j > dilation * v:
                    continue
                # [z^j] ((1+z)^dilation-1)^v, evaluated by convolution.
                # The checker currently uses dilation=2, where this closes.
                if dilation != 2:
                    raise ValueError("closed sparse transform currently requires lambda=2")
                coefficient = comb(v, j - v) * pow(2, 2 * v - j, prime)
                target = type_index.get((a, r, v))
                if target is not None:
                    output[offset + target] = (
                        output[offset + target] + scale * coefficient * value
                    ) % prime
    return output


def generator_row(row, types, blocks, prime):
    """Infinitesimal generator d/d(log lambda) at lambda=1."""
    type_index = {kind: i for i, kind in enumerate(types)}
    output = [0] * len(row)
    type_count = len(types)
    for u in range(blocks):
        offset = u * type_count
        for j_index, (a, r, j) in enumerate(types):
            value = row[offset + j_index]
            if not value:
                continue
            for v in range(j + 1):
                target = type_index.get((a, r, v))
                if target is None:
                    continue
                if j == v:
                    coefficient = a - u + v
                elif v == 0:
                    coefficient = 0
                else:
                    gap = j - v
                    coefficient = (
                        v * (-1) ** (gap + 1)
                        * pow(gap * (gap + 1), -1, prime)
                    )
                output[offset + target] = (
                    output[offset + target] + coefficient * value
                ) % prime
    return output


def restriction_weights(space, transformed, min_weight, max_weight, prime):
    """Eigenweight multiplicities of an invariant row space."""
    dimension = len(space)
    pivots = LEDGER.pivot_columns(nmod_mat(space, prime))
    assert len(pivots) == dimension
    square = nmod_mat(
        [[space[i][j] for j in pivots] for i in range(dimension)], prime
    )
    transformed_square = nmod_mat(
        [[transformed[i][j] for j in pivots] for i in range(dimension)], prime
    )
    action = transformed_square * square.inv()
    weights = {}
    for weight in range(min_weight, max_weight + 1):
        shifted = nmod_mat(action)
        for i in range(dimension):
            shifted[i, i] = (int(shifted[i, i]) - weight) % prime
        multiplicity = dimension - shifted.rank()
        if multiplicity:
            weights[weight] = multiplicity
    assert sum(weights.values()) == dimension
    return weights


def common_intersection_rows(left_rows, right_rows, prime):
    """Return a basis for row(left) intersect row(right)."""
    left = row_basis(left_rows, prime)
    right = row_basis(right_rows, prime)
    combined = nmod_mat(left + right, prime)
    relations, nullity = combined.transpose().nullspace()
    common = []
    for column in range(nullity):
        vector = [0] * len(left[0])
        for i, source in enumerate(left):
            scalar = int(relations[i, column])
            if scalar:
                vector = [
                    (x + scalar * y) % prime for x, y in zip(vector, source)
                ]
        if any(vector):
            common.append(vector)
    assert nmod_mat(common, prime).rank() == nullity
    return common


def audit(s, prime, dilation=2):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    J = B + s
    d0 = 2 * s * s + 10 * s + 2
    types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    width = B * len(types)

    @lru_cache(None)
    def row(q, d):
        values = [0] * width
        for u in range(min(B - 1, q) + 1):
            degree = q - u
            offset = u * len(types)
            for c, kind in enumerate(types):
                values[offset + c] = LEDGER.coefficient(kind, d, degree, prime)
        return values

    low0_labels = [(q, d) for q in range(J) for d in range(D + 1)]
    current_labels = [(J, d) for d in range(2, D + 1)]
    intermediate_labels = [
        (q, d)
        for d in range(D + 1, d0)
        for q in range((d - D + 1) // 2, J)
    ]
    low0_rows = [row(*label) for label in low0_labels]
    current_rows = [row(*label) for label in current_labels]
    intermediate_rows = [row(*label) for label in intermediate_labels]
    low_rows = low0_rows + current_rows

    old_basis = row_basis(low0_rows + intermediate_rows, prime)
    plus_basis = row_basis(low_rows + intermediate_rows, prime)
    low0_basis = row_basis(low0_rows, prime)
    intermediate_basis = row_basis(intermediate_rows, prime)
    current_basis = row_basis(current_rows, prime)

    # 1071's dual genuine obstruction shell.  The old-current audit says this
    # already equals row(E) intersect row(L0) for s<=4; compute it directly.
    shell = common_intersection_rows(low0_rows, intermediate_rows, prime)
    expected_shell_dimension = 4 * s - 2
    assert len(shell) == expected_shell_dimension

    def transformed(rows):
        return [
            transform_row(x, types, B, prime, dilation=dilation) for x in rows
        ]

    old_c = transformed(old_basis)
    low0_c = transformed(low0_basis)
    intermediate_c = transformed(intermediate_basis)
    current_c = transformed(current_basis)
    shell_c = transformed(shell)
    shell_g = [generator_row(x, types, B, prime) for x in shell]

    return {
        "s": s,
        "prime": prime,
        "source_dimension": width,
        "old_rank": len(old_basis),
        "old_plus_current_rank": len(plus_basis),
        "genuine_obstruction_dimension": len(shell),
        "defect_old_mod_old": rank_increment(old_basis, old_c, prime),
        "defect_old_mod_old_plus_current": rank_increment(plus_basis, old_c, prime),
        "defect_low0_mod_old": rank_increment(old_basis, low0_c, prime),
        "defect_low0_mod_low0": rank_increment(low0_basis, low0_c, prime),
        "defect_intermediate_mod_old": rank_increment(
            old_basis, intermediate_c, prime
        ),
        "defect_current_mod_old_plus_current": rank_increment(
            plus_basis, current_c, prime
        ),
        "defect_shell_mod_shell": rank_increment(shell, shell_c, prime),
        "generator_defect_shell_mod_shell": rank_increment(
            shell, shell_g, prime
        ),
        "generator_shell_weights": restriction_weights(
            shell, shell_g, -(B - 1), D, prime
        ),
        "defect_obstruction_shell_mod_old": rank_increment(
            old_basis, shell_c, prime
        ),
        "defect_obstruction_shell_mod_old_plus_current": rank_increment(
            plus_basis, shell_c, prime
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--primes", nargs="*", type=int, default=DEFAULT_PRIMES)
    args = parser.parse_args()
    reports = []
    for prime in args.primes:
        for page in args.pages:
            report = audit(page, prime)
            reports.append(report)
            print(report, flush=True)
    keys = [key for key in reports[0] if key.startswith("defect_")]
    signatures = {
        page: {
            tuple(report[key] for key in keys)
            for report in reports
            if report["s"] == page
        }
        for page in args.pages
    }
    assert all(len(values) == 1 for values in signatures.values())
    print("PASS: dilation/cross-depth obstruction signatures agree at all primes")
