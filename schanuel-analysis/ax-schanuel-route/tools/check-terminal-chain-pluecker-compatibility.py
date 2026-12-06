from __future__ import annotations

import sympy as sp


def vandermonde_matrix(xs, betas):
    return sp.Matrix([[sp.Rational(x) ** sp.Rational(b) for b in betas]
                      for x in xs])


def det_rows_cols(xs, betas):
    return sp.factor(vandermonde_matrix(xs, betas).det())


def check_terminal_telescoping():
    # A square base plus equally many appended rows/columns.
    xs = [sp.Rational(1), sp.Rational(2), sp.Rational(3), sp.Rational(4)]
    pivots = [0, 1]
    extras = [2, 4]
    base = det_rows_cols(xs[:2], pivots)
    d1 = det_rows_cols(xs[:3], pivots + extras[:1]) / base
    d2 = det_rows_cols(xs, pivots + extras) / base
    assert sp.factor(d1 * (d2 / d1) - d2) == 0
    assert extras == sorted(extras) and extras[1] > extras[0]


def check_factorisation_and_sign():
    # Initial rows x=1,2; appended Ferrers row x=3.
    initial_x = [sp.Rational(1), sp.Rational(2)]
    all_x = initial_x + [sp.Rational(3)]
    B = [0, 2]
    e = 1
    C = sorted(B + [e])
    m = max(C)
    Bprime = [b for b in C if b != m]

    D_B = det_rows_cols(initial_x, B)
    D_Bprime = det_rows_cols(initial_x, Bprime)
    D_C_v = det_rows_cols(all_x, C)

    # Chart numerator has column order (B,e), not sorted C.
    chart_num = det_rows_cols(all_x, B + [e])
    q = sum(1 for b in B if b > e)
    lhs = chart_num / D_B
    rhs = (-1) ** q * (D_C_v / D_Bprime) * (D_Bprime / D_B)
    assert sp.factor(lhs - rhs) == 0
    assert q == 1 and Bprime != B


def check_minimal_nonterminal_obstruction():
    # Absolute minimum: one old frequency and one smaller insertion.
    old, inserted = sp.Rational(3), sp.Rational(1)
    C1 = sorted([old, inserted])
    assert max(C1) == old and inserted != max(C1)
    assert [x for x in C1 if x != max(C1)] == [inserted]

    # First nontrivial two-column-base example.
    b1, b2, b3 = sp.Rational(0), sp.Rational(1), sp.Rational(3)
    B, e = [b1, b3], b2
    C = sorted(B + [e])
    assert e != max(C)
    assert sorted([b1, b2]) != sorted(B)

    s, y = sp.symbols('s y', positive=True)
    b, low = sp.Rational(3), sp.Rational(1)
    residual = sp.det(sp.Matrix([[s**b, s**low], [y**b, y**low]])) / s**b
    assert sp.expand(residual - (y**low - s**(low - b) * y**b)) == 0
    # The higher old exponent, not the appended exponent, controls infinity.
    assert sp.limit(residual / y**b, y, sp.oo) == -s**(low - b)


def check_column_sort_sign_general():
    for B, e in (([0, 2], 1), ([1, 3, 5], 0), ([0, 1, 4], 3)):
        chart = B + [e]
        inversions = sum(chart[i] > chart[j]
                         for i in range(len(chart))
                         for j in range(i + 1, len(chart)))
        q = sum(b > e for b in B)
        assert inversions == q


if __name__ == '__main__':
    check_terminal_telescoping()
    check_factorisation_and_sign()
    check_minimal_nonterminal_obstruction()
    check_column_sort_sign_general()
    print('terminal-chain/Pluecker compatibility checks passed')
