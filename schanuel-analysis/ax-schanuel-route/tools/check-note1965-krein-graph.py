from fractions import Fraction
from math import comb

import numpy as np


def weights(N):
    L, s, M = 59 * N, 7 * N, 59 * N - 1
    r = [Fraction(1)]
    for k in range(M):
        r.append(r[-1] * Fraction(2 * L - k, (L + s - k) * (2 * L - k - 1)))
    return r


def lagrange(k, j, m):
    return (-1) ** (m - 1 - j) * comb(k, j) * comb(k - j - 1, m - 1 - j)


def cauchy_abs(k, j, m):
    return Fraction(m * comb(k, m) * comb(m - 1, j), k - j)


def det_fraction(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for i in range(len(a)):
        p = next(q for q in range(i, len(a)) if a[q][i])
        if p != i:
            a[i], a[p] = a[p], a[i]
            out = -out
        z = a[i][i]
        out *= z
        for q in range(i + 1, len(a)):
            c = a[q][i] / z
            for j in range(i + 1, len(a)):
                a[q][j] -= c * a[i][j]
        
    return out


for N in (1, 2):
    r = weights(N)
    M = 59 * N - 1
    for m in range(1, 4 * N + 1):
        # Exact interpolation identity entry by entry.
        for k in range(m, M + 1):
            for d in range(m):
                lhs = Fraction(k**d)
                rhs = sum(Fraction(lagrange(k, j, m) * j**d) for j in range(m))
                assert lhs == rhs
            for j in range(m):
                assert abs(lagrange(k, j, m)) == cauchy_abs(k, j, m)

        gram = [[sum(Fraction((-1) ** k) * r[k] * k ** (i + j)
                     for k in range(M + 1)) for j in range(m)] for i in range(m)]
        sign = 1 if det_fraction(gram) > 0 else -1
        assert sign == (-1) ** (m * (m - 1) // 2)

        # The diagonally stripped Cauchy tail is exactly a Loewner matrix.
        def f(z):
            return sum(Fraction((-1) ** k) * r[k] * (m * comb(k, m)) ** 2
                       / (k - z) for k in range(m, M + 1))
        for i in range(m):
            for j in range(m):
                direct = sum(Fraction((-1) ** k) * r[k] * (m * comb(k, m)) ** 2
                             / ((k - i) * (k - j)) for k in range(m, M + 1))
                if i != j:
                    assert direct == (f(i) - f(j)) / (i - j)
    print(f"N={N}: exact interpolation and determinant inertia orientation passed")


def norm_bound(N):
    r = np.array([float(x) for x in weights(N)])
    M, m = 59 * N - 1, 4 * N
    t = np.zeros((m, m))
    for k in range(m, M + 1):
        z = np.array([lagrange(k, j, m) * np.sqrt(r[k] / r[j]) for j in range(m)])
        t += np.outer(z, z)
    return np.linalg.eigvalsh(t)[-1]


b2 = norm_bound(2)
b3 = norm_bound(3)
assert b2 < 1 < b3
print(f"Euclidean bound crosses one: N=2 {b2:.6f}, N=3 {b3:.6f}")
print("Note 1965 Krein-graph checks: PASS")
