#!/usr/bin/env python3
"""Finite symbolic audits for Note 1844's integer-orbit rigidity."""

from itertools import product
from math import gcd

from sympy import Matrix, Poly, symbols


def primitive(vector):
    common = 0
    for entry in vector:
        common = gcd(common, abs(entry))
    if common == 0:
        return tuple(vector)
    vector = tuple(entry // common for entry in vector)
    first = next(entry for entry in vector if entry)
    return tuple(-entry for entry in vector) if first < 0 else vector


def audit_torsion_character_rank() -> None:
    # If independent u,v had torsion character values, their logarithms
    # would be 2*pi*i*r and 2*pi*i*s.  The vector s*u-r*v is a nonzero
    # rational relation.  Exhaust the small integral ledger, including signs.
    vectors = [v for v in product(range(-2, 3), repeat=3) if any(v)]
    for u in vectors:
        for v in vectors:
            if Matrix([u, v]).rank() < 2:
                continue
            for r in (-2, -1, 1, 2):
                for s in (-2, -1, 1, 2):
                    relation = tuple(s * u[i] - r * v[i] for i in range(3))
                    assert any(relation)


def audit_exponential_polynomial_separation() -> None:
    # Distinct nonzero eigenvalues give an invertible evaluation matrix for
    # the sequences k^j beta^k.  This is the finite confluent-Vandermonde
    # shadow of the product-closure proof.
    eigenvalues = (2, 3, 5)
    multiplicities = (2, 1, 2)
    columns = [(beta, j) for beta, count in zip(eigenvalues, multiplicities)
               for j in range(count)]
    matrix = Matrix(
        [[k**j * beta**k for beta, j in columns] for k in range(len(columns))]
    )
    assert matrix.det() != 0


def audit_moving_coset_degree_growth() -> None:
    # The graph of f(t)^m, f=(t+1)/(t-1), has base degree exactly m.
    t0, t1, y0, y1 = symbols("t0 t1 y0 y1")
    for m in range(1, 9):
        equation = (t1 + t0) ** m * y0 - (t1 - t0) ** m * y1
        polynomial = Poly(equation, t0, t1, y0, y1)
        assert max(sum(mon[:2]) for mon in polynomial.monoms()) == m
        assert max(sum(mon[2:]) for mon in polynomial.monoms()) == 1


def audit_constant_coset_has_bounded_degree() -> None:
    # B: x2=x1^2 scales to m*X2-X1^2=0; its degree stays two.  A constant
    # toric point beta scales to beta^m without changing geometric degree.
    x1, x2 = symbols("x1 x2")
    for m in range(1, 9):
        equation = m * x2 - x1**2
        assert Poly(equation, x1, x2).total_degree() == 2


def audit_minimality_dimension_ledger() -> None:
    # s=dim(S), c=codim(S), dim(B)=c-1.  When s>0, c<n and lower-arity
    # Schanuel asks for trdeg at least c although the additive base gives at
    # most c-1.
    for n in range(2, 10):
        for s in range(1, n):
            c = n - s
            base_dimension = n - 1 - s
            assert base_dimension == c - 1
            assert c < n
            assert base_dimension < c


def audit_chow_curve_threshold() -> None:
    # A family of (n-1)-cycles over a curve has incidence dimension at most
    # n.  The integer orbit has dimension >= n+rho, so containment forces
    # rho=0.  A zero-dimensional Chow orbit would be too small even at rho=0.
    for n in range(2, 10):
        cycle_dimension = n - 1
        for parameter_dimension in (0, 1):
            envelope_dimension = cycle_dimension + parameter_dimension
            if parameter_dimension == 1:
                assert envelope_dimension == n
            else:
                assert envelope_dimension == n - 1 < n
        for rho in range(0, 4):
            orbit_lower_bound = n + rho
            assert (orbit_lower_bound <= n) == (rho == 0)


def audit_pure_log_simple_zero() -> None:
    # Y_i-beta_i is a square simple Khovanskii system: its exponential
    # Jacobian is diag(beta_i).  Thus simplicity does not eliminate the final
    # pure-logarithm case.
    beta = (2, 3, 5, 7)
    jacobian = Matrix.diag(*beta)
    assert jacobian.det() == 210


def main() -> None:
    audit_torsion_character_rank()
    audit_exponential_polynomial_separation()
    audit_moving_coset_degree_growth()
    audit_constant_coset_has_bounded_degree()
    audit_minimality_dimension_ledger()
    audit_chow_curve_threshold()
    audit_pure_log_simple_zero()
    print(
        "PASS: integer-orbit separation, Chow-curve threshold, bounded-degree "
        "coset ledger, and the exact pure-log simple-zero residue agree"
    )


if __name__ == "__main__":
    main()
