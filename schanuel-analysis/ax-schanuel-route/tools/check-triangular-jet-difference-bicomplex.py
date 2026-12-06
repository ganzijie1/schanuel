#!/usr/bin/env python3
"""Exact audit of Note 1536's triangular jet-difference bicomplex."""

from math import factorial

import sympy as sp


def matrices(D):
    vertices = [(s, k, j) for s in range(D + 1)
                for k in range(s + 1) for j in range(D - s + 1)]
    horizontal = [(s, k, j) for s in range(D + 1)
                  for k in range(s) for j in range(D - s + 1)]
    vertical = [(s, k, j) for s in range(D)
                for k in range(s + 1) for j in range(D - s)]
    squares = [(s, k, j) for s in range(D)
               for k in range(s) for j in range(D - s)]

    vi = {x: i for i, x in enumerate(vertices)}
    hi = {x: i for i, x in enumerate(horizontal)}
    wi = {x: i for i, x in enumerate(vertical)}
    si = {x: i for i, x in enumerate(squares)}

    dK = sp.zeros(len(horizontal), len(vertices))
    for x, row in hi.items():
        s, k, j = x
        dK[row, vi[s, k + 1, j]] = 1
        dK[row, vi[s, k, j]] = -1

    dS = sp.zeros(len(vertical), len(vertices))
    for x, row in wi.items():
        s, k, j = x
        dS[row, vi[s + 1, k, j]] = 1
        dS[row, vi[s, k, j]] = -1

    dS_on_h = sp.zeros(len(squares), len(horizontal))
    dK_on_v = sp.zeros(len(squares), len(vertical))
    for x, row in si.items():
        s, k, j = x
        dS_on_h[row, hi[s + 1, k, j]] = 1
        dS_on_h[row, hi[s, k, j]] = -1
        dK_on_v[row, wi[s, k + 1, j]] = 1
        dK_on_v[row, wi[s, k, j]] = -1

    return vertices, dK, dS, dS_on_h, dK_on_v


def audit(through_D=6):
    for D in range(1, through_D + 1):
        vertices, dK, dS, dS_on_h, dK_on_v = matrices(D)
        assert dS_on_h * dK == dK_on_v * dS
        total = dK.col_join(dS)
        assert len(vertices) - total.rank() == D + 1
        curl = dS_on_h.row_join(-dK_on_v)
        assert curl * total == sp.zeros(curl.rows, total.cols)
        assert curl.rank() == curl.rows
        assert total.rank() + curl.rank() == total.rows

        basis = []
        for r in range(D + 1):
            vector = sp.Matrix([1 if j == r else 0 for s, k, j in vertices])
            assert total * vector == sp.zeros(total.rows, 1)
            basis.append(vector)
        assert sp.Matrix.hstack(*basis).rank() == D + 1

        # Polynomial forward differences intertwine ordinary derivative jets.
        K, S = sp.symbols("K S")
        for q in range(D + 3):
            for v in range(D + 1):
                P = K**q * S**v
                values = sp.Matrix([
                    sp.diff(P, K, j).subs({K: k, S: s})
                    for s, k, j in vertices
                ])
                horizontal_values = []
                for s in range(D + 1):
                    for k in range(s):
                        for j in range(D - s + 1):
                            horizontal_values.append(
                                sp.diff(P.subs(K, K + 1) - P, K, j)
                                .subs({K: k, S: s})
                            )
                vertical_values = []
                for s in range(D):
                    for k in range(s + 1):
                        for j in range(D - s):
                            vertical_values.append(
                                sp.diff(P.subs(S, S + 1) - P, K, j)
                                .subs({K: k, S: s})
                            )
                assert dK * values == sp.Matrix(horizontal_values)
                assert dS * values == sp.Matrix(vertical_values)

    # Strict degree-one exactness would have a negative Hilbert coefficient.
    def lengths(d):
        if d < 0:
            return []
        if d % 2 == 0:
            a = d // 2
            top = (a + 1) ** 2
            out = [top]
            for j in range(1, a + 1):
                out += [top - j * j] * 2
            return out
        a = (d - 1) // 2
        top = (a + 1) * (a + 2)
        out = []
        for j in range(a + 1):
            out += [top - j * (j + 1)] * 2
        return out

    def hilbert(d):
        answer = {}
        for v, width in enumerate(lengths(d)):
            for q in range(width):
                answer[q + v] = answer.get(q + v, 0) + 1
        return answer

    h3, h2, h1 = hilbert(3), hilbert(2), hilbert(1)
    assert h3[4] - 2 * h2[3] + h1[2] == -1
    print(f"PASS: triangular difference bicomplex through D={through_D}")
    print("      exact resolution, universal jets, and intertwining")
    print("      strict filtered Koszul exactness fails at D=3, degree 4")


if __name__ == "__main__":
    audit()
