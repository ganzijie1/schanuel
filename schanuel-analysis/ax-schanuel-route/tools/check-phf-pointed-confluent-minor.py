#!/usr/bin/env python3
"""Audit the all-s equality cofactor in Note 1066.

The first audit is symbolic in the page parameter; the later exact matrices
are implementation checks, not interpolation evidence for the theorem.
"""

from math import comb, factorial

import sympy as sp


def symbolic_all_s_ledger():
    s = sp.symbols("s", integer=True, positive=True)
    n = 2*s + 1
    N = (s + 1)**2
    R = 2*N
    M = s**2 + 3*s + 1

    assert sp.expand(N + s - M) == 0

    # Divide x^n+(x+3)^n by 2x+3.  Its leading coefficient is 1; matching
    # the coefficient of x^(n-1) gives the next coefficient below.
    next_coefficient = sp.simplify((3*n - 3)/2)
    assert sp.simplify(next_coefficient - 3*s) == 0
    assert sp.simplify(-next_coefficient + 3*s) == 0

    degree_loss = N - 1 - 2*s
    valuation_drop = sp.expand((R - 1) - s - degree_loss)
    assert sp.expand(valuation_drop - M) == 0

    # The sign exponent in the orientation convention of the note is a
    # integer-valued quasi-polynomial modulo 12.  Checking its symbolic
    # quotient for each residue proves its parity for every integer s, rather than for a
    # finite interval of pages.
    k = sp.symbols("k", integer=True, nonnegative=True)
    for residue in range(12):
        z = 12*k + residue
        Nz = (z + 1)**2
        within = z*(z + 1)*(4*z + 5)/6  # sum q(2q+1)
        exponent = (Nz*(Nz - 1)/2 + within + z*(z - 1)/2 + z
                    + (z + 1)*(z + 2)/2 + 1)
        target = (residue // 2) % 2
        # On a fixed residue modulo 12 this is an ordinary polynomial in k;
        # coefficientwise evenness is an exact all-k parity proof.
        poly = sp.Poly(sp.expand(exponent - target), k)
        assert all(sp.Rational(c).q == 1 and int(c) % 2 == 0
                   for c in poly.all_coeffs())


def selected_chart(q):
    n = 2*q + 1
    p = sp.symbols("p")
    kinds = [(a, r) for a in range(n + 1) for r in range(a + 1)
             if a + r <= n]
    polys = [sp.Poly((p - 1)**(a + r)*(p + 1)**r*p**(n-a), p)
             for a, r in kinds]
    degree = max(poly.degree() for poly in polys)
    matrix = sp.Matrix(degree + 1, len(kinds), lambda i, j:
                       polys[j].coeff_monomial(p**i))
    chosen = []
    rank = 0
    for index in sorted(range(len(kinds)),
                        key=lambda index: (-kinds[index][0], kinds[index][1])):
        new_rank = matrix[:, chosen + [index]].rank()
        if new_rank > rank:
            chosen.append(index)
            rank = new_rank
    assert rank == 2*n
    return [kinds[index] for index in chosen]


def taylor_coefficient(a, r, degree):
    """[x^degree] x^(a+r)(2+x)^r(1+x)^(-a)."""
    remaining = degree - a - r
    if remaining < 0:
        return 0
    answer = 0
    for h in range(min(r, remaining) + 1):
        if a == 0:
            tail = int(remaining - h == 0)
        else:
            tail = (-1)**(remaining-h)*comb(a+remaining-h-1, remaining-h)
        answer += comb(r, h)*2**(r-h)*tail
    return answer


def actual_column_audit(s):
    q = s
    n = 2*s + 1
    chart = selected_chart(q)
    assert (s, s) in chart
    jets = sp.Matrix(2*n, 2*n, lambda degree, column:
                     taylor_coefficient(*chart[column], degree))
    assert sp.sign(jets.det(method="domain-ge")) == (-1)**(s+1)
    coefficients = jets.inv()[:, 2*n-1]
    pointed = chart.index((s, s))
    assert coefficients[pointed] == -3*s
    assert all(coefficients[index] == 0
               for index, (a, _r) in enumerate(chart) if a < s)


def stirling2(h, v):
    if h < v:
        return 0
    return sum((-1)**(v-k)*comb(v, k)*k**h for k in range(v + 1)) // factorial(v)


def pointed_hermite_matrix(s):
    multiplicities = [2*s] + [2*(s-v)+1 for v in range(1, s+1)]
    columns = [(v, j) for v, multiplicity in enumerate(multiplicities)
               for j in range(multiplicity)]
    size = (s + 1)**2 - 1
    assert len(columns) == size
    return sp.Matrix(size, size, lambda i, c:
                     (sp.Rational(factorial(columns[c][0])
                                  * stirling2(i-columns[c][1], columns[c][0]),
                                  factorial(i-columns[c][1]))
                      if i >= columns[c][1] + columns[c][0] else 0)), multiplicities


def confluent_product(multiplicities):
    size = sum(multiplicities)
    numerator = sp.Integer(1)
    for multiplicity in multiplicities:
        for j in range(multiplicity):
            numerator *= factorial(j)
    denominator = sp.prod(factorial(i) for i in range(size))
    cross = sp.Integer(1)
    for u in range(len(multiplicities)):
        for v in range(u + 1, len(multiplicities)):
            cross *= (v-u)**(multiplicities[u]*multiplicities[v])
    return sp.Rational(numerator, denominator)*cross


def pointed_determinant_audit(s):
    matrix, multiplicities = pointed_hermite_matrix(s)
    determinant = matrix.det(method="domain-ge")
    expected = confluent_product(multiplicities)
    assert determinant == expected
    assert determinant > 0


if __name__ == "__main__":
    symbolic_all_s_ledger()
    for page in range(1, 7):
        actual_column_audit(page)
    for page in range(1, 5):
        pointed_determinant_audit(page)
    print("PASS: all-s PHF equality cofactor and pointed confluent minor audited")
