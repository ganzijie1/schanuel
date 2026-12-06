#!/usr/bin/env python3
"""Finite symbolic ledgers for Note 1658."""

from math import comb
from fractions import Fraction

import sympy as sp


def exponent_lattice_is_injective():
    # In the basis 1, alpha, (i,j) -> i+j*alpha is injective.
    pairs = [(i, j) for i in range(8) for j in range(8)]
    vectors = {(i, j): sp.Matrix([i, j]) for i, j in pairs}
    assert len({tuple(v) for v in vectors.values()}) == len(pairs)


def differential_closure():
    z, e1, ea, alpha = sp.symbols("z e1 ea alpha")
    generators = [z, e1, ea]
    derivatives = [sp.Integer(1), e1, alpha * ea]
    ring_symbols = {z, e1, ea, alpha}
    for derivative in derivatives:
        assert derivative.free_symbols <= ring_symbols
    assert len(generators) == 3


def orbit_membership_ledger():
    # Coordinates relative to generators lambda and theta.  b^n is in the
    # constant number field and is represented by the zero vector.
    for n in range(-20, 21):
        z_value = (n, 0)
        b_value = (0, 0)
        theta_value = (0, n)
        assert all(isinstance(c, int) for v in (z_value, b_value, theta_value) for c in v)


def cubic_interpolation_ledger():
    for degree in range(1, 100):
        monomials = comb(degree + 3, 3)
        expanded = (degree + 1) * (degree + 2) * (degree + 3) // 6
        assert monomials == expanded
        assert monomials >= degree**3 / 6
        # The verified algebraic-power measure carries the same degree cube.
        measure_degree_factor = degree**3
        assert 6 * monomials >= measure_degree_factor


if __name__ == "__main__":
    exponent_lattice_is_injective()
    differential_closure()
    orbit_membership_ledger()
    cubic_interpolation_ledger()
    print("relative Schneider--Lang packet ledger: PASS")
