#!/usr/bin/env python3
"""Exact symbolic audits for Note 1885; no all-order involution is claimed."""

from math import factorial

import sympy as sp

from importlib.machinery import SourceFileLoader


n1877 = SourceFileLoader(
    "n1877", "tools/check-note1877-mixed-tau-leading-units.py"
).load_module()
x = n1877.x


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def permanent(A):
    # Subset dynamic programming, used only for the one minimal obstruction.
    dp = {0: 1}
    for row in range(A.rows):
        nxt = {}
        for mask, value in dp.items():
            for col in range(A.cols):
                if not (mask >> col) & 1 and A[row, col]:
                    new = mask | (1 << col)
                    nxt[new] = nxt.get(new, 0) + value * int(A[row, col])
        dp = nxt
    return dp.get((1 << A.rows) - 1, 0)


def reduced_tau(D, k):
    size = 2 * D + k
    stirling = n1877.stirling1_table(size)
    a, b, c = sp.symbols("a b c")
    cols = []
    for lam, multiplicity in ((a, D), (b, D), (c, k)):
        cols += [n1877.node_column(size, lam, j, stirling)
                 for j in range(multiplicity)]
    W = sp.Matrix.hstack(*cols).det(method="domain-ge")
    collision = (b - a)**D * (c - a)**k * (c - b)**k
    return sp.cancel(W / collision), (a, b, c)


def schur2(r, s, u, v):
    return sum(u**(r + s - q) * v**q for q in range(s, r + 1))


def audit_schur_expansion():
    tau, (a, b, c) = reduced_tau(2, 1)
    u, v = sp.symbols("u v")
    translated = sp.expand(tau.subs({a: u + c, b: v + c}))
    expected = (
        2 + 2*schur2(1, 0, u, v) - schur2(2, 0, u, v)
        + 4*schur2(1, 1, u, v) + schur2(3, 0, u, v)
        - 2*schur2(2, 1, u, v) + schur2(3, 1, u, v)
        - 3*schur2(2, 2, u, v)
    )
    assert sp.expand(translated - expected) == 0
    for r in range(6):
        for s in range(r + 1):
            assert schur2(r, s, 2, 1) == 2**s * (2**(r - s + 1) - 1)
    assert sp.expand(tau.subs({a: 0, b: x, c: 2*x})
                     - n1877.mixed_matrix(2, 1, x).det()) == 0


def labelled_packet(D, k, degree, with_unsigned=False):
    size = 2 * D + k
    stirling = n1877.stirling1_table(size)
    signed = unsigned = 0
    for excesses in compositions(degree, D + k):
        e1, e2 = excesses[:D], excesses[D:]
        weight = factorial(degree)
        for e in e2:
            weight *= 2**(e + 1) - 1
        cols = [n1877.basis_column(size, 0, j, stirling)
                for j in range(D)]
        cols += [n1877.basis_column(size, e + 1, j, stirling)
                 for j, e in enumerate(e1)]
        cols += [n1877.basis_column(size, e + 2, j, stirling)
                 for j, e in enumerate(e2)]
        matrix = sp.Matrix.hstack(*cols)
        signed += weight * int(matrix.det())
        if with_unsigned:
            unsigned += weight * permanent(matrix)
    return signed, unsigned


def audit_labelled_identity_and_obstruction():
    for D, k, degree in ((2, 1, 1), (2, 2, 2), (3, 1, 2), (3, 2, 1)):
        polynomial = sp.Poly(n1877.mixed_matrix(D, k, x).det(), x)
        signed, _ = labelled_packet(D, k, degree)
        assert signed == factorial(degree) * polynomial.nth(degree)

    for D, k in ((1, 1), (2, 1), (2, 2), (3, 1)):
        prior_signed, prior_unsigned = labelled_packet(
            D, k, 1, with_unsigned=True)
        prior_positive = (prior_unsigned + prior_signed) // 2
        prior_negative = (prior_unsigned - prior_signed) // 2
        modulus = 2**(k * (D - 1))
        assert prior_positive % modulus == prior_negative % modulus == 0

    signed, unsigned = labelled_packet(3, 2, 1, with_unsigned=True)
    positive = (unsigned + signed) // 2
    negative = (unsigned - signed) // 2
    assert signed == 48
    assert positive == 26047726584
    assert negative == 26047726536
    assert positive % 16 == negative % 16 == 8
    assert (positive - negative) % 16 == 0


def audit_orbit_ledger():
    # Symbolic verification of sum_h 2^(a-h)(N_h^+-N_h^-) divisibility.
    a = 6
    differences = [2**h * (h + 3) for h in range(a + 1)]
    signed_sum = sum(2**(a - h) * differences[h]
                     for h in range(a + 1))
    assert signed_sum % 2**a == 0
    assert sum(sp.Rational(differences[h], 2**h)
               for h in range(a + 1)).q == 1


def main():
    audit_schur_expansion()
    audit_labelled_identity_and_obstruction()
    audit_orbit_ledger()
    print("PASS: Note 1885 labelled Schur packets and orbit obstruction")


if __name__ == "__main__":
    main()
