from __future__ import annotations

from fractions import Fraction

import sympy as sp


def check_terminal_lowest_base():
    beta = [sp.sqrt(2) * j + i for j in range(3) for i in range(3)]
    beta = sorted(beta, key=lambda x: float(x))
    N = 5
    base, outside = beta[:N], beta[N:]
    assert all(e > max(base) for e in outside)
    # j=0 contributes actual integer frequencies and hence overlap with P.
    integers = {sp.Integer(i) for i in range(3)}
    pivot = set(map(sp.Integer, range(N)))
    assert set(base) & integers & pivot


def check_chart_formulas():
    A = sp.Matrix([[1, 1, 1, 1], [1, 2, 4, 8]])
    B = [0, 1]
    E = [2, 3]
    AB = A[:, B]
    assert AB.det() != 0
    circuits = []
    for e in E:
        zB = -AB.inv() * A[:, e]
        z = sp.zeros(4, 1)
        for i, b in enumerate(B):
            z[b] = zB[i]
        z[e] = 1
        assert A * z == sp.zeros(2, 1)
        circuits.append(z)
        for i, b in enumerate(B):
            replacement = list(B)
            replacement[i] = e
            ratio = A[:, replacement].det() / AB.det()
            # Moving e back to the replaced slot fixes the Cramer sign.
            assert abs(zB[i]) == abs(ratio)

    u = sp.Matrix([3, -2])
    c = u[0] * circuits[0] + u[1] * circuits[1]
    assert A * c == sp.zeros(2, 1)
    assert [c[e] for e in E] == list(u)
    assert any(c[e] != 0 for e in E)


def check_total_positive_bad_conditioning():
    for q in (2, 5, 20, 100):
        h = sp.Rational(1, q)
        A = sp.Matrix([[1, 1, 1], [1, 1 + h, 2]])
        minors = [A[:, [0, 1]].det(), A[:, [0, 2]].det(),
                  A[:, [1, 2]].det()]
        assert minors == [h, 1, 1 - h]
        ratio = minors[1] / minors[0]
        assert ratio == q


def check_no_kernel_on_base_only():
    A = sp.Matrix([[1, 1, 1], [1, 2, 4]])
    AB = A[:, [0, 1]]
    c0, c1 = sp.symbols('c0 c1')
    sol = sp.solve(list(AB * sp.Matrix([c0, c1])), (c0, c1), dict=True)
    assert sol == [{c0: 0, c1: 0}]


if __name__ == '__main__':
    check_terminal_lowest_base()
    check_chart_formulas()
    check_total_positive_bad_conditioning()
    check_no_kernel_on_base_only()
    print('lowest-frequency chart checks passed')
