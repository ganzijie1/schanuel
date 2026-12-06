#!/usr/bin/env python3
"""Exact split/curved audit for the excess-to-Fermat--Koszul interface.

This verifies the clean derived excess line, projected p-curvature/Cartier
class, its integral boundaries for untwisted and twisted frequencies, and
the sharp contact cutoff of the ambient H^1 representative (Note 1502).
"""

from itertools import combinations, product
from math import comb, factorial

import sympy as sp
from flint import fmpz_mat


def rank_mod_p(M, p):
    a = [[int(M[i, j]) % p for j in range(M.ncols())]
         for i in range(M.nrows())]
    rank = 0
    for col in range(M.ncols()):
        pivot = next((i for i in range(rank, M.nrows()) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(M.nrows()):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q*y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == M.nrows():
            break
    return rank


def append_column(M, v):
    out = fmpz_mat(M.nrows(), M.ncols() + 1)
    for i in range(M.nrows()):
        for j in range(M.ncols()):
            out[i, j] = M[i, j]
        out[i, M.ncols()] = v[i, 0]
    return out


def divided_power_module(p, frequency):
    states = list(product(range(p), repeat=2))
    where = {a: i for i, a in enumerate(states)}
    Ds, Ns = [], []
    for direction in range(2):
        D = fmpz_mat(len(states), len(states))
        N = fmpz_mat(len(states), len(states))
        for col, a in enumerate(states):
            D[col, col] = frequency[direction]
            if a[direction]:
                lower = list(a)
                lower[direction] -= 1
                row = where[tuple(lower)]
                D[row, col] = 1
                N[row, col] = 1
        Ds.append(D)
        Ns.append(N)
    return states, where, Ds, Ns


def koszul_maps(operators):
    Q1, Q2 = operators
    n = Q1.nrows()
    delta0 = fmpz_mat(2*n, n)
    delta1 = fmpz_mat(n, 2*n)
    for i in range(n):
        for j in range(n):
            delta0[i, j] = Q1[i, j]
            delta0[n+i, j] = Q2[i, j]
            delta1[i, j] = -Q2[i, j]
            delta1[i, n+j] = Q1[i, j]
    assert delta1 * delta0 == fmpz_mat(n, n)
    return delta0, delta1


def cartier_class(where, coefficients):
    p = max(max(a) for a in where) + 1
    n = len(where)
    c = fmpz_mat(2*n, 1)
    c[where[(p-1, 0)], 0] = coefficients[0]
    c[n + where[(0, p-1)], 0] = coefficients[1]
    return c


def total_indices(T):
    return [(i, j) for i in range(T) for j in range(T-i)]


def raw_jet(beta, frequency, amplitude):
    value = 1
    for i in range(2):
        if amplitude[i] > beta[i]:
            return 0
        value *= comb(beta[i], amplitude[i]) * (
            frequency[i] ** (beta[i] - amplitude[i]))
    return value


def contact_zero(amplitude, frequency, T):
    return all(raw_jet(beta, frequency, amplitude) == 0
               for beta in total_indices(T))


def vp(n, p):
    value = 0
    while n and n % p == 0:
        value += 1
        n //= p
    return value


def monomials(n, degree):
    if n == 1:
        return [(degree,)]
    return [(first,) + tail for first in range(degree + 1)
            for tail in monomials(n - 1, degree - first)]


def degree_states(n, homological, total_degree):
    polynomial_degree = total_degree - homological
    if polynomial_degree < 0:
        return []
    return [(alpha, wedge)
            for wedge in combinations(range(n + 1), homological)
            for alpha in monomials(n, polynomial_degree)]


def degree_differential(n, homological, total_degree):
    source = degree_states(n, homological, total_degree)
    target = degree_states(n, homological - 1, total_degree)
    lookup = {state: row for row, state in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for column, (alpha, wedge) in enumerate(source):
        for position, generator in enumerate(wedge):
            if generator == n:
                continue
            beta = list(alpha)
            beta[generator] += 1
            reduced = wedge[:position] + wedge[position+1:]
            matrix[lookup[(tuple(beta), reduced)], column] += (-1)**position
    return matrix


def check_derived_excess():
    # Restricted sequence (z1,z2,0).  These are the exact Koszul matrices.
    z1, z2 = sp.symbols("z1 z2")
    d1 = sp.Matrix([[z1, z2, 0]])
    d2 = sp.Matrix([[-z2, 0, 0], [z1, 0, 0], [0, z1, z2]])
    d3 = sp.Matrix([[0], [-z2], [z1]])
    assert d1*d2 == sp.zeros(1, 3)
    assert d2*d3 == sp.zeros(3, 1)

    homology = []
    for degree in range(7):
        for h in range(4):
            current = len(degree_states(2, h, degree))
            incoming = degree_differential(2, h + 1, degree)
            outgoing = (degree_differential(2, h, degree)
                        if h else sp.zeros(0, current))
            dimension = current - outgoing.rank() - incoming.rank()
            if dimension:
                homology.append((h, degree, dimension))
    assert homology == [(0, 0, 1), (1, 1, 1)]
    return d1, d2, d3


def main():
    check_derived_excess()

    # Split conormal map and exact projected p-curvature coordinates.
    rho_split = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    assert rho_split.nullspace() == [sp.Matrix([0, 0, 1])]
    x1, x2, y1, y2, u, kappa = sp.symbols("x1 x2 y1 y2 u kappa")

    def delta(expr, direction):
        x = x1 if direction == 0 else x2
        y = y1 if direction == 0 else y2
        return sp.expand(sp.diff(expr, x) + y*sp.diff(expr, y))

    def delta_power(expr, direction, exponent):
        for _ in range(exponent):
            expr = delta(expr, direction)
        return sp.expand(expr)

    split_F = x1 - x2 - y1 + y2
    split_sub = {x1: u, x2: u, y1: 1, y2: 1}
    assert sp.expand(split_F.subs(split_sub)) == 0
    assert all(sp.expand(delta(split_F, i).subs(split_sub)) == 0
               for i in range(2))
    assert sp.Matrix([
        (delta_power(split_F, i, 5) - delta(split_F, i)).subs(split_sub)
        for i in range(2)]) == sp.Matrix([-1, 1])

    # Curved V_kappa=(u,u,1,1+kappa*u^2).  The displayed cubic is the
    # exact excess combination of its three defining equations.
    f1 = x2 - x1
    f2 = y1 - 1
    f3 = y2 - 1 - kappa*x1**2
    c1 = -(1 + kappa*x1**2)
    c2 = -(1 - 2*kappa*x1 + kappa*x1**2)
    curved_F = sp.expand(c1*f1 + c2*f2 + f3)
    curved_sub = {x1: u, x2: u, y1: 1, y2: 1 + kappa*u**2}
    assert sp.expand(curved_F.subs(curved_sub)) == 0
    assert all(sp.expand(delta(curved_F, i).subs(curved_sub)) == 0
               for i in range(2))
    curved_cofactor = sp.Matrix([
        sp.expand((-sp.diff(curved_F, x)).subs(curved_sub))
        for x in (x1, x2)])
    assert curved_cofactor.subs(u, 0) == sp.Matrix([-1, 1])
    Q_curved = sp.Matrix([
        sp.expand((delta_power(curved_F, i, 5) - delta(curved_F, i))
                  .subs(curved_sub)) for i in range(2)])
    correction = sp.simplify((Q_curved - curved_cofactor) / 5)
    assert all(sp.expand(x) == 0 for x in
               (correction - sp.Matrix([-2*kappa*(u + 1), 0])))
    assert Q_curved.subs(u, 0) == sp.Matrix([-1 - 10*kappa, 1])

    # The split characteristic-zero lift through contact p uses the
    # truncated first integral y*E_{p-1}(-x).  In the primitive integral
    # lattice its next correction has exact denominator p.
    p = 5
    E = lambda x: sum((-x)**j / sp.factorial(j) for j in range(p))
    split_pd = sp.expand(factorial(p-1) * (y1*E(x1) - y2*E(x2)))
    origin = {x1: 0, x2: 0, y1: 1, y2: 1}
    split_pd_Q = sp.Matrix([
        sp.expand((delta_power(split_pd, i, p) - delta(split_pd, i))
                  .subs(origin)) for i in range(2)])
    assert split_pd_Q == factorial(p-1) * sp.Matrix([1, -1])
    correction_pd = -sp.Rational(1, p)*y1*x1**p + sp.Rational(1, p)*y2*x2**p
    improved = sp.expand(split_pd + correction_pd)
    assert all(sp.expand(delta_power(improved, i, p).subs(origin)) == 0
               for i in range(2))
    assert all(sp.denom(c) == 1 for c in sp.Poly(split_pd, x1, x2, y1, y2).coeffs())
    assert max(sp.denom(c) for c in
               sp.Poly(improved, x1, x2, y1, y2).coeffs()) == p
    assert all(sp.denom(c) == 1 for c in
               sp.Poly(p*improved, x1, x2, y1, y2).coeffs())

    reports = []
    for frequency in [(1, 1), (2, 2)]:
        states, where, Ds, Ns = divided_power_module(p, frequency)
        Qs = [D**p - D for D in Ds]
        delta0, delta1 = koszul_maps(Qs)
        c = cartier_class(where, (-1, 1))
        assert rank_mod_p(delta1 * c, p) == 0

        # The projected p-curvature vector (-1,1) gives a nonzero H^1 class:
        # it is a cycle and is not a boundary modulo p.
        assert rank_mod_p(delta1, p) == len(states) - 1
        rank_boundary = rank_mod_p(delta0, p)
        assert rank_mod_p(append_column(delta0, c), p) == rank_boundary + 1

        boundary = delta1 * c
        q = frequency[0]**p - frequency[0]
        expected = fmpz_mat(len(states), 1)
        expected[where[(p-1, 0)], 0] = q
        expected[where[(0, p-1)], 0] = q
        assert boundary == expected
        if frequency == (1, 1):
            assert q == 0
            exact_valuation = "infinity (zero boundary)"
        else:
            assert vp(q, p) == 1
            divided = fmpz_mat([[int(boundary[i, 0]) // p]
                                for i in range(boundary.nrows())])
            assert rank_mod_p(divided, p) == 1
            exact_valuation = 1
        reports.append((frequency, q, exact_valuation))

    # The Cartier representatives have exact total contact p-1.  Hence the
    # excess comparison reaches K_{p-1} coefficientwise, but not K_p.
    for amplitude in [(p-1, 0), (0, p-1)]:
        assert contact_zero(amplitude, (2, 2), p-1)
        assert not contact_zero(amplitude, (2, 2), p)

    # The curved cofactor gives the same nonzero class at the base point.
    # Its polynomial excess representative has degree three and height
    # max(1,|kappa|); its integral Q-boundary is primitive modulo 5.
    for curvature in [-2, -1, 0, 1, 3]:
        values = curved_cofactor.subs({u: 0, kappa: curvature})
        assert values == sp.Matrix([-1, 1])
        assert int(Q_curved[0].subs({u: 0, kappa: curvature})) % 5 == 4
    assert sp.Poly(curved_F, x1, x2, y1, y2).total_degree() == 3

    print("PASS: clean derived intersection has H0=Z and H1=L_exc")
    print("PASS: split/curved projected p-curvature vector is (-1,1) at the base point")
    print("PASS: curved integral Q differs from the cofactor by 5*(-2*kappa*(u+1),0)")
    print("PASS: primitive contact-5 excess lift needs exact denominator 5 at contact 6")
    print("PASS: Cartier comparison is nonzero mod 5; integral boundaries", reports)
    print("PASS: target H1 representative has exact contact 4, not contact 5")
    print("PASS: curved excess representative has ambient degree three")


if __name__ == "__main__":
    main()
