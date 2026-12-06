"""Exact toy calculation for the p=7 divided-Bockstein interface.

This is deliberately a MODEL check, not a computation of the Airy return
matrix.  It tests C=[[0,1],[-7,tau]], alpha=e1, beta=e2 and
N_T=beta*adj(C^T)*alpha.
"""
import sympy as sp


def v7(n: int) -> int:
    n = abs(int(n))
    if n == 0:
        return 10**9
    out = 0
    while n % 7 == 0:
        n //= 7
        out += 1
    return out


def run(tau: int, limit: int = 12):
    C = sp.Matrix([[0, 1], [-7, tau]])
    alpha = sp.Matrix([1, 0])
    beta = sp.Matrix([[0, 1]])
    M = sp.eye(2)
    rows = []
    for T in range(1, limit + 1):
        M = M * C
        N = int((beta * M.adjugate() * alpha)[0])
        rows.append((T, N, v7(N), T))
    return rows


def main():
    split = run(0)
    generic = run(1)
    assert any(N == 0 for _, N, _, _ in split)
    assert all(N != 0 and vN == 1 for _, N, vN, _ in generic)
    assert generic[-1][2] - generic[-1][3] == 1 - generic[-1][3]
    print("tau=0:", split)
    print("tau=1:", generic)
    print("PASS: split model has periodic zeros; tau=1 model is nonzero with v7(N_T)=1.")


if __name__ == "__main__":
    main()
