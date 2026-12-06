#!/usr/bin/env python3
"""Test chain-level lifts from a clean excess line to amplitude exit H1.

The source is the normal-form Koszul complex K(z_1,...,z_n,0), whose H1
generator has zero differential.  A chain map is therefore determined by
an observed-exit cycle c.  We test existence and reflection ambiguity via
the canonical isomorphism H_exit -> ker(A) proved for L=1,2 in Note 1362.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FULL = load("check-full-log-circuit-exit-complex.py", "full_exit_for_cofactor")


def matrix(rows):
    return fmpq_mat(
        len(rows), len(rows[0]),
        [fmpq(x.numerator, x.denominator) for row in rows for x in row],
    )


def vertical(top, bottom):
    out = fmpq_mat(top.nrows() + bottom.nrows(), top.ncols())
    for i in range(top.nrows()):
        for j in range(top.ncols()):
            out[i, j] = top[i, j]
    for i in range(bottom.nrows()):
        for j in range(bottom.ncols()):
            out[top.nrows() + i, j] = bottom[i, j]
    return out


def horizontal(left, right):
    assert left.nrows() == right.nrows()
    out = fmpq_mat(left.nrows(), left.ncols() + right.ncols())
    for i in range(left.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def identity_matrix(size):
    out = fmpq_mat(size, size)
    for i in range(size):
        out[i, i] = 1
    return out


def nullspace_basis(mat):
    reduced, rank = mat.rref()
    pivots = []
    for row in range(rank):
        pivots.append(next(col for col in range(mat.ncols())
                           if reduced[row, col] != 0))
    pivot_set = set(pivots)
    free = [col for col in range(mat.ncols()) if col not in pivot_set]
    basis = fmpq_mat(mat.ncols(), len(free))
    for out_col, free_col in enumerate(free):
        basis[free_col, out_col] = 1
        for row, pivot_col in enumerate(pivots):
            basis[pivot_col, out_col] = -reduced[row, free_col]
    product = mat * basis
    assert all(product[i, j] == 0 for i in range(product.nrows())
               for j in range(product.ncols()))
    return basis


def solve_one(mat, rhs):
    augmented = horizontal(mat, rhs)
    assert augmented.rank() == mat.rank()
    reduced, rank = augmented.rref()
    solution = fmpq_mat(mat.ncols(), 1)
    for row in range(rank):
        pivot = next((col for col in range(mat.ncols())
                      if reduced[row, col] != 0), None)
        if pivot is not None:
            solution[pivot, 0] = reduced[row, mat.ncols()]
    assert mat * solution == rhs
    return solution


def build(L):
    B = 2 * L + 1
    labels = FULL.central_labels(L)
    degree_cap = max(q for q, _ in labels)
    top = (L, L)
    faces = [(i, j) for i in range(L + 1) for j in range(L + 1)
             if (i, j) != top]
    c0_labels = [face + (a, b) for face in faces
                 for a in range(B) for b in range(B)]
    c0_lookup = {label: index for index, label in enumerate(c0_labels)}
    relations = {
        name: relation
        for name, relation in FULL.circuit_relations(L, degree_cap).items()
        if all(face != top for face in relation)
    }
    states = [(name, p, q) for name in relations
              for p in range(B) for q in range(B)]
    interior_rows = [[Fraction(0) for _ in states] for _ in c0_labels]
    column = 0
    for name, relation in relations.items():
        for p in range(B):
            for q in range(B):
                for face, coefficient in relation.items():
                    shifted = FULL.mul_poly(
                        coefficient, {(p, q): Fraction(1)}, degree_cap
                    )
                    for (a, b), value in shifted.items():
                        if a < B and b < B:
                            interior_rows[c0_lookup[face + (a, b)]][column] += value
                column += 1
    amplitude_rows = [
        [FULL.newton_entry(row, col) for col in c0_labels]
        for row in labels
    ]
    return B, c0_labels, matrix(interior_rows), matrix(amplitude_rows)


def reflection_matrix(c0_labels):
    lookup = {label: index for index, label in enumerate(c0_labels)}
    result = fmpq_mat(len(c0_labels), len(c0_labels))
    for column, (i, j, a, b) in enumerate(c0_labels):
        result[lookup[(j, i, b, a)], column] = 1
    assert result * result == identity_matrix(len(c0_labels))
    return result


def audit(L):
    B, labels, interior, amplitude = build(L)
    reflection = reflection_matrix(labels)
    identity = identity_matrix(len(labels))
    kernel_dimension = len(labels) - amplitude.rank()
    parity = {}
    witnesses = {}
    for sign in (1, -1):
        constraint = reflection - sign * identity
        eigenspace_kernel = len(labels) - vertical(amplitude, constraint).rank()
        parity["even" if sign == 1 else "odd"] = eigenspace_kernel
        if eigenspace_kernel:
            basis = nullspace_basis(vertical(amplitude, constraint))
            supports = []
            for basis_column in range(basis.ncols()):
                witness = fmpq_mat(
                    basis.nrows(), 1,
                    [basis[row, basis_column] for row in range(basis.nrows())]
                )
                # Exact chain lift: I c = witness has a solution precisely
                # when adjoining witness does not raise rank(I).
                lift = solve_one(interior, witness)
                residual = amplitude * witness
                assert all(residual[row, 0] == 0
                           for row in range(residual.nrows()))
                assert reflection * witness == sign * witness
                supports.append(sum(witness[row, 0] != 0
                                    for row in range(witness.nrows())))
                # Store the actual rational C1 representative sparsity as a
                # compact certificate; the full vector is reproducible.
                supports[-1] = {
                    "kernel_support": supports[-1],
                    "C1_lift_support": sum(lift[row, 0] != 0
                                           for row in range(lift.nrows())),
                }
            witnesses["even" if sign == 1 else "odd"] = {
                "witness_count": basis.ncols(),
                "supports": supports,
                "chain_lift_exists": True,
            }
    assert sum(parity.values()) == kernel_dimension
    return {
        "L": L,
        "B": B,
        "H_exit_dimension": kernel_dimension,
        "reflection_eigenspaces": parity,
        "exact_chain_lifts": witnesses,
        "conclusion": (
            "reflection leaves a multidimensional target; no canonical line"
            if max(parity.values()) > 1 else
            "unique parity line up to nonzero scalar after amplitude choices"
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-L", type=int, default=2, choices=(1, 2))
    args = parser.parse_args()
    for L in range(1, args.max_L + 1):
        print(audit(L), flush=True)
    print("PASS: exact special-model chain lifts and parity ambiguity audited")
