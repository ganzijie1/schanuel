from __future__ import annotations

import mpmath as mp

mp.mp.dps = 120


def full_moment(i, beta, Q):
    return mp.beta(i + beta, Q - i - beta)


def gap_moment(i, beta, Q, eps):
    z = 1 / (1 + eps)
    return mp.betainc(Q - i - beta, i + beta, 0, z, regularized=False)


def gap_probability(d, N, eps):
    theta = mp.mpf(1) / mp.sqrt(d)
    Q = N + d
    full = mp.matrix(d)
    gap = mp.matrix(d)
    for i0 in range(d):
        i = i0 + 1
        for j in range(d):
            beta = theta * j
            full[i0, j] = full_moment(i, beta, Q)
            gap[i0, j] = gap_moment(i, beta, Q, eps)
    return mp.det(gap) / mp.det(full), theta


def affine_bound(d, N, eps, theta):
    Q = N + d
    exponent = d + (1 + theta) * d * (d - 1) / 2 - Q * d
    return (1 + eps) ** exponent


def check_incomplete_beta_identity():
    Q, i, beta, eps = mp.mpf(17), 3, mp.mpf('.7'), mp.mpf('.08')
    direct = mp.quad(lambda s: s ** (i + beta - 1) * (1 + s) ** (-Q),
                     [eps, 1, mp.inf])
    exact = gap_moment(i, beta, Q, eps)
    assert mp.almosteq(direct, exact, rel_eps=mp.mpf('1e-90'))


def check_finite_determinants():
    rows = []
    for d in (2, 3, 4, 5, 6, 7, 8):
        N = 2 * d
        eps = mp.mpf(d) ** (-2)
        prob, theta = gap_probability(d, N, eps)
        bound = affine_bound(d, N, eps, theta)
        # Small negative roundoff would signal insufficient precision.
        assert 0 < prob <= 1
        assert prob <= bound * (1 + mp.mpf('1e-70'))
        rows.append((d, float(mp.log(prob)), float(mp.log(bound))))
    return rows


def check_concavity_difference():
    for theta in (mp.mpf('.1'), mp.mpf('.35'), mp.mpf('.8'), mp.mpf('1')):
        eps = mp.mpf('.07')
        scale = 1 + eps
        for u, v in ((mp.mpf('.01'), mp.mpf('.2')),
                     (mp.mpf('.3'), mp.mpf('2.0')),
                     (mp.mpf('2'), mp.mpf('9'))):
            lhs = (eps + scale * v) ** theta - (eps + scale * u) ** theta
            rhs = scale**theta * (v**theta - u**theta)
            assert lhs <= rhs


if __name__ == '__main__':
    check_incomplete_beta_identity()
    check_concavity_difference()
    table = check_finite_determinants()
    for row in table:
        print('d=%d log_gap=% .8f affine_log_bound=% .8f' % row)
    print('shrinking-theta compact-mass checks passed')
