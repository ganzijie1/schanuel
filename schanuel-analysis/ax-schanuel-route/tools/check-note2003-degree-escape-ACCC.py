#!/usr/bin/env python3
"""Exact examples for Note 2003's degree-growth obstruction."""

from math import comb, gcd

import sympy as sp


def finite_stabilizer_curves():
    # V_q: x=y^q.  Under [m], the generic collision degree is gcd(m,q),
    # while the two mixed degrees are q/g and m/g.
    for q in range(1, 9):
        delta = (q, 1)
        for m in range(1, 13):
            e = gcd(m, q)
            image_delta = (q // e, m // e)
            assert e * image_delta[0] == delta[0]
            assert e * image_delta[1] == m * delta[1]
            assert sum(image_delta) == (q + m) // e

            # Eliminate the parameter and verify the primitive binomial.
            u, X, Y = sp.symbols("u X Y")
            resultant = sp.resultant(X-m*u**q, Y-u**m, u)
            primitive = sp.Poly(resultant, X, Y).primitive()[1]
            expected = sp.Poly(
                X**(m//e) - m**(m//e)*Y**(q//e), X, Y)
            # Resultants may differ by sign or a positive integral power e.
            squarefree = sp.Poly(sp.sqf_part(primitive.as_expr()), X, Y)
            assert squarefree.monic() == expected.monic()


def connected_stabilizer_example():
    # The full product P1 x P1 has d=2 and only delta_1=1.
    # e_m=m cancels the toric pullback factor exactly.
    d, s, t = 2, 1, 1
    deltas = {0: 0, 1: 1, 2: 0}
    for m in range(1, 20):
        e = m**s
        image = {j: m**j*deltas[j] // e for j in range(3)}
        assert image == deltas
        degree = sum(comb(d, j)*image[j] for j in range(3))
        assert degree == 2
        assert t-s == 0


def growth_bounds_and_sparse_no_go():
    # Synthetic nonnegative multidegree ledgers: bounded component factors
    # cannot suppress the leading m^(t-s) term on an unbounded subsequence.
    for d in range(1, 7):
        for s in range(d+1):
            for t in range(s, d+1):
                delta = {j: j+1 for j in range(s, t+1)}
                component_bound = 12
                lower = []
                upper = []
                for m in range(1, 100):
                    numerator = sum(
                        comb(d, j)*m**j*delta[j]
                        for j in range(s, t+1))
                    lower.append(numerator/(m**s*component_bound))
                    upper.append(numerator/m**s)
                kappa = t-s
                assert all(
                    lower[m-1] >= comb(d, t)*delta[t]*m**kappa/component_bound
                    for m in range(1, 100))
                assert all(
                    upper[m-1] <= sum(comb(d,j)*delta[j]
                                      for j in range(s,t+1))*m**kappa
                    for m in range(1, 100))
                if kappa > 0:
                    assert lower[-1] > lower[0]
                else:
                    assert max(upper) == min(upper)


def main():
    finite_stabilizer_curves()
    connected_stabilizer_example()
    growth_bounds_and_sparse_no_go()
    print("Note 2003 degree-escape/ACCC audit: PASS")


if __name__ == "__main__":
    main()

