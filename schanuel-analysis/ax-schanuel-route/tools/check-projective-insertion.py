from __future__ import annotations

import random

import mpmath as mp

mp.mp.dps = 60


def alt(xs, beta):
    return mp.det(mp.matrix([[mp.mpf(x) ** b for b in beta] for x in xs]))


def weight(y, nodes, q):
    return mp.fprod((x + y) ** (-e) for x, e in zip(nodes, q))


def insertion_original(s, beta, gamma, nodes, q, n):
    a = nodes[n]
    den = alt(s, beta)

    def integrand(y):
        ordinary = mp.fprod(abs(y - x) for x in s)
        residual = abs(alt(list(s) + [y], list(beta) + [gamma]) / den)
        return ordinary * residual * weight(y, nodes, q) / (a + y)

    prefactor = mp.fprod(1 / (a + x) for x in s)
    return prefactor * mp.quad(integrand, [0, 1, mp.inf])


def insertion_projective(s, beta, gamma, nodes, q, n):
    a = nodes[n]
    N = sum(q) - len(s)
    den = alt(s, beta)
    r = [x / (a + x) for x in s]

    def integrand(z):
        y = a * z / (1 - z)
        p = mp.fprod(abs(z - x) for x in r)
        node_weight = mp.fprod((x * (1 - z) + a * z) ** (-e)
                               for x, e in zip(nodes, q))
        residual = abs(alt(list(s) + [y], list(beta) + [gamma]) / den)
        return p * (1 - z) ** (N - 1) * node_weight * residual

    return mp.quad(integrand, [0, mp.mpf('.5'), mp.mpf('.9'), 1])


def check_projective_identity():
    s = [mp.mpf('.2'), mp.mpf('1.1')]
    beta = [mp.mpf('.1'), mp.mpf('.8')]
    gamma = mp.mpf('1.7')
    nodes = [mp.mpf('1.0'), mp.mpf('2.3')]
    q = [mp.mpf('4'), mp.mpf('5')]
    lhs = insertion_original(s, beta, gamma, nodes, q, 0)
    rhs = insertion_projective(s, beta, gamma, nodes, q, 0)
    assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf('1e-40'))


def check_consecutive_residual():
    for d in range(1, 6):
        s = [mp.mpf(j + 1) / (d + 2) for j in range(d)]
        y = mp.mpf('1.7')
        quotient = alt(s + [y], list(range(d + 1))) / alt(s, list(range(d)))
        expected = mp.fprod(y - x for x in s)
        assert mp.almosteq(quotient, expected, rel_eps=mp.mpf('1e-50'))


def check_monic_muntz_residual():
    s = [mp.mpf('.3'), mp.mpf('.8'), mp.mpf('1.4')]
    beta = [mp.mpf('.1'), mp.mpf('.6'), mp.mpf('1.2')]
    gamma = mp.mpf('2.1')
    den = alt(s, beta)
    for x in s:
        assert abs(alt(s + [x], beta + [gamma]) / den) < mp.mpf('1e-50')
    for y in (mp.mpf('20'), mp.mpf('100'), mp.mpf('500')):
        residual = alt(s + [y], beta + [gamma]) / den
        assert abs(residual / y**gamma - 1) < mp.mpf('.25')


def check_polynomial_l1_bound():
    ell = mp.mpf('.4')
    left = mp.mpf('.2')
    for d in range(1, 8):
        for _ in range(5):
            roots = [mp.mpf(random.random()) for _ in range(d)]
            f = lambda z: mp.fprod(abs(z - r) for r in roots)
            integral = mp.quad(f, [left, left + ell])
            bound = ell / (4 * d * d) * (ell / 4) ** d
            assert integral >= bound


if __name__ == '__main__':
    check_projective_identity()
    check_consecutive_residual()
    check_monic_muntz_residual()
    check_polynomial_l1_bound()
    print('projective insertion checks passed')
