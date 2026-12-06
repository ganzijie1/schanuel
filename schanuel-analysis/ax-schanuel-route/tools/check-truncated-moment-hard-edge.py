from __future__ import annotations

import math
import random

import mpmath as mp

mp.mp.dps = 45


def weight(s, nodes, q):
    return mp.fprod((s + x) ** (-a) for x, a in zip(nodes, q))


def moment(a, lo, hi, nodes, q):
    f = lambda s: s**a * weight(s, nodes, q)
    if hi == mp.inf:
        return mp.quad(f, [lo, 1, mp.inf]) if lo < 1 else mp.quad(f, [lo, mp.inf])
    return mp.quad(f, [lo, hi])


def det_moment(beta, lo, hi, nodes, q):
    d = len(beta)
    M = mp.matrix(d)
    for i in range(d):
        for j in range(d):
            M[i, j] = moment(i + beta[j], lo, hi, nodes, q)
    return mp.det(M)


def direct_d2(beta, lo, hi, nodes, q):
    b0, b1 = beta

    def inner(v):
        return mp.quad(
            lambda u: (v - u) * (u**b0 * v**b1 - u**b1 * v**b0)
            * weight(u, nodes, q) * weight(v, nodes, q),
            [lo, v],
        )

    return mp.quad(inner, [lo, hi])


def alternant(vals, beta):
    return mp.det(mp.matrix([[mp.mpf(x) ** b for b in beta] for x in vals]))


def conditional(y, rest, beta, nodes, q):
    vals = [mp.mpf(y)] + list(map(mp.mpf, rest))
    vand = mp.fprod(vals[j] - vals[i] for i in range(len(vals)) for j in range(i + 1, len(vals)))
    return vand * alternant(vals, beta) * mp.fprod(weight(x, nodes, q) for x in vals)


def check_andreief():
    nodes = [mp.mpf('1.1'), mp.mpf('2.3')]
    q = [mp.mpf('4.2'), mp.mpf('3.8')]
    beta = [mp.mpf('0.2'), mp.mpf('1.1')]
    lo, hi = mp.mpf('.07'), mp.mpf('4.0')
    assert mp.almosteq(det_moment(beta, lo, hi, nodes, q),
                       direct_d2(beta, lo, hi, nodes, q), rel_eps=mp.mpf('1e-30'))


def check_separated_ratio():
    nodes = [mp.mpf('1.0'), mp.mpf('2.4')]
    q = [mp.mpf('6.0'), mp.mpf('7.0')]
    beta = [mp.mpf('0.0'), mp.mpf('.45'), mp.mpf('1.7')]
    rest = [mp.mpf('1.5'), mp.mpf('4.0')]
    xminus, Q = min(nodes), sum(q)
    for y in (mp.mpf('.01'), mp.mpf('.08'), mp.mpf('.2')):
        z = mp.mpf('.6')
        lhs = conditional(y, rest, beta, nodes, q) / conditional(z, rest, beta, nodes, q)
        rhs = (2 ** (len(beta) - 1) * mp.e ** (Q * z / xminus)
               * (1 + mp.log(z / y) / mp.log(2)) ** (len(beta) - 1)
               * (y / z) ** beta[0])
        assert lhs <= rhs

    # Check the repaired anti-concentration step on [2 eps, 3 eps]
    # and the resulting integrated comparison.  This is a finite sanity
    # check; the note gives the symbolic derivative proof.
    eps = mp.mpf('.1')
    assert rest[0] >= 6 * eps
    z0 = mp.mpf('2.5') * eps
    derivative_bound = ((len(beta) - 1) / (rest[0] - 3 * eps)
                        + (len(beta) - 1) / (2 * eps * mp.log(rest[0] / (3 * eps)))
                        + beta[-1] / (2 * eps) + Q / xminus)
    h = mp.mpf('1e-6')
    for z in (2 * eps, z0, 3 * eps):
        numerical = abs((mp.log(conditional(z + h, rest, beta, nodes, q))
                         - mp.log(conditional(z - h, rest, beta, nodes, q))) / (2 * h))
        assert numerical <= derivative_bound
    bad = mp.quad(lambda y: conditional(y, rest, beta, nodes, q), [0, eps])
    good = mp.quad(lambda z: conditional(z, rest, beta, nodes, q), [2 * eps, 3 * eps])
    coarse = mp.e ** (20 * len(beta) * mp.log(len(beta) + 1)
                      + 5 * beta[-1] + 4 * Q * eps / xminus)
    assert bad <= coarse * good


def check_log_moment_bound():
    A, B = mp.mpf('1.7'), mp.mpf('1.3')
    for m in range(0, 9):
        val = mp.quad(lambda u: (A + B * abs(mp.log(u))) ** m, [0, 1])
        bound = mp.e ** (A / B) * B**m * mp.factorial(m)
        assert val <= bound


def check_hciz_derivative_interval():
    # A diagonal entry of U B U* is a convex combination of eigenvalues.
    beta = [0.1, 0.7, 2.0, 3.4]
    for _ in range(1000):
        e = [-math.log(max(random.random(), 1e-15)) for _ in beta]
        weights = [x / sum(e) for x in e]
        diagonal = sum(a * b for a, b in zip(weights, beta))
        assert beta[0] <= diagonal <= beta[-1]


if __name__ == '__main__':
    check_andreief()
    check_separated_ratio()
    check_log_moment_bound()
    check_hciz_derivative_interval()
    print('truncated-moment hard-edge checks passed')
