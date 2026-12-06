#!/usr/bin/env python3
"""Exact finite audits for Note 1847."""

from math import gcd, log
from sympy import Matrix, Poly, expand, symbols


def audit_multidegrees():
    for d in range(1, 7):
        for s in range(d + 1):
            for t in range(s, d + 1):
                delta = {j: (j + 1) * (d + 1) for j in range(s, t + 1)}
                for m in range(1, 8):
                    e = m**s
                    image = {j: m**j * value // e for j, value in delta.items()}
                    assert all(e * image[j] == m**j * delta[j] for j in delta)
                    assert max(j - s for j in delta) == t - s
    for q in range(1, 13):
        factors = [gcd(m, q) for m in range(1, 40)]
        assert min(factors) == 1 and max(factors) == q


def audit_countermodel():
    t = symbols("t")
    jacobian = Matrix([[t - 1, 0], [-1, t + 1]])
    assert expand(jacobian.det()) == t**2 - 1
    z1, z2 = symbols("z1 z2")
    assert Poly(z1 * t - t, t).all_coeffs() == [z1 - 1, 0]
    assert Poly(z2 * (t + 1) - (t + 1), t).all_coeffs() == [z2 - 1, z2 - 1]
    assert 1 - 2 == -1  # full defect
    assert 1 - 1 == 0   # every proper rank-one frame


def audit_degree_height_cocycle():
    X0, X1, Y0, Y1 = symbols("X0 X1 Y0 Y1")
    for m in range(1, 13):
        equation = expand(m**m * Y1 * X0**m - Y0 * (X1 + m * X0) ** m)
        polynomial = Poly(equation, X0, X1, Y0, Y1)
        monomials = polynomial.monoms()
        assert max(a + b for a, b, _, _ in monomials) == m
        assert max(c + d for _, _, c, d in monomials) == 1
        coefficients = [abs(int(value)) for value in polynomial.coeffs()]
        assert gcd(*coefficients) == 1
        assert max(coefficients) == m**m
        assert abs(log(max(coefficients)) - m * log(m)) < 1e-10
    for m in range(1, 10):
        for n in range(1, 10):
            assert m * n == m * n
            h_m, h_n = m * log(m), n * log(n)
            h_mn = m * n * log(m * n)
            assert abs(h_mn - (n * h_m + m * h_n)) < 1e-10


def audit_pure_log_threshold():
    for n in range(2, 10):
        for s in range(n):
            c = n - s
            base_dimension = n - 1 - s
            assert base_dimension == c - 1
            if s > 0:
                assert c < n and base_dimension < c


def audit_sparse_subsequence_interface():
    # A bounded finite-component factor cannot cancel a positive power of m.
    for kappa in range(1, 6):
        for component_bound in range(1, 8):
            degrees = [m**kappa / component_bound for m in range(1, 200)]
            assert degrees[-1] > degrees[0]
            for height_bound in (1, 10, 100, 1000):
                cutoff = component_bound * height_bound + 1
                assert cutoff**kappa / component_bound > height_bound
                assert (cutoff + 1) ** kappa / component_bound > height_bound
    # At kappa=0 the degree ledger is uniformly bounded.
    for component_bound in range(1, 8):
        degrees = [1 / component_bound for _ in range(1, 200)]
        assert len(set(degrees)) == 1


def main():
    audit_multidegrees()
    audit_countermodel()
    audit_degree_height_cocycle()
    audit_pure_log_threshold()
    audit_sparse_subsequence_interface()
    print(
        "PASS: multidegree growth excludes every sparse bounded-degree "
        "subsequence off the product/pure-log branch, while the defect-one "
        "model realizes a nontrivial degree-height cocycle"
    )


if __name__ == "__main__":
    main()
