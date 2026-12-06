"""Exact finite checks for the Padé--Hermite tensor carrier."""

from itertools import permutations

import sympy as sp


def pade(n: int) -> sp.Poly:
    z = sp.symbols("z")
    e = sum(
        sp.factorial(2 * n - j) // sp.factorial(n) * sp.binomial(n, j) * z**j
        for j in range(n + 1)
    )
    return sp.Poly(e, z, domain=sp.ZZ)


def hermite_matrix(nodes, multiplicities):
    t = sp.symbols("t")
    degrees = list(range(sum(multiplicities)))
    rows = []
    for node, m in zip(nodes, multiplicities):
        for r in range(m):
            rows.append([
                sp.binomial(k, r) * node ** (k - r) if k >= r else 0
                for k in degrees
            ])
    return sp.Matrix(rows)


def main() -> None:
    nodes = [sp.Rational(0), sp.Rational(1), sp.Rational(3)]
    multiplicities = [1, 2, 1]
    H = hermite_matrix(nodes, multiplicities)
    M = H.rows
    n = 4
    p, q = pade(n), pade(n - 1)
    # Homogenized values at unit displacement a=1,q=1.
    A = [int(p.eval(1)), int(q.eval(1))]
    B = [int(p.eval(-1)), int(q.eval(-1))]
    K = sp.Matrix([[A[0], B[0]], [A[1], B[1]]])
    assert abs(int(K.det())) == 2

    C = sp.kronecker_product(H, K)
    expected = H.det() ** 2 * K.det() ** M
    assert sp.expand(C.det() - expected) == 0

    # A column permutation changes only the expected permutation sign.
    perm = list(reversed(range(C.cols)))
    P = C[:, perm]
    inversions = sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm)))
    assert sp.expand(P.det() - (-1) ** inversions * C.det()) == 0
    print("Pade--Hermite tensor determinant and permutation sign: passed")


if __name__ == "__main__":
    main()
