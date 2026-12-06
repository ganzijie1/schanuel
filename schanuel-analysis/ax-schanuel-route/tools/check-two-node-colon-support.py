from __future__ import annotations

import sympy as sp


def check_shift_degree():
    z, b = sp.symbols("z b")
    T = 5
    pc = sp.symbols("p0:" + str(T + 1))
    qc = sp.symbols("q0:" + str(T))
    P = sum(pc[k] * z**k for k in range(T + 1))
    Q = sum(qc[k] * z**k for k in range(T))
    K = sp.expand(P.subs(z, z + 1) * Q - b * P * Q.subs(z, z + 1))
    assert sp.degree(K, z) <= 2 * T - 1
    assert sp.simplify(
        sp.LC(sp.Poly(K, z), z) - (1 - b) * pc[T] * qc[T - 1]
    ) == 0


def check_small_exact_gcd():
    T, r, b = 2, 3, sp.Integer(2)
    alpha, theta = sp.sqrt(2), sp.symbols("Theta")
    cols = [(i, j) for i in range(r) for j in range(r)]
    cols.sort(key=lambda ij: float(ij[0] + alpha * ij[1]))

    def entry(row, col):
        n, t = row
        i, j = col
        beta = i + alpha * j
        return beta**t * b**(i * n) * theta**(j * n)

    old_rows = [(n, t) for n in range(2) for t in range(T)]
    base, outside = cols[: 2 * T], cols[2 * T :]
    A0 = sp.Matrix([[entry(row, col) for col in base] for row in old_rows])
    D0 = sp.factor(sp.cancel(A0.det(method="berkowitz")), extension=alpha)
    assert D0 != 0

    for edge in [(0, T), (1, T)]:
        borders = []
        for e in outside:
            matrix = sp.Matrix(
                [[entry(row, col) for col in base + [e]]
                 for row in old_rows + [edge]]
            )
            determinant = sp.cancel(matrix.det(method="berkowitz"))
            borders.append(sp.Poly(determinant, theta, extension=alpha))
        g = borders[0]
        for h in borders[1:]:
            g = sp.gcd(g, h)
        dpoly = sp.Poly(D0, theta, extension=alpha)
        for factor, _ in sp.factor_list(g, extension=alpha)[1]:
            assert sp.rem(dpoly, sp.Poly(factor, theta, extension=alpha)) == 0


if __name__ == "__main__":
    check_shift_degree()
    check_small_exact_gcd()
    print("two-node colon support checks passed")
