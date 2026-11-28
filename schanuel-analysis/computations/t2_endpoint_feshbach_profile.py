"""Exact small-grid profiles of the relative endpoint compatibility map.

For M_full=M_bulk+E, a basis W of the left kernel of M_bulk turns the first
Feshbach equation into W E z = W target.  This script records the exact
dimensions and ranks; it makes no metric or asymptotic claim.
"""

import argparse

import sympy as sp

from t1_translation_endpoint_defect import convolution_matrix


def left_kernel_matrix(matrix: sp.Matrix) -> sp.Matrix:
    basis = matrix.T.nullspace()
    if not basis:
        return sp.zeros(0, matrix.rows)
    return sp.Matrix.vstack(*[vector.T for vector in basis])


def audit(A: int, B: int) -> dict[str, object]:
    q = A // 2
    n = (A + 1) * (B + 1)
    full = convolution_matrix(A, B, True)
    bulk = convolution_matrix(A, B, False)
    endpoint = full - bulk
    W = left_kernel_matrix(bulk)
    compatibility = W * endpoint

    targets = sp.zeros(full.rows, n)
    targets[:n, :] = sp.eye(n)
    projected_targets = W * targets
    compatibility_rank = compatibility.rank()
    augmented_rank = compatibility.row_join(projected_targets).rank()
    result = {
        "A": A,
        "B": B,
        "q": q,
        "convolution_shape": full.shape,
        "bulk_rank": bulk.rank(),
        "bulk_cokernel_dimension": W.rows,
        "endpoint_difference_rank": endpoint.rank(),
        "compatibility_shape": compatibility.shape,
        "compatibility_rank": compatibility_rank,
        "projected_target_rank": projected_targets.rank(),
        "constant_targets_compatible": compatibility_rank == augmented_rank,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-a", type=int, default=3)
    parser.add_argument("--max-b", type=int, default=2)
    args = parser.parse_args()
    for A in range(1, args.max_a + 1):
        for B in range(1, args.max_b + 1):
            audit(A, B)
