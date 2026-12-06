from __future__ import annotations

import mpmath as mp
import sympy as sp

mp.mp.dps = 80


def vand(xs):
    return mp.fprod(xs[j] - xs[i] for i in range(len(xs)) for j in range(i + 1, len(xs)))


def expdet(t, beta):
    return mp.det(mp.matrix([[mp.e ** (x * b) for b in beta] for x in t]))


def hciz_reduced(t, beta):
    return expdet(t, beta) / (vand(t) * vand(beta))


def hermite_det(z, T, beta):
    rows = []
    for x in z:
        for q in range(T):
            rows.append([(b**q) * mp.e ** (x * b) for b in beta])
    return mp.det(mp.matrix(rows))


def check_vandermonde_replacement():
    beta = list(map(sp.Rational, [0, 2, 5, 9]))
    k, e = 1, sp.Rational(13)
    bp = sorted(beta[:k] + beta[k + 1:] + [e])
    lhs = sp.prod(bp[j] - bp[i] for i in range(4) for j in range(i + 1, 4))
    lhs /= sp.prod(beta[j] - beta[i] for i in range(4) for j in range(i + 1, 4))
    rhs = sp.prod(abs(e - beta[j]) / abs(beta[k] - beta[j])
                  for j in range(4) if j != k)
    assert sp.factor(lhs - rhs) == 0


def check_hciz_gradient_interval():
    t = [mp.mpf('-.4'), mp.mpf('.2'), mp.mpf('1.1')]
    beta = [mp.mpf('.1'), mp.mpf('.8'), mp.mpf('1.9')]
    h = mp.mpf('1e-7')
    for k in range(3):
        bp, bm = beta[:], beta[:]
        bp[k] += h
        bm[k] -= h
        grad = (mp.log(hciz_reduced(t, sorted(bp)))
                - mp.log(hciz_reduced(t, sorted(bm)))) / (2 * h)
        assert t[0] - mp.mpf('1e-8') <= grad <= t[-1] + mp.mpf('1e-8')


def check_confluent_ratio():
    z, T = [mp.mpf('0'), mp.mpf('.7')], 2
    beta = [mp.mpf('.1'), mp.mpf('.6'), mp.mpf('1.3'), mp.mpf('2.2')]
    bp = [beta[0], beta[2], beta[3], mp.mpf('3.1')]
    target = hermite_det(z, T, bp) / hermite_det(z, T, beta)
    errors = []
    for eps in (mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4')):
        t = [z[0], z[0] + eps, z[1], z[1] + eps]
        ratio = expdet(t, bp) / expdet(t, beta)
        errors.append(abs(ratio / target - 1))
    assert errors[2] < errors[1] < errors[0]
    assert errors[2] < mp.mpf('1e-3')


def check_column_order_sign():
    beta = [0, 2, 5, 9]
    k, e = 1, 13
    chart = beta[:]
    chart[k] = e
    inversions = sum(chart[i] > chart[j]
                     for i in range(len(chart)) for j in range(i + 1, len(chart)))
    # e crosses the N-1-k larger-position columns when sorted to the end.
    assert inversions == len(beta) - 1 - k


def check_pivot_factor_cost():
    N = 8
    b, e = mp.mpf('8.4'), mp.mpf('11.7')
    Pb = mp.fprod(b - p for p in range(N))
    Pe = mp.fprod(e - p for p in range(N))
    direct = mp.log(abs(Pb / Pe))
    summed = mp.fsum(mp.log(abs(b - p)) - mp.log(abs(e - p)) for p in range(N))
    assert mp.almosteq(direct, summed, rel_eps=mp.mpf('1e-70'))


if __name__ == '__main__':
    check_vandermonde_replacement()
    check_hciz_gradient_interval()
    check_confluent_ratio()
    check_column_order_sign()
    check_pivot_factor_cost()
    print('confluent HCIZ conditioning checks passed')
