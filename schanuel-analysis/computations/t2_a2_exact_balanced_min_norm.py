"""Exact A=2 balanced minimum-norm lifts for the lowest constant target.

The calculation uses rational Gram matrices.  It is a bounded diagnostic,
not an asymptotic theorem.  It guards against floating-point conclusions
about the endpoint Schur problem.
"""

import argparse
import math

import sympy as sp

from t2_target_subspace_metric_scan import barycentric_weights, operators
from t2_toeplitz_boundary import boundary_data


def audit(B: int) -> dict[str, object]:
    A = 2
    q = 1
    n = 3 * (B + 1)
    data = boundary_data(A, B, q)
    K_inverse = operators(A, B).inv()
    boundary = data["boundary"] * sp.diag(K_inverse, K_inverse)

    target = sp.zeros(n, 1)
    target[0, 0] = 1
    tail = sp.Matrix.vstack(data["P"][2] * target, data["P"][3] * target)
    keep = [
        time * n + 3 * color + derivative
        for time in range(2)
        for color in range(B + 1)
        for derivative in (1, 2)
    ]
    boundary = boundary.extract(keep, range(boundary.cols))
    tail = tail.extract(keep, [0])

    # Independent equations give the same affine solution set because the
    # target is consistent.  This avoids a pseudoinverse over QQ.
    independent_rows = boundary.T.rref()[1]
    H = boundary.extract(independent_rows, range(boundary.cols))
    t = tail.extract(independent_rows, [0])

    weights = barycentric_weights(B)
    diagonal = [
        abs(weights[color]) * (B + 1) ** derivative
        for color in range(B + 1)
        for derivative in range(3)
    ] * 2
    metric_inverse = sp.diag(*[sp.cancel(1 / value**2) for value in diagonal])
    gram = H * metric_inverse * H.T
    dual = gram.inv() * t
    minimum_norm_squared = sp.cancel((t.T * dual)[0])
    relative_squared = sp.cancel(minimum_norm_squared / weights[0] ** 2)

    # Recover the minimizer and verify both the equations and the norm.
    minimizer = metric_inverse * H.T * dual
    assert boundary * minimizer == tail
    recovered = sp.cancel(sum(
        (diagonal[index] * minimizer[index]) ** 2
        for index in range(minimizer.rows)
    ))
    assert recovered == minimum_norm_squared

    result = {
        "A": A,
        "B": B,
        "q": q,
        "boundary_shape": boundary.shape,
        "boundary_rank": len(independent_rows),
        "exact_target_solvable": True,
        "relative_norm_squared_numerator_digits": len(str(sp.numer(relative_squared))),
        "relative_norm_squared_denominator_digits": len(str(sp.denom(relative_squared))),
        "log_relative_minimum_norm": float(sp.log(relative_squared) / 2),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=4)
    args = parser.parse_args()
    for B in range(1, args.max_b + 1):
        audit(B)
