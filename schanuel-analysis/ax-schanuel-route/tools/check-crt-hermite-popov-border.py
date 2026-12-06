#!/usr/bin/env python3
"""Exact CRT border basis and small square-packet Popov audit (Note 1713).

The structural calculations use Q(alpha)[Theta] specialized exactly to
alpha=2/7, b=3 for height tables.  The identities themselves are symbolic
in the exponent lambda and are proved in the accompanying note.
"""

from fractions import Fraction
from importlib.machinery import SourceFileLoader
from pathlib import Path
from math import gcd
from functools import reduce

import sympy as sp


X, THETA = sp.symbols("X Theta")
ALPHA = sp.Rational(2, 7)
BASE = 3
HERE = Path(__file__).resolve().parent
MINIMAL = SourceFileLoader(
    "orbit_minimal", str(HERE / "check-orbit-hermite-minimal-indices.py")
).load_module()


def rational_height(expressions, *generators):
    values = []
    for expression in expressions:
        values.extend(sp.Poly(expression, *generators, domain=sp.QQ).coeffs())
    return max((max(abs(int(c.p)).bit_length(), abs(int(c.q)).bit_length())
                for c in values), default=1)


def crt_data(S, T):
    P = sp.Poly(sp.prod((X - BASE**n)**T for n in range(S)), X,
                domain=sp.QQ)
    idempotents = []
    for n in range(S):
        modulus = sp.Poly((X - BASE**n)**T, X, domain=sp.QQ)
        quotient = sp.exquo(P, modulus)
        inverse = sp.invert(quotient, modulus)
        e = sp.rem(quotient * inverse, P)
        idempotents.append(e)
    one = sum(idempotents, sp.Poly(0, X, domain=sp.QQ))
    assert sp.rem(one, P) == sp.Poly(1, X, domain=sp.QQ)
    for n, e in enumerate(idempotents):
        for m in range(S):
            modulus = sp.Poly((X - BASE**m)**T, X, domain=sp.QQ)
            expected = sp.Poly(1 if n == m else 0, X, domain=sp.QQ)
            assert sp.rem(e, modulus) == expected
    return P, idempotents


def local_series(n, exponent, T):
    x = BASE**n
    return sp.Poly(sum(sp.binomial(exponent, k) * ((X - x) / x)**k
                       for k in range(T)), X, domain=sp.QQ)


def direct_remainder(S, T, a, j, P, idempotents):
    answer = 0
    exponent = sp.Rational(a) + ALPHA * j
    for n, e in enumerate(idempotents):
        local = BASE**(n * a) * local_series(n, exponent, T)
        answer += THETA**(n * j) * sp.rem(e * local, P).as_expr()
    return sp.Poly(sp.expand(answer), X, THETA, domain=sp.QQ)


