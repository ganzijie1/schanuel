#!/usr/bin/env python3
"""Checks for Note 1681: the fixed-depth two-centre Schur tower."""

import math
import mpmath as mp
import sympy as sp

mp.mp.dps = 60


def falling(a, q):
    out = mp.mpf(1)
    for j in range(q):
        out *= a - j
    return out


def confluent_dd(beta, knots):
    q = len(knots)
    tab = [[mp.mpf(0) for _ in range(q)] for _ in range(q)]
    for i, x in enumerate(knots):
        tab[i][0] = x ** beta
        for j in range(1, i + 1):
            if knots[i] == knots[i - j]:
                tab[i][j] = falling(beta, j) * x ** (beta - j) / math.factorial(j)
            else:
                tab[i][j] = (tab[i][j - 1] - tab[i - 1][j - 1]) / (knots[i] - knots[i - j])
    return tab[-1][-1]


def r_integral(x1, x2, T, k, n, beta):
    N = 2 * T
    an = mp.gamma(N + 1) / (mp.gamma(N - beta) * mp.gamma(beta + 1))
    f = lambda s: (s ** beta / ((x1 + s) ** T * (x2 + s) ** T)
                   / ((x1 if n == 1 else x2) + s) ** (k + 1))
    return ((-1) ** k) * an * mp.quad(f, [0, 1, mp.inf])


def check_stieltjes():
    x1, x2, T = mp.mpf('1.2'), mp.mpf('2.3'), 3
    N = 2 * T
    for beta in [mp.mpf('.4'), mp.mpf('2.3'), mp.mpf('5.2')]:
        cN = falling(beta, N) / math.factorial(N)
        for k in range(3):
            for n in (1, 2):
                knots = ([x1] * (T + k + 1) + [x2] * T if n == 1
                         else [x1] * T + [x2] * (T + k + 1))
                lhs = confluent_dd(beta, knots) / cN
                rhs = r_integral(x1, x2, T, k, n, beta)
                assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf('1e-40'), abs_eps=mp.mpf('1e-40'))


def check_cauchy():
    for L in (1, 2, 3):
        xs = [sp.Rational(2), sp.Rational(5)]
        ss = [sp.Rational(2 * a + 1, 3) for a in range(2 * L)]
        rows = []
        for x in xs:
            for k in range(L):
                rows.append([(x + s) ** (-k - 1) for s in ss])
        lhs = abs(sp.factor(sp.det(sp.Matrix(rows))))
        vand = sp.prod(ss[j] - ss[i] for i in range(2 * L) for j in range(i + 1, 2 * L))
        rhs = ((xs[1] - xs[0]) ** (L * L) * vand /
               sp.prod((x + s) ** L for x in xs for s in ss))
        assert sp.factor(lhs - rhs) == 0


def check_beta_collocation():
    t, T, R = sp.symbols('t T R', positive=True)
    fs = [
        2 * (1 - t), 2 * t,
        2 * (1 - t) * (2 * T - (T - 1) / t) / ((T + 1) * R),
        2 * t * (2 * T * t - (T + 1)) / ((T + 1) * R * (1 - t)),
    ]
    basis = [1, t, 1 / t, 1 / (1 - t)]
    coeff = []
    aa = sp.symbols('a0:4')
    for f in fs:
        num = sp.together(f - sum(a * b for a, b in zip(aa, basis))).as_numer_denom()[0]
        sol = sp.solve(sp.Poly(num, t).coeffs(), aa, dict=True)[0]
        coeff.append([sol[a] for a in aa])
    detc = sp.factor(sp.Matrix(coeff).det())
    assert sp.factor(detc + 16 * (T - 1) ** 2 / (R ** 2 * (T + 1) ** 2)) == 0


def check_l2_bound():
    x1, x2, T = mp.mpf(1), mp.mpf(2), 2
    N = 2 * T
    betas = [mp.mpf('.3'), mp.mpf('1.1'), mp.mpf('2.2'), mp.mpf('3.4')]
    mat = mp.matrix(4, 4)
    row = 0
    for n in (1, 2):
        for k in (0, 1):
            for j, beta in enumerate(betas):
                mat[row, j] = r_integral(x1, x2, T, k, n, beta)
            row += 1
    lhs = abs(mp.det(mat))
    delta = mp.fprod(betas[j] - betas[i] for i in range(4) for j in range(i + 1, 4))
    rhs = ((x2 - x1) ** 4 * delta * mp.fprod(N - b for b in betas) /
           (mp.mpf(192) * 8 ** 6 * (x2 + 8) ** (8 * T + 16)))
    assert lhs > rhs > 0
    for b in betas:
        A = mp.gamma(N + 1) / (mp.gamma(N - b) * mp.gamma(b + 1))
        assert A >= N - b


def check_beta_prime_model():
    b, A = sp.symbols('b A')
    for d in range(1, 7):
        polys = [
            sp.rf(b + 1, i) * sp.rf(A - d - b, d - i - 1)
            for i in range(d)
        ]
        coeff = sp.Matrix([
            [sp.Poly(p, b).coeff_monomial(b ** j) for j in range(d)]
            for p in polys
        ])
        expected = sp.prod((A - j) ** (d - j) for j in range(1, d))
        assert sp.factor(coeff.det() - expected) == 0

    # Direct moment determinant versus the closed product.
    d, N, x = 4, 7, mp.mpf('1.7')
    A0 = N + d
    betas = [mp.mpf('.4'), mp.mpf('1.3'), mp.mpf('3.2'), mp.mpf('5.1')]
    moments = mp.matrix(d, d)
    for i in range(d):
        for j, beta in enumerate(betas):
            moments[i, j] = (x ** (beta + i - A0 + 1) *
                             mp.gamma(beta + i + 1) *
                             mp.gamma(A0 - beta - i - 1) / mp.gamma(A0))
    lhs = mp.det(moments)
    vand = mp.fprod(betas[j] - betas[i]
                    for i in range(d) for j in range(i + 1, d))
    middle = mp.fprod((N + r) ** r for r in range(1, d))
    rhs = (x ** (mp.fsum(betas) - d * N - d * (d - 1) / 2) * vand *
           middle * mp.fprod(mp.gamma(beta + 1) * mp.gamma(N - beta) /
                             mp.gamma(N + d) for beta in betas))
    assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf('1e-45'))


def main():
    check_stieltjes()
    check_cauchy()
    check_beta_collocation()
    check_l2_bound()
    check_beta_prime_model()
    print('two-centre Schur tower checks: PASS')


if __name__ == '__main__':
    main()
