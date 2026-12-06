#!/usr/bin/env python3
"""Exact audits for Note 1686's Pluecker-chart reduction.

The checks are deliberately finite-dimensional.  They verify the two exact
linear-algebra identities used in the note and exhibit cancellation inside a
strictly totally positive Vandermonde matrix.  They do not claim the missing
height-sensitive evaluation inequality.
"""

from fractions import Fraction
from itertools import combinations


def det(a):
    n = len(a)
    if n == 0:
        return Fraction(1)
    a = [list(map(Fraction, row)) for row in a]
    out = Fraction(1)
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            out = -out
        p = a[k][k]
        out *= p
        for j in range(k, n):
            a[k][j] /= p
        for i in range(k + 1, n):
            q = a[i][k]
            for j in range(k, n):
                a[i][j] -= q * a[k][j]
    return out


def inverse(a):
    n = len(a)
    w = [list(map(Fraction, a[i])) + [Fraction(i == j) for j in range(n)]
         for i in range(n)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if w[i][k])
        w[k], w[pivot] = w[pivot], w[k]
        p = w[k][k]
        w[k] = [z / p for z in w[k]]
        for i in range(n):
            if i != k:
                q = w[i][k]
                w[i] = [w[i][j] - q * w[k][j] for j in range(2 * n)]
    return [row[n:] for row in w]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def columns(a, js):
    return [[row[j] for j in js] for row in a]


def check_complement_minor_identity():
    # A=H*C.  If B and the pivot set share C0, expansion along the common
    # identity columns leaves exactly the complementary coordinate minor.
    H = [[Fraction(2), 1, 0, 1],
         [1, 3, 1, 0],
         [0, 1, 2, 1],
         [1, 0, 1, 2]]
    assert det(H) != 0
    # First four columns are the pivot identity; the last three are new.
    C = [[Fraction(1), 0, 0, 0, 2, 1, 3],
         [0, 1, 0, 0, 1, 4, 2],
         [0, 0, 1, 0, 3, 2, 5],
         [0, 0, 0, 1, 2, 3, 1]]
    A = matmul(H, C)
    B = [0, 2, 4, 6]       # common pivot positions C0={0,2}
    missing = [1, 3]
    new = [4, 6]
    lhs = det(columns(A, B)) / det(H)
    # The sign is the one induced by the displayed column order B.
    rhs_abs = abs(det([[C[q][e] for e in new] for q in missing]))
    assert abs(lhs) == rhs_abs


def check_fundamental_circuit_and_residual():
    # Strictly totally positive 2 x 4 Vandermonde matrix.
    x = list(map(Fraction, [1, 2, 3, 4]))
    A = [[Fraction(1) for _ in x], x]
    for js in combinations(range(4), 2):
        assert det(columns(A, js)) > 0

    B = [0, 1]
    invB = inverse(columns(A, B))
    circuits = {}
    for e in [2, 3]:
        coord = matmul(invB, [[A[0][e]], [A[1][e]]])
        z = [Fraction(0)] * 4
        z[e] = 1
        for k, b in enumerate(B):
            z[b] = -coord[k][0]
        circuits[e] = z
        assert all(sum(A[i][j] * z[j] for j in range(4)) == 0
                   for i in range(2))

    v2 = [z * z for z in x]
    residual = {e: sum(v2[j] * circuits[e][j] for j in range(4))
                for e in [2, 3]}
    assert residual == {2: Fraction(2), 3: Fraction(6)}

    # Positive Pluecker coordinates do not prevent cancellation between
    # fundamental circuits.  This vector also kills the x^2 row.
    c = [3 * circuits[2][j] - circuits[3][j] for j in range(4)]
    assert c == list(map(Fraction, [1, -3, 3, -1]))
    assert all(sum((x[j] ** k) * c[j] for j in range(4)) == 0
               for k in range(3))
    assert sum((x[j] ** 3) * c[j] for j in range(4)) == -6

    # Height dependence is quantitatively unavoidable: the residual stays
    # fixed while the coefficient norm grows linearly with Q.
    for Q in [2, 5, 17, 101]:
        cq = [3 * Q * circuits[2][j] - (Q - 1) * circuits[3][j]
              for j in range(4)]
        val = sum(v2[j] * cq[j] for j in range(4))
        assert val == 6
        assert max(abs(z) for z in cq) >= Q


def check_chart_formula():
    # For c in ker(A), its free coordinates reconstruct it from fundamental
    # circuits, and an augmented row evaluates as the corresponding residual
    # linear form.
    A = [[Fraction(1), 1, 1, 1],
         [Fraction(1), 2, 4, 8]]
    B, E = [0, 1], [2, 3]
    invB = inverse(columns(A, B))
    zs, rs = {}, {}
    v = list(map(Fraction, [1, 4, 9, 16]))
    for e in E:
        coord = matmul(invB, [[A[0][e]], [A[1][e]]])
        z = [Fraction(0)] * 4
        z[e] = 1
        for k, b in enumerate(B):
            z[b] = -coord[k][0]
        zs[e] = z
        rs[e] = sum(v[j] * z[j] for j in range(4))
    u = {2: Fraction(7), 3: Fraction(-5)}
    c = [sum(u[e] * zs[e][j] for e in E) for j in range(4)]
    assert all(sum(A[i][j] * c[j] for j in range(4)) == 0 for i in range(2))
    assert sum(v[j] * c[j] for j in range(4)) == sum(u[e] * rs[e] for e in E)


def main():
    check_complement_minor_identity()
    check_fundamental_circuit_and_residual()
    check_chart_formula()
    print("economical Pluecker/height-gap audit: all checks passed")


if __name__ == "__main__":
    main()