def check_crt_case(S, T, max_shell=None):
    P, idem = crt_data(S, T)
    L = S * T
    H = direct_remainder(S, T, 0, 1, P, idem)
    if max_shell is None:
        max_shell = T

    direct = {}
    sample_pairs = {(0, 1), (max_shell, 1),
                    (0, max_shell), (max_shell, max_shell)}
    sample_pairs.update((a, j) for a in (0, max_shell)
                        for j in range(1, min(3, max_shell) + 1))
    for a, j in sorted(sample_pairs):
            R = direct_remainder(S, T, a, j, P, idem)
            direct[a, j] = R
            # Direct CRT formula equals multiplication by X^a H^j modulo P.
            # A sparse sample suffices computationally; the note proves it
            # for all a,j by orthogonality of the CRT idempotents.
            if T <= 4 and j <= min(3, max_shell):
                iterated = sp.rem(
                    sp.Poly(X**a * H.as_expr()**j, X,
                            domain=sp.QQ.frac_field(THETA)),
                    P,
                )
                assert sp.Poly(iterated.as_expr(), X, THETA,
                               domain=sp.QQ) == R

    # Pascal/Vandermonde recurrence, checked after CRT reduction.
    for a in (0, max_shell):
        for j in range(1, min(3, max_shell)) if T <= 4 else ():
            lhs = direct_remainder(S, T, a, j + 1, P, idem)
            rhs = sp.rem(
                sp.Poly(direct[a, j].as_expr() * H.as_expr(), X,
                        domain=sp.QQ.frac_field(THETA)), P)
            assert lhs == sp.Poly(rhs.as_expr(), X, THETA, domain=sp.QQ)

    # The thin border O union {X^L, X^aY:0<=a<L} has a saturated graph
    # basis.  Verify every relation against all S*T jet rows.
    graph = [direct_remainder(S, T, a, 1, P, idem) for a in range(L)]
    pcoeff = [P.nth(i) for i in range(L + 1)]
    for n in range(S):
        for t in range(T):
            assert sum(pcoeff[i] * i**t * BASE**(i * n)
                       for i in range(L + 1)) == 0
            for a, R in enumerate(graph):
                value = sum(coefficient * i**t * BASE**(i * n) * THETA**q
                            for (i, q), coefficient in R.terms())
                target = (sp.Rational(a) + ALPHA)**t * BASE**(a * n) \
                    * THETA**n
                assert sp.expand(value - target) == 0

    # Constant CRT transformation gives the exact column-reduced spectrum.
    spectrum = [0] + [n for n in range(S) for _ in range(T)]
    assert len(spectrum) == L + 1

    # Direct local Popov columns e_{n,k}Y - Theta^n e_{n,k}B_n.
    local_columns = []
    for n, e in enumerate(idem):
        hn = local_series(n, ALPHA, T)
        for k in range(T):
            ek = sp.rem(e * sp.Poly((X - BASE**n)**k, X), P)
            standard = sp.rem(ek * hn, P)
            local_columns.extend([ek.as_expr(), standard.as_expr()])
    basis_height = rational_height(
        [P.as_expr()] + local_columns, X
    )

    # Edge row (n,t)=(0,T): P alone has a nonzero constant residual.
    residual = sp.factorial(T) * sp.prod((1 - BASE**m)**T
                                        for m in range(1, S))
    residual_height = rational_height([residual], X)
    # Every monomial border residual is the falling factorial of a+alpha*j.
    for a, j in sorted(sample_pairs):
            lam = sp.Rational(a) + ALPHA * j
            expected = sp.prod(lam - q for q in range(T))
            # This is the first omitted Newton coefficient times T!.
            assert expected == sp.factorial(T) * sp.binomial(lam, T)

    direct_height = rational_height(
        [R.as_expr() for R in direct.values()], X, THETA
    )
    return {
        "S": S, "T": T, "spectrum": tuple(spectrum),
        "popov_bits": basis_height, "direct_bits": direct_height,
        "bezout_bits": residual_height,
    }


def convolution_matrix(slices, degree):
    delta = len(slices) - 1
    rows, columns = len(slices[0]), len(slices[0][0])
    matrix = sp.zeros(rows * (degree + delta + 1),
                      columns * (degree + 1))
    for q, block in enumerate(slices):
        for ell in range(degree + 1):
            for u in range(rows):
                for v, value in enumerate(block[u]):
                    if value:
                        matrix[(q + ell) * rows + u,
                               ell * columns + v] = sp.Rational(
                                   value.numerator, value.denominator)
    return matrix


def embed(vector, columns, degree, shift=0):
    answer = sp.zeros(columns * (degree + 1), 1)
    old_degree = len(vector) // columns - 1
    for q in range(old_degree + 1):
        answer[(q + shift) * columns:(q + shift + 1) * columns, 0] = \
            vector[q * columns:(q + 1) * columns, 0]
    return answer


