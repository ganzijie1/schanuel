#!/usr/bin/env python3
"""Exact small Hermite/Ferrers residual-ideal audit for Note 1691.

All computations are over Q(sqrt(2))[Theta].  The finite patterns checked
here are evidence, not an asymptotic short-Bezout theorem.
"""

from functools import lru_cache, reduce
from itertools import combinations
from math import gcd

import sympy as sp


THETA = sp.symbols("Theta")
ALPHA = sp.sqrt(2)
FIELD = sp.QQ.algebraic_field(ALPHA)


def coefficient_rationals(poly):
    return [v for c in poly.all_coeffs()
            for v in FIELD.from_sympy(c).to_list()]


def bit_height(poly):
    values = coefficient_rationals(poly)
    return max([max(abs(int(v.p)).bit_length(),
                    abs(int(v.q)).bit_length()) for v in values] or [1])


def primitive_integral(poly):
    values = coefficient_rationals(poly)
    denominator = sp.ilcm(*[v.q for v in values]) if values else 1
    numerators = [int(v * denominator) for v in values]
    content = reduce(gcd, (abs(v) for v in numerators if v), 0) or 1
    return sp.Poly(sp.expand(poly.as_expr() * sp.Rational(denominator, content)),
                   THETA, extension=ALPHA)


def clear_certificate(u, w):
    values = coefficient_rationals(u) + coefficient_rationals(w)
    d = sp.ilcm(*[v.q for v in values]) if values else 1
    U = sp.Poly(sp.expand(d * u.as_expr()), THETA, extension=ALPHA)
    W = sp.Poly(sp.expand(d * w.as_expr()), THETA, extension=ALPHA)
    assert all(v.q == 1 for v in coefficient_rationals(U) +
               coefficient_rationals(W))
    return U, W, int(d)


@lru_cache(maxsize=None)
def packet(S, T, r, base_value=2, shift=0):
    columns = sorted(((i, j) for i in range(r) for j in range(r)),
                     key=lambda c: float(c[0] + c[1] * ALPHA))

    def entry(row, column):
        n, t = row
        i, j = column
        beta = i + j * ALPHA
        return sp.expand(beta**t * base_value**(i * n) * THETA**(j * n))

    rows = [(n + shift, t) for n in range(S) for t in range(T)]
    matrix = sp.Matrix([[entry(row, column) for column in columns]
                        for row in rows])
    N = S * T
    base = list(range(N))
    extras = list(range(N, r * r))
    determinant = sp.Poly(
        sp.expand(matrix[:, base].det(method="berkowitz")),
        THETA, extension=ALPHA)
    edge_row = sp.Matrix([[entry((shift, T), column) for column in columns]])
    residuals = []
    for e in extras:
        indices = base + [e]
        bordered = matrix[:, indices].col_join(edge_row[:, indices])
        residuals.append(sp.Poly(
            sp.expand(bordered.det(method="berkowitz")),
            THETA, extension=ALPHA))
    return columns, base, extras, determinant, residuals


def family_gcd(polys):
    nonzero = [f for f in polys if not f.is_zero]
    answer = nonzero[0]
    for f in nonzero[1:]:
        answer = sp.gcd(answer, f)
    return answer.monic()


def best_pair_certificate(polys):
    best = None
    for i, j in combinations(range(len(polys)), 2):
        if sp.gcd(polys[i], polys[j]).degree() != 0:
            continue
        u, w, h = sp.gcdex(polys[i], polys[j])
        assert h == sp.Poly(1, THETA, extension=ALPHA)
        U, W, d = clear_certificate(u, w)
        assert sp.expand(U.as_expr() * polys[i].as_expr() +
                         W.as_expr() * polys[j].as_expr() - d) == 0
        height = max(bit_height(U), bit_height(W), abs(d).bit_length())
        candidate = (height, max(U.degree(), W.degree()), i, j, d)
        if best is None or candidate < best:
            best = candidate
    return best


def check_standard_families():
    # Expected gcd and primitive degrees for the standard centres n=0,...,S-1.
    cases = [
        ((2, 1, 2), sp.Integer(1), [1, 1]),
        ((2, 2, 3), sp.Integer(1), [2, 3, 2, 3, 3]),
        ((2, 3, 3), sp.Integer(1), [4, 5, 5]),
        ((3, 1, 3), sp.Integer(1), [2, 3, 5, 3, 5, 5]),
        ((3, 2, 3), THETA, [7, 9, 9]),
        ((4, 1, 3), THETA - 1, [4, 7, 4, 7, 7]),
    ]
    records = []
    for parameters, expected_gcd, expected_degrees in cases:
        _, _, _, determinant, residuals = packet(*parameters)
        common = family_gcd(residuals)
        assert sp.expand(common.as_expr() - expected_gcd) == 0
        # Any removed factor in these examples is genuine chart content.
        assert sp.rem(determinant, common).is_zero
        normalized = [primitive_integral(sp.exquo(f, common))
                      for f in residuals if not f.is_zero]
        assert [f.degree() for f in normalized] == expected_degrees
        assert family_gcd(normalized).degree() == 0
        certificate = best_pair_certificate(normalized)
        assert certificate is not None
        input_height = max(bit_height(f) for f in normalized)
        q = max(f.degree() for f in normalized)
        # Finite observation only: the tested certificate lies on the desired
        # additive B+q^2 log q scale.  This assertion is not extrapolated.
        additive_budget = input_height + q * q * (q + 2).bit_length()
        assert certificate[0] <= additive_budget
        records.append((parameters, common.as_expr(), expected_degrees,
                        input_height, certificate[:4]))
    return records


def check_translation_content():
    # Shifting both centres 0,1 to 1,2 multiplies each column by
    # mu_(i,j)=2^i Theta^j.  Therefore every bordered determinant is multiplied
    # by product_{b in B} mu_b times mu_e.  The common Theta^2 is exactly this
    # legal column content, not an unexplained residual gcd.
    columns, base, extras, _, unshifted = packet(2, 2, 3, shift=0)
    _, _, _, _, shifted = packet(2, 2, 3, shift=1)

    def mu(column):
        i, j = column
        return 2**i * THETA**j

    base_factor = sp.prod(mu(columns[b]) for b in base)
    assert sp.degree(base_factor, THETA) == 1
    for e, f0, f1 in zip(extras, unshifted, shifted):
        assert sp.expand(f1.as_expr() -
                         base_factor * mu(columns[e]) * f0.as_expr()) == 0
    shifted_gcd = family_gcd(shifted)
    assert shifted_gcd == sp.Poly(THETA**2, THETA, extension=ALPHA)


def check_height_slice():
    # A one-parameter coefficient-height slice at S=T=2.  The certificate
    # heights are recorded exactly; their near-additive growth is evidence.
    observed = []
    for base_value in (2, 3, 5, 11):
        _, _, _, _, residuals = packet(2, 2, 3, base_value=base_value)
        common = family_gcd(residuals)
        normalized = [primitive_integral(sp.exquo(f, common)) for f in residuals]
        input_height = max(bit_height(f) for f in normalized)
        certificate = best_pair_certificate(normalized)
        observed.append((base_value, input_height, certificate[0]))
    assert [row[:2] for row in observed] == [(2, 5), (3, 7), (5, 11), (11, 15)]
    assert all(certificate_height <= 2 * input_height + 2
               for _, input_height, certificate_height in observed)
    return observed


def main():
    records = check_standard_families()
    check_translation_content()
    height_slice = check_height_slice()
    print("Hermite residual short-Bezout finite audit: PASS")
    for record in records:
        print(record)
    print("height slice", height_slice)


if __name__ == "__main__":
    main()
