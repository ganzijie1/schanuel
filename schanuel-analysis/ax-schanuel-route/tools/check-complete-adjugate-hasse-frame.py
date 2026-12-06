from fractions import Fraction
from itertools import product
from math import comb, factorial

import sympy as sp


def indices(n: int, T: int):
    ans = [a for a in product(range(T), repeat=n) if sum(a) < T]
    return sorted(ans, key=lambda a: (sum(a), a))


def coefficient(poly, variables, beta):
    p = sp.Poly(sp.expand(poly), *variables)
    return p.coeff_monomial(sp.prod(z**b for z, b in zip(variables, beta)))


def frame_matrix(n: int, T: int):
    z = sp.symbols(f"z0:{n}")
    Delta = sp.symbols("Delta")
    maps = []
    for j in range(n):
        higher = 0
        # Include mixed quadratic terms and factorial-denominator cubic terms.
        for k in range(n):
            higher += Fraction((j + 1) * (k + 2), 3) * z[j] * z[k]
            higher += Fraction(j + k + 1, factorial(3)) * z[k] ** 3
        maps.append(Delta * z[j] + higher)

    idx = indices(n, T)
    cols = []
    for alpha in idx:
        f = sp.prod(maps[j] ** alpha[j] for j in range(n))
        cols.append([coefficient(f, z, beta) for beta in idx])
    return sp.Matrix(len(idx), len(idx), lambda r, c: cols[c][r]), Delta, idx


def exponent(n: int, T: int) -> int:
    direct = sum(d * comb(d + n - 1, n - 1) for d in range(T))
    closed = n * comb(T + n - 1, n + 1)
    assert direct == closed
    return direct


def audit():
    cases = []
    for n, max_T in ((1, 6), (2, 5), (3, 4)):
        for T in range(1, max_T + 1):
            C, Delta, idx = frame_matrix(n, T)
            E = exponent(n, T)
            assert sp.expand(C.det() - Delta**E) == 0
            # Entries above the total-degree block diagonal vanish.
            for r, beta in enumerate(idx):
                for c, alpha in enumerate(idx):
                    if sum(beta) < sum(alpha):
                        assert C[r, c] == 0
                    if sum(beta) == sum(alpha):
                        target = Delta ** sum(alpha) if beta == alpha else 0
                        assert sp.expand(C[r, c] - target) == 0
            cases.append((n, T, len(idx), E))
    print({"cases": len(cases), "first": cases[0], "last": cases[-1]})
    print("PASS: complete adjugate Hasse frame has determinant Delta^E")


if __name__ == "__main__":
    audit()

