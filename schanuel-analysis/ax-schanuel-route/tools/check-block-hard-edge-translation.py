from __future__ import annotations

import math
import random

import mpmath as mp

mp.mp.dps = 50


def vand(xs):
    return mp.fprod(xs[j] - xs[i] for i in range(len(xs)) for j in range(i + 1, len(xs)))


def alt(xs, beta):
    return mp.det(mp.matrix([[mp.mpf(x) ** b for b in beta] for x in xs]))


def weight(x, nodes, q):
    return mp.fprod((x + z) ** (-a) for z, a in zip(nodes, q))


def density(xs, beta, nodes, q):
    return vand(xs) * alt(xs, beta) * mp.fprod(weight(x, nodes, q) for x in xs)


def log_compression(y, r, a):
    old = list(y) + list(r)
    new = [x + a for x in y] + list(r)
    return vand([mp.log(x) for x in old]) / vand([mp.log(x) for x in new])


def check_exact_block_bound():
    y = [mp.mpf('.05'), mp.mpf('.13')]
    r = [mp.mpf('1.0'), mp.mpf('2.2')]
    eps, a = mp.mpf('.15'), mp.mpf('.3')
    beta = [mp.mpf('0'), mp.mpf('.4'), mp.mpf('1.1'), mp.mpf('2.0')]
    nodes, q = [mp.mpf('1.2'), mp.mpf('2.5')], [mp.mpf('5'), mp.mpf('6')]
    old, new = y + r, [x + a for x in y] + r
    ratio = density(old, beta, nodes, q) / density(new, beta, nodes, q)
    k, d, Q, xm = len(y), len(old), sum(q), min(nodes)
    rhs = 2 ** (k * (d - k)) * mp.e ** (k * Q * a / xm) * log_compression(y, r, a)
    assert ratio <= rhs


def check_regular_layer():
    T, A, K = 1000, 2, 3
    eps, a = mp.mpf('1e-3'), mp.mpf('2e-3')
    y = [eps * T ** (-A), eps * T ** (-A) + 2 * eps * T ** (-A)]
    r = [6 * eps, mp.mpf('1.0'), mp.mpf('10.0')]
    c = log_compression(y, r, a)
    k, d = len(y), len(y) + len(r)
    upper_log = (k * (k - 1) / 2) * (A * math.log(T) + math.log(3))
    upper_log += k * (d - k) * (math.log(math.log(T)) + 10 + math.log(A + K + 1))
    assert mp.log(c) <= upper_log


def check_hciz_coordinate_sign():
    beta = [0.0, 0.3, 1.2, 2.7]
    for _ in range(1000):
        e = [-math.log(max(random.random(), 1e-15)) for _ in beta]
        p = [v / sum(e) for v in e]
        derivative = sum(x * b for x, b in zip(p, beta))
        assert beta[0] <= derivative <= beta[-1]


def check_counterexample():
    a, h = mp.mpf('0.7'), mp.mpf('0.35')
    values = []
    for power in (3, 5, 7, 9):
        rho = mp.mpf(10) ** (-power)
        exact = ((2 ** h - 1) * rho**h
                 / ((a + 2 * rho) ** h - (a + rho) ** h))
        scaled = exact / rho ** (h - 1)
        target = (2 ** h - 1) / (h * a ** (h - 1))
        values.append(exact)
        assert abs(scaled / target - 1) < mp.mpf(10) ** (-(power - 1))
    assert values == sorted(values)


def check_deep_dilation():
    T, A = mp.mpf('100'), 2
    lam = T**A
    eps = mp.mpf('.01')
    y = [eps / lam * mp.mpf('.2'), eps / lam * mp.mpf('.7')]
    r = [6 * eps, mp.mpf('1.0')]
    for yi in y:
        for rj in r:
            ratio = mp.log(rj / yi) / mp.log(rj / (lam * yi))
            assert ratio <= 1 + A * mp.log(T) / mp.log(6)
    # Internal logarithmic Vandermonde is invariant under common scaling.
    assert mp.almosteq(vand([mp.log(x) for x in y]),
                       vand([mp.log(lam * x) for x in y]))


if __name__ == '__main__':
    check_exact_block_bound()
    check_regular_layer()
    check_hciz_coordinate_sign()
    check_counterexample()
    check_deep_dilation()
    print('block hard-edge translation checks passed')
