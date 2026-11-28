"""Exact audits for the translation/raising endpoint defect in T1.

The identities are uniform algebraic statements.  The bounded rank scans
below only distinguish the bulk moving-mode system from its finite-rectangle
endpoint correction; they are not used as a proof of T1.
"""

from math import comb, factorial

import sympy as sp


def translation(A: int, a: int) -> sp.Matrix:
    return sp.Matrix(A + 1, A + 1, lambda r, d:
                     comb(d, r) * sp.Integer(a) ** (d-r) if r <= d else 0)


def raising(A: int) -> sp.Matrix:
    L = sp.zeros(A + 1)
    for r in range(1, A + 1):
        L[r, r-1] = 1
    return L


def endpoint_vector(A: int, a: int) -> sp.Matrix:
    return sp.Matrix([
        (-1) ** (A-r) * comb(A + 1, r) * sp.Integer(a) ** (A+1-r)
        for r in range(A + 1)
    ])


def verify_endpoint_identity(A: int, a: int) -> None:
    T = translation(A, a)
    L = raising(A)
    e_top = sp.zeros(1, A + 1)
    e_top[0, A] = 1
    rhs = L - a * sp.eye(A + 1) + endpoint_vector(A, a) * e_top
    assert T.inv() * L * T == rhs


def color_euler(B: int) -> sp.Matrix:
    c = B + 1
    W = sp.Matrix([[sp.Integer(2) ** (j*m) for m in range(c)] for j in range(c)])
    return W * sp.diag(*range(c)) * W.inv()


def full_coefficients(A: int, B: int, finite_rectangle: bool):
    c = B + 1
    n = c * (A + 1)
    L = raising(A)
    C0 = color_euler(B)
    Cbar = sp.kronecker_product(C0, sp.eye(A + 1))
    D = sp.diag(*[
        sp.Integer(2) ** (j*c) for j in range(c) for _ in range(A + 1)
    ])
    Lambda = sp.zeros(n)
    for j in range(c):
        local = L - j * sp.eye(A + 1)
        if finite_rectangle:
            e_top = sp.zeros(1, A + 1)
            e_top[0, A] = 1
            local += endpoint_vector(A, j) * e_top
        Lambda[j*(A+1):(j+1)*(A+1), j*(A+1):(j+1)*(A+1)] = local
    result = [[], []]
    for s in range(A + 1):
        result[0].append(Lambda**s * Cbar**s / factorial(s))
        result[1].append(
            D * Lambda**s * (Cbar + c*sp.eye(n))**s * D.inv() / factorial(s)
        )
    return result


def convolution_matrix(A: int, B: int, finite_rectangle: bool) -> sp.Matrix:
    q = A // 2
    c = B + 1
    n = c * (A + 1)
    coeff = full_coefficients(A, B, finite_rectangle)
    return sp.Matrix((A+q+1)*n, 2*(q+1)*n, lambda row, col:
        coeff[col // ((q+1)*n)][row//n - (col % ((q+1)*n))//n][row%n, col%n]
        if 0 <= row//n - (col % ((q+1)*n))//n <= A else 0
    )


def target_in_image(M: sp.Matrix, n: int) -> bool:
    targets = sp.zeros(M.rows, n)
    targets[:n, :] = sp.eye(n)
    return M.row_join(targets).rank() == M.rank()


def audit(A: int, B: int) -> dict[str, object]:
    n = (A + 1) * (B + 1)
    finite = convolution_matrix(A, B, True)
    bulk = convolution_matrix(A, B, False)
    result = {
        "A": A,
        "B": B,
        "q": A // 2,
        "finite_target_solvable": target_in_image(finite, n),
        "bulk_target_solvable": target_in_image(bulk, n),
        "finite_rank": finite.rank(),
        "bulk_rank": bulk.rank(),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for A in range(1, 7):
        for a in range(-3, 4):
            verify_endpoint_identity(A, a)
    print("endpoint identity: exact checks passed", flush=True)
    # Keep the default regression bounded.  The last three cases are the
    # smallest useful witnesses that deleting the endpoint can lose targets.
    for A, B in ((1, 1), (2, 1), (3, 1), (3, 2), (4, 1)):
        audit(A, B)
