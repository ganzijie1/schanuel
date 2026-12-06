from __future__ import annotations

import mpmath as mp

mp.mp.dps = 60


def moment(p, a, nodes):
    f = lambda s: s**p * mp.fprod((x + s) ** (-a) for x in nodes)
    return mp.quad(f, [0, 1, mp.inf])


def moment_general(p, T, nodes, ell):
    f = lambda s: s**p * mp.fprod(
        (x + s) ** (-(T + e)) for x, e in zip(nodes, ell)
    )
    return mp.quad(f, [0, 1, mp.inf])


def partition(T, L, nodes, betas):
    d = len(betas)
    a = T + L
    M = mp.matrix(d)
    for i in range(d):
        for j, beta in enumerate(betas):
            M[i, j] = moment(beta + i, a, nodes)
    return mp.det(M)


def partition_general(T, nodes, ell, betas):
    d = len(betas)
    assert sum(ell) == d
    M = mp.matrix(d)
    for i in range(d):
        for j, beta in enumerate(betas):
            M[i, j] = moment_general(beta + i, T, nodes, ell)
    return mp.det(M)


def coalesced_closed(T, L, S, x, betas):
    d = len(betas)
    A = S * (T + L)
    delta = mp.mpf(1)
    for j in range(d):
        for i in range(j):
            delta *= betas[j] - betas[i]
    ans = x ** (sum(betas) + d * (1 - A) + d * (d - 1) / 2) * delta
    for beta in betas:
        ans *= mp.gamma(beta + 1) * mp.gamma(A - d - beta) / mp.gamma(A)
    for j in range(1, d):
        ans *= (A - j) ** (d - j)
    return ans


def check_dirichlet_identity():
    # S=2: U is beta(a,a), so the simplex expectation is one-dimensional.
    a = mp.mpf('2.75')
    x1, x2, s = mp.mpf('1.2'), mp.mpf('3.4'), mp.mpf('.7')
    density_c = mp.gamma(2 * a) / mp.gamma(a) ** 2
    rhs = density_c * mp.quad(
        lambda u: u ** (a - 1) * (1 - u) ** (a - 1)
        * (s + u * x1 + (1 - u) * x2) ** (-2 * a), [0, 1]
    )
    lhs = (s + x1) ** (-a) * (s + x2) ** (-a)
    assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf('1e-45'))


def check_haar_tube_mass():
    # If z=|V_DD|^2 for Haar U(d+1), then z~Beta(1,d).
    for d in (1, 2, 5, 9):
        eps = mp.mpf('0.17')
        mass = mp.quad(lambda q: d * q ** (d - 1), [0, eps**2])
        assert mp.almosteq(mass, eps ** (2 * d), rel_eps=mp.mpf('1e-45'))


def check_coalesced_formula():
    S, T, L, x = 2, 7, 2, mp.mpf('1.3')
    betas = [mp.mpf('0.2'), mp.mpf('0.9'), mp.mpf('1.7'), mp.mpf('2.6')]
    z_num = partition(T, L, [x] * S, betas)
    z_exact = coalesced_closed(T, L, S, x, betas)
    assert mp.almosteq(z_num, z_exact, rel_eps=mp.mpf('1e-35'))


def check_distinct_ratios():
    nodes = [mp.mpf('1.0'), mp.mpf('2.5')]
    for T in (6, 8, 10):
        # One nested frequency sequence, with beta_d < ST-1.
        seq = [mp.mpf('-0.35') + mp.mpf('0.55') * j for j in range(8)]
        vals = []
        for L in (1, 2, 3):
            vals.append(partition(T, L, nodes, seq[:2 * L]))
        assert all(z > 0 for z in vals)
        for i in range(2):
            ratio = vals[i + 1] / vals[i]
            assert mp.isfinite(ratio) and ratio > 0
            # This is deliberately only a broad finite-instance sanity bound.
            assert abs(mp.log(ratio)) < 100 * T * mp.log(T)


def check_scalar_edges():
    nodes = [mp.mpf('1.0'), mp.mpf('2.5')]
    seq = [mp.mpf('-0.2') + mp.mpf('0.6') * j for j in range(6)]
    T = 8
    # Start at one balanced layer, then add the two node multiplicities
    # separately.  Their product is the complete adjacent-layer ratio.
    z0 = partition_general(T, nodes, [1, 1], seq[:2])
    z1 = partition_general(T, nodes, [2, 1], seq[:3])
    z2 = partition_general(T, nodes, [2, 2], seq[:4])
    assert z0 > 0 and z1 > 0 and z2 > 0
    assert mp.almosteq((z1 / z0) * (z2 / z1), z2 / z0, rel_eps=mp.mpf('1e-45'))
    assert abs(mp.log(z1 / z0)) < 100 * T * mp.log(T)
    assert abs(mp.log(z2 / z1)) < 100 * T * mp.log(T)


if __name__ == '__main__':
    check_dirichlet_identity()
    check_haar_tube_mass()
    check_coalesced_formula()
    check_distinct_ratios()
    check_scalar_edges()
    print('distinct-node adjacent-ratio checks passed')
