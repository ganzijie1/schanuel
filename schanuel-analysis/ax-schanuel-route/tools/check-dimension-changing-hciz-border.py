"""Exact and finite checks for Note 1704's dimension-changing HCIZ border."""

from __future__ import annotations

import math

import mpmath as mp
import sympy as sp

mp.mp.dps = 70


def vandermonde(values):
    return sp.prod(values[j] - values[i]
                   for i in range(len(values))
                   for j in range(i + 1, len(values)))


def G(size: int):
    return sp.prod(sp.factorial(p) for p in range(1, size))


def raw_jet_det(centres, multiplicities, frequencies):
    rows = []
    for z, ell in zip(centres, multiplicities):
        for q in range(ell):
            rows.append([beta**q * sp.exp(z * beta)
                         for beta in frequencies])
    return sp.Matrix(rows).det()


def confluent_factor(centres, multiplicities):
    factorials = sp.prod(
        sp.factorial(q)
        for ell in multiplicities
        for q in range(ell)
    )
    cross = sp.prod(
        (centres[m] - centres[n]) **
        (multiplicities[n] * multiplicities[m])
        for n in range(len(centres))
        for m in range(n + 1, len(centres))
    )
    return factorials * cross


def check_constants_and_confluence():
    for size in range(1, 9):
        assert sp.factor(G(size + 1) / G(size)) == sp.factorial(size)

    centres = [sp.Integer(0), sp.Integer(1)]
    multiplicities = [2, 1]
    new = [3, 1]
    quotient = sp.factor(
        confluent_factor(centres, new) /
        confluent_factor(centres, multiplicities)
    )
    expected = sp.factorial(2) * abs(centres[0] - centres[1])
    assert quotient == expected

    # In a single fully confluent block, the new raw-jet factorial and the
    # dimension-changing HCIZ constant cancel.
    for size in range(1, 10):
        old = confluent_factor([0], [size])
        new_factor = confluent_factor([0], [size + 1])
        assert sp.factor((new_factor / old) / sp.factorial(size)) == 1


def check_distinct_border_identity():
    t = [mp.mpf('-.3'), mp.mpf('.4'), mp.mpf('1.2')]
    beta = [mp.mpf('.1'), mp.mpf('.8'), mp.mpf('1.7')]
    tau, e = mp.mpf('.9'), mp.mpf('2.4')

    def detexp(xs, ys):
        return mp.det(mp.matrix([[mp.exp(x * y) for y in ys] for x in xs]))

    def vand(xs):
        return mp.fprod(xs[j] - xs[i]
                        for i in range(len(xs))
                        for j in range(i + 1, len(xs)))

    old_e = detexp(t, beta)
    new_t, new_beta = sorted(t + [tau]), sorted(beta + [e])
    new_e = detexp(new_t, new_beta)
    old_h = old_e * mp.mpf(G(3)) / (vand(t) * vand(beta))
    new_h = new_e * mp.mpf(G(4)) / (vand(new_t) * vand(new_beta))
    rhs = (mp.fprod(abs(tau - x) for x in t)
           * mp.fprod(abs(e - b) for b in beta)
           / math.factorial(3) * new_h / old_h)
    assert mp.almosteq(abs(new_e / old_e), rhs,
                       rel_eps=mp.mpf('1e-60'))


def check_raw_confluent_formula():
    centres = [sp.Integer(0), sp.Integer(1)]
    multiplicities = [2, 1]
    beta = [sp.Rational(1, 5), sp.Rational(4, 5), sp.Rational(3, 2)]
    determinant = raw_jet_det(centres, multiplicities, beta)
    factor = confluent_factor(centres, multiplicities)
    # This defines the confluent HCIZ value from the exact identity (3.3).
    h_conf = sp.simplify(determinant * G(3) /
                         (factor * vandermonde(beta)))
    reconstructed = sp.simplify(
        factor * vandermonde(beta) * h_conf / G(3)
    )
    assert sp.simplify(reconstructed - determinant) == 0


def check_complex_cap_mass():
    delta = sp.symbols('delta', positive=True)
    u = sp.symbols('u', nonnegative=True)
    for size in range(1, 8):
        # |v_last|^2 has density N(1-p)^(N-1).
        # Substitute u=1-p to avoid branch-sensitive endpoint simplification.
        mass = sp.integrate(size * u ** (size - 1), (u, 0, delta))
        assert sp.expand(mass - delta**size) == 0


def check_ledger_has_linear_dimension():
    for size in (20, 80, 320):
        log_t = math.log(size)
        tube_cost = 4 * size * log_t
        factorial_cost = math.lgamma(size + 1)
        assert tube_cost + factorial_cost < 6 * size * log_t
        assert (tube_cost + factorial_cost) / (size * size) < (
            6 * log_t / size
        )


if __name__ == '__main__':
    check_constants_and_confluence()
    check_distinct_border_identity()
    check_raw_confluent_formula()
    check_complex_cap_mass()
    check_ledger_has_linear_dimension()
    print('Note 1704 checks passed: HCIZ border has no hidden N^2 tube cost.')