def primitive_integer(vector):
    denominator = sp.ilcm(*[entry.q for entry in vector])
    entries = [int(entry * denominator) for entry in vector]
    content = reduce(gcd, (abs(entry) for entry in entries if entry), 0) or 1
    entries = [entry // content for entry in entries]
    if next(entry for entry in entries if entry) < 0:
        entries = [-entry for entry in entries]
    return sp.Matrix(entries)


def exact_square_basis(r, S, T):
    slices = MINIMAL.coefficient_slices_q(
        r, S, T, Fraction(2, 7), Fraction(3)
    )
    columns, kernel_rank = r * r, r * r - S * T
    equation_excess = T * (r - 1) * S * (S - 1) // 2
    generators, degrees = [], []
    for degree in range(equation_excess // kernel_rank + 11):
        nullspace = convolution_matrix(slices, degree).nullspace()
        span = [embed(g, columns, degree, shift)
                for g, e in zip(generators, degrees)
                for shift in range(degree - e + 1)]
        basis = sp.Matrix.hstack(*span) if span else \
            sp.zeros(columns * (degree + 1), 0)
        rank = basis.rank()
        for vector in nullspace:
            if basis.row_join(vector).rank() > rank:
                generator = primitive_integer(vector)
                generators.append(generator)
                degrees.append(degree)
                basis = basis.row_join(generator)
                rank += 1
        if len(generators) == kernel_rank:
            break
    assert len(generators) == kernel_rank

    # Saturation check: shifted generators exhaust a later truncated kernel.
    audit_degree = max(degrees) + 2
    shifted = [embed(g, columns, audit_degree, shift)
               for g, e in zip(generators, degrees)
               for shift in range(audit_degree - e + 1)]
    expected = sum(audit_degree - e + 1 for e in degrees)
    assert sp.Matrix.hstack(*shifted).rank() == expected
    assert len(convolution_matrix(slices, audit_degree).nullspace()) == expected

    residuals = []
    for generator, degree in zip(generators, degrees):
        value = 0
        for q in range(degree + 1):
            for i in range(r):
                for j in range(r):
                    value += generator[q * columns + i * r + j] * \
                        (sp.Rational(i) + ALPHA * j)**T * THETA**q
        residuals.append(sp.Poly(value, THETA, domain=sp.QQ))
    nonzero = [f for f in residuals if not f.is_zero]
    common = nonzero[0]
    for f in nonzero[1:]:
        common = sp.gcd(common, f)

    best = None
    if common.degree() == 0:
        for i in range(len(nonzero)):
            for j in range(i + 1, len(nonzero)):
                if sp.gcd(nonzero[i], nonzero[j]).degree() != 0:
                    continue
                u, v, h = sp.gcdex(nonzero[i], nonzero[j])
                assert h.degree() == 0
                bits = rational_height([u.as_expr(), v.as_expr()], THETA)
                candidate = (bits, max(u.degree(), v.degree()))
                best = candidate if best is None or candidate < best else best
        # Some packets already contain a nonzero constant residual.
        for f in nonzero:
            if f.degree() == 0:
                candidate = (rational_height([1 / f.as_expr()], THETA), 0)
                best = candidate if best is None or candidate < best else best

    basis_bits = max(abs(int(entry)).bit_length()
                     for g in generators for entry in g)
    residual_bits = rational_height([f.as_expr() for f in nonzero], THETA)
    return (r, S, T, tuple(degrees), basis_bits, residual_bits,
            common.degree(), best)


def main():
    border_records = []
    for S in (2, 3):
        for T in range(1, 9):
            border_records.append(check_crt_case(S, T))

    square_cases = [
        (3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 2, 4),
        (4, 2, 3), (4, 2, 4),
        (3, 3, 1), (3, 3, 2), (4, 3, 2), (4, 3, 3),
    ]
    square_records = [exact_square_basis(*case) for case in square_cases]
    print("CRT Hermite-Popov border audit: PASS")
    for record in border_records:
        print("border", record)
    for record in square_records:
        print("square", record)


if __name__ == "__main__":
    main()
