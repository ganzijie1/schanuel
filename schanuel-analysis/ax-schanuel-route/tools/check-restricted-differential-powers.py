#!/usr/bin/env python3
"""Exact checks for Note 1469's restricted differential-power toy model."""

from math import comb, factorial

import sympy as sp


a, b, c, z1, z2 = sp.symbols("a b c z1 z2")


def trunc(poly, variables, cutoff):
    """Keep terms of total degree strictly below cutoff."""
    P = sp.Poly(sp.expand(poly), *variables, domain=sp.QQ)
    ans = 0
    for powers, coeff in P.terms():
        if sum(powers) < cutoff:
            ans += coeff * sp.prod(x**e for x, e in zip(variables, powers))
    return sp.expand(ans)


def log_trunc(q, n):
    return sp.expand(sum(sp.Rational((-1) ** (k + 1), k) * q**k
                         for k in range(1, n + 1)))


def h(T):
    return sp.expand(a + log_trunc(b, T - 1) - log_trunc(c, T - 1))


def D1(f):
    return sp.expand(-sp.diff(f, a) + (1 + b) * sp.diff(f, b))


def D2(f):
    return sp.expand(sp.diff(f, a) + (1 + c) * sp.diff(f, c))


def normal_monomials(max_degree):
    return [a**i * b**j * c**k
            for total in range(max_degree + 1)
            for i in range(total + 1)
            for j in range(total - i + 1)
            for k in [total - i - j]]


def z_monomials(max_degree):
    return [z1**i * z2**(total - i)
            for total in range(max_degree + 1)
            for i in range(total + 1)]


def coeff_vector(poly, monomials, variables):
    P = sp.Poly(sp.expand(poly), *variables, domain=sp.QQ)
    return sp.Matrix([P.coeff_monomial(m) for m in monomials])


# The conormal-to-foliation matrix has rank two and primitive kernel h_2 mod I^2.
rho = sp.Matrix([[-1, 1], [1, 0], [0, 1]])
assert rho.rank() == 2
cofactor = sp.Matrix([1, 1, -1])
assert rho.T * cofactor == sp.zeros(2, 1)
assert len(rho.T.nullspace()) == 1


rows = []
for T in range(2, 8):
    N = T - 1
    hT = h(T)

    # Closed derivative identities.  They imply h_T is killed modulo J_{T-1}.
    assert sp.expand(D1(hT) - (-1) ** (N + 1) * b**N) == 0
    assert sp.expand(D2(hT) - (-1) ** N * c**N) == 0

    # (h_T)+I^T = (h_T)+(b,c)^T: reduce every degree-T I-monomial.
    bcT = [b**i * c**(T - i) for i in range(T + 1)]
    G = sp.groebner([hT, *bcT], a, b, c, order="lex", domain=sp.QQ)
    for i in range(T + 1):
        for j in range(T - i + 1):
            k = T - i - j
            assert G.reduce(a**i * b**j * c**k)[1] == 0

    # Exact finite-jet kernel: substitute the exponential leaf and truncate.
    E1 = sum(z1**q / factorial(q) for q in range(1, T))
    E2 = sum(z2**q / factorial(q) for q in range(1, T))
    source = normal_monomials(T - 1)
    target = z_monomials(T - 1)
    images = [trunc(m.subs({a: z2 - z1, b: E1, c: E2}), (z1, z2), T)
              for m in source]
    jet_matrix = sp.Matrix.hstack(
        *(coeff_vector(f, target, (z1, z2)) for f in images)
    )
    assert jet_matrix.rank() == len(target) == comb(T + 1, 2)
    assert len(source) - jet_matrix.rank() == comb(T + 1, 3)

    # Determine the true minimum polynomial degree; products of lower-order
    # approximants can be cheaper than the distinguished generator h_T.
    min_degree = None
    min_witness = None
    for degree in range(T):
        degree_count = len(normal_monomials(degree))
        block = jet_matrix[:, :degree_count]
        if block.rank() < degree_count:
            kernel_vector = block.nullspace()[0]
            min_degree = degree
            min_witness = sp.factor(sum(kernel_vector[i] * source[i]
                                        for i in range(degree_count)))
            break
    assert min_degree is not None
    E1_more = sum(z1**q / factorial(q) for q in range(1, T + 3))
    E2_more = sum(z2**q / factorial(q) for q in range(1, T + 3))
    witness_leaf = trunc(min_witness.subs(
        {a: z2 - z1, b: E1_more, c: E2_more}), (z1, z2), T + 3)
    witness_terms = sp.Poly(witness_leaf, z1, z2, domain=sp.QQ).terms()
    contact_order = min(sum(powers) for powers, coeff in witness_terms if coeff)
    assert contact_order == T
    # The low-degree witness is genuinely in the displayed Groebner ideal;
    # this catches the cancellation that a generator-degree inspection misses.
    assert G.reduce(sp.expand(min_witness))[1] == 0
    if T % 2 == 0:
        product_witness = h(2) ** (T // 2)
    else:
        product_witness = h(2) ** ((T - 3) // 2) * h(3)
    assert sp.Poly(product_witness, a, b, c).total_degree() == (T + 1) // 2
    assert G.reduce(sp.expand(product_witness))[1] == 0

    # Multiples of h_T fill that entire kernel, not merely a subspace of it.
    multipliers = normal_monomials(T - 2)
    candidate_vectors = [
        coeff_vector(trunc(hT * q, (a, b, c), T), source, (a, b, c))
        for q in multipliers
    ]
    candidate_matrix = sp.Matrix.hstack(*candidate_vectors)
    assert candidate_matrix.rank() == comb(T + 1, 3)
    assert jet_matrix * candidate_matrix == sp.zeros(len(target), len(multipliers))

    # h_T and all residual (b,c)^T generators have exact leaf-contact T.
    E1_contact = E1 + z1**T / factorial(T)
    E2_contact = E2 + z2**T / factorial(T)
    leaf_h = trunc(hT.subs({a: z2 - z1, b: E1_contact, c: E2_contact}),
                   (z1, z2), T + 1)
    expected = sp.Rational((-1) ** T, T) * (z1**T - z2**T)
    assert sp.expand(leaf_h - expected) == 0
    for i in range(T + 1):
        leaf_m = trunc((E1_contact**i) * (E2_contact**(T - i)),
                       (z1, z2), T + 1)
        assert sp.expand(leaf_m - z1**i * z2**(T - i)) == 0

    # One recurrence inclusion, checked on the minimal generators of J_{T+1}.
    h_next = h(T + 1)
    for derivative in (D1(h_next), D2(h_next)):
        assert G.reduce(derivative)[1] == 0
    for i in range(T + 2):
        m = b**i * c**(T + 1 - i)
        for derivative in (D1(m), D2(m)):
            assert G.reduce(derivative)[1] == 0

    rows.append((T, min_degree, contact_order, T + 2, len(source), len(target),
                 comb(T + 1, 3), str(min_witness)))


print("restricted differential powers: exact checks passed")
print(" T  min_deg  contact  #min_gens  source  target  excess_kernel  witness")
for row in rows:
    print("%2d %8d %8d %11d %7d %7d %14d  %s" % row)
