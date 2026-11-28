"""Bounded numerical audit of the normalized T2 target-tail right inverse.

This script measures the Moore--Penrose lift only on the subspace of tails
coming from constant targets.  It is therefore different from (and sharper
than) the smallest singular value of the full Toeplitz boundary matrix.
The matrices themselves are constructed exactly over QQ before conversion
to floating point.
"""

import argparse
import math
import sys

import numpy as np
import sympy as sp

from distributed_spectral_selector_matrix import U, selector_matrix
from t2_toeplitz_boundary import boundary_data


def operators(A, B):
    n = (A + 1) * (B + 1)
    raw = selector_matrix(A, B, 2 * (B + 1), A + 1)
    central = raw[:, :n].subs(U, 0)
    spectral = sp.diag(*[
        degree for degree in range(B + 1) for _ in range(A + 1)
    ])
    C = sp.simplify(central * spectral * central.inv())
    c = B + 1
    D = sp.diag(*[
        sp.Integer(2) ** (c * color)
        for color in range(B + 1) for _ in range(A + 1)
    ])
    K = sp.simplify(D * C * D.inv() - C + c * sp.eye(n))
    return K


def barycentric_weights(B):
    nodes = [sp.Integer(2) ** j for j in range(B + 1)]
    return [sp.cancel(1 / sp.prod(
        nodes[j] - nodes[h] for h in range(B + 1) if h != j
    )) for j in range(B + 1)]


def audit(A, B):
    q = A // 2
    n = (A + 1) * (B + 1)
    data = boundary_data(A, B, q)
    K = operators(A, B)
    K_inverse = K.inv()

    # Hhat has blocks R_t K^{-1}; the source variables are y_s.
    Hhat = data["boundary"] * sp.diag(*([K_inverse] * (q + 1)))
    tails = sp.Matrix.hstack(*[
        sp.Matrix.vstack(*[
            data["P"][q + row] * sp.eye(n)[:, target]
            for row in range(1, A + 1)
        ])
        for target in range(n)
    ])

    # Delete the identically zero derivative-zero output rows in every time
    # block.  The same row selection is applied to the target tails.
    keep = [
        time * n + color * (A + 1) + derivative
        for time in range(A)
        for color in range(B + 1)
        for derivative in range(1, A + 1)
    ]
    Hhat = Hhat.extract(keep, range(Hhat.cols))
    tails = tails.extract(keep, range(tails.cols))

    weights = barycentric_weights(B)
    diagonal = [
        abs(weights[color]) * (B + 1) ** derivative
        for color in range(B + 1)
        for derivative in range(A + 1)
    ]
    Q = sp.diag(*diagonal)
    Qout = sp.diag(*([
        diagonal[color * (A + 1) + derivative]
        for color in range(B + 1)
        for derivative in range(1, A + 1)
    ] * A))
    Qin = sp.diag(*([Q] * (q + 1)))

    Hb = np.array(Qout * Hhat * Qin.inv(), dtype=float)
    Tb = np.array(Qout * tails, dtype=float)
    # The canonical minimum-norm linear lift of the entire target-tail map.
    lift = np.linalg.pinv(Hb, rcond=1e-12) @ Tb
    residual = np.linalg.norm(Hb @ lift - Tb) / max(1.0, np.linalg.norm(Tb))

    # Operator norm relative to the inherited norm on the tail subspace.
    # Whiten nonzero singular directions of Tb.
    Ut, st, Vht = np.linalg.svd(Tb, full_matrices=False)
    tolerance = max(Tb.shape) * np.finfo(float).eps * (st[0] if len(st) else 0)
    rank_t = int(np.sum(st > tolerance))
    if rank_t:
        whitened = lift @ Vht[:rank_t, :].T @ np.diag(1 / st[:rank_t])
        relative_norm = np.linalg.svd(whitened, compute_uv=False)[0]
    else:
        relative_norm = 0.0
    target_Q_inverse = np.diag([1 / float(value) for value in diagonal])
    composed_norm = np.linalg.svd(
        lift @ target_Q_inverse, compute_uv=False
    )[0]
    coordinate_ratios = np.linalg.norm(lift, axis=0) / np.array(
        [float(value) for value in diagonal]
    )
    worst_coordinate = int(np.argmax(coordinate_ratios))
    result = {
        "A": A,
        "B": B,
        "q": q,
        "boundary_shape": Hb.shape,
        "boundary_rank": int(np.linalg.matrix_rank(Hb)),
        "tail_rank": rank_t,
        "relative_residual": residual,
        "log_target_tail_right_inverse": math.log(max(1.0, relative_norm)),
        "log_absolute_target_lift": math.log(max(1.0, np.linalg.norm(lift, 2))),
        "log_balanced_target_to_lift": math.log(max(1.0, composed_norm)),
        "worst_coordinate_target": divmod(worst_coordinate, A + 1),
        "log_worst_coordinate_lift": math.log(
            max(1.0, coordinate_ratios[worst_coordinate])
        ),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-a", type=int, default=4)
    parser.add_argument("--max-b", type=int, default=4)
    args = parser.parse_args()
    for A in range(1, args.max_a + 1):
        for B in range(1, args.max_b + 1):
            try:
                audit(A, B)
            except Exception as error:  # bounded diagnostic, keep the grid going
                print({"A": A, "B": B, "error": repr(error)}, file=sys.stderr)
