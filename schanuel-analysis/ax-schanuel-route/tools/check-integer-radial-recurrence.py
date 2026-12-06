#!/usr/bin/env python3
"""Exact finite checks illustrating Note 1795.

The all-order zero-set statement uses Skolem--Mahler--Lech.  Here we check
the annihilator (E-lambda)^(m+1) for q^m lambda^q and two examples of the
period/nonperiod dichotomy.
"""

import sympy as sp


def shift_difference(values, lam):
    return [sp.expand(values[i + 1] - lam * values[i])
            for i in range(len(values) - 1)]


def check_generalized_eigenvectors():
    q, lam = sp.symbols("q lam", nonzero=True)
    for degree in range(7):
        values = [sp.expand(k**degree * lam**k) for k in range(16)]
        for _ in range(degree + 1):
            values = shift_difference(values, lam)
        assert all(sp.expand(v) == 0 for v in values)


def check_examples():
    # Ratio -1 is torsion: the sequence vanishes on all even q.
    torsion = [1 - (-1)**q for q in range(1, 21)]
    assert [q for q, value in enumerate(torsion, 1) if value == 0] == list(range(2, 21, 2))

    # Distinct positive rational bases have no torsion ratio.  A short
    # exact scan sees no zeros, in agreement with the theorem.
    nonperiodic = [sp.Integer(2)**q + q * sp.Integer(3)**q
                   for q in range(1, 21)]
    assert all(value != 0 for value in nonperiodic)


if __name__ == "__main__":
    check_generalized_eigenvectors()
    check_examples()
    print("PASS: polynomial-exponential annihilators and period examples")

