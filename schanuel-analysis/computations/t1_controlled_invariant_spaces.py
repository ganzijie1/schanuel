"""Exact bounded construction of the two-color controlled invariant images.

Starting from the complete local images V_j^0=im(D_j), iterate
  V_j^(n+1) = D_j {x : B_kj x lies in V_k^n}.
The stable pair is the largest pair of output spaces admitting indefinitely
compatible alternating lifts.  This is finite evidence, not a uniform proof.
"""

import sympy as sp

from t1_two_color_recursive_compatibility import block, constant_targets


def image_basis(M: sp.Matrix) -> sp.Matrix:
    columns = M.columnspace()
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(M.rows, 0)


def compatible_source_basis(B: sp.Matrix, V: sp.Matrix) -> sp.Matrix:
    relation = B.row_join(-V)
    kernel = relation.nullspace()
    if not kernel:
        return sp.zeros(B.cols, 0)
    projected = sp.Matrix.hstack(*[z[:B.cols, :] for z in kernel])
    return image_basis(projected)


def next_space(D: sp.Matrix, B: sp.Matrix, receiver: sp.Matrix) -> sp.Matrix:
    return image_basis(D * compatible_source_basis(B, receiver))


def contains(V: sp.Matrix, T: sp.Matrix) -> bool:
    return V.row_join(T).rank() == V.rank()


def audit(A: int) -> dict[str, object]:
    q = A // 2
    D1 = block(A, q, 1, (0, 1))
    B01 = block(A, q, 0, (0, 1))
    D0 = block(A, q, 0, (2, 3))
    B10 = block(A, q, 1, (2, 3))
    V1, V0 = image_basis(D1), image_basis(D0)
    history = [(V1.cols, V0.cols)]
    while True:
        N1 = next_space(D1, B01, V0)
        N0 = next_space(D0, B10, V1)
        history.append((N1.cols, N0.cols))
        if N1.cols == V1.cols and N0.cols == V0.cols:
            # The construction is descending, so equal dimensions imply the
            # same spaces.
            V1, V0 = N1, N0
            break
        V1, V0 = N1, N0
        if len(history) > 2 * D1.rows + 2:
            raise AssertionError("controlled-space iteration did not stabilize")
    T = constant_targets(A, q)
    result = {
        "A": A,
        "q": q,
        "history": history,
        "stable_contains_constants": contains(V1, T) and contains(V0, T),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for A in range(1, 4):
        audit(A)
