#!/usr/bin/env python3
"""Exact local-module certificate for the third clean endpoint.

This checker proves only finite-state closure.  It does not test, or claim,
that the six new boundary rows are independent.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GENERAL = load("check-general-endpoint-symbol.py", "general_endpoint_symbol_s3")

D = 7
TYPES = tuple((a, r, v) for a in range(D + 1) for r in range(a + 1)
              for v in range(4) if a + r + 2*v <= D)
assert len(TYPES) == 40

# A maximum-a-weight polynomial-matroid basis in each v-block.  The order is
# fixed so the certificate is reproducible.
CHART = (
    (7, 0, 0), (6, 0, 0), (6, 1, 0), (5, 0, 0), (5, 1, 0),
    (5, 2, 0), (4, 0, 0), (4, 2, 0), (4, 3, 0), (3, 0, 0),
    (3, 3, 0), (2, 0, 0), (1, 0, 0), (0, 0, 0),
    (5, 0, 1), (4, 0, 1), (4, 1, 1), (3, 0, 1), (3, 1, 1),
    (3, 2, 1), (2, 0, 1), (2, 2, 1), (1, 0, 1), (0, 0, 1),
    (3, 0, 2), (2, 0, 2), (2, 1, 2), (1, 0, 2), (1, 1, 2),
    (0, 0, 2), (1, 0, 3), (0, 0, 3),
)
assert len(CHART) == 32 and len(set(CHART)) == 32


def canonical_block(v: int):
    """Return the exact p-Laurent coefficient matrix for a fixed v."""
    p = sp.symbols("p")
    kinds = [kind for kind in TYPES if kind[2] == v]
    maximum_a = max(a for a, _r, _v in kinds)
    polynomials = [sp.Poly(sp.expand(
        (p-1)**(a+r)*(p+1)**r*p**(maximum_a-a)), p)
        for a, r, _v in kinds]
    degree = max(poly.degree() for poly in polynomials)
    matrix = sp.Matrix(degree+1, len(kinds), lambda i, j:
                       polynomials[j].coeff_monomial(p**i))
    return kinds, matrix


def saturated_chart_certificate():
    """Every omitted generator is a Q[t]-combination of CHART.

    In canonical p coordinates, a column (a,r,v) carries the scalar t^-a.
    Thus a polynomial coordinate c on a basis column of index a_b becomes
    c*t^(a_b-a).  Nonnegative exponents certify equality of Q[[t]] lattices,
    rather than equality only after inverting t.
    """
    report = {}
    for v in range(4):
        kinds, matrix = canonical_block(v)
        chosen = [kind for kind in CHART if kind[2] == v]
        indices = [kinds.index(kind) for kind in chosen]
        basis = matrix[:, indices]
        expected_rank = 2*(D-2*v)
        assert basis.rank() == matrix.rank() == expected_rank
        omitted = []
        for j, kind in enumerate(kinds):
            if kind in chosen:
                continue
            solution, parameters = basis.gauss_jordan_solve(matrix[:, j])
            assert parameters.rows == 0
            terms = []
            for i, coefficient in enumerate(solution):
                if not coefficient:
                    continue
                exponent = chosen[i][0] - kind[0]
                assert exponent >= 0
                terms.append((chosen[i], str(coefficient), exponent))
            # Recheck the canonical identity exactly.
            assert basis*solution == matrix[:, j]
            omitted.append((kind, terms))
        report[v] = {"rank": expected_rank, "omitted": omitted}
    assert sum(item["rank"] for item in report.values()) == 32
    assert sum(len(item["omitted"]) for item in report.values()) == 8
    return report


def stirling2(n: int, k: int) -> int:
    return sum((-1)**(k-j)*comb(k, j)*j**n
               for j in range(k+1)) // factorial(k)


def w_coefficient(kind, d: int):
    """Return [w^d]g_kind as an exact polynomial in t."""
    t = sp.symbols("t")
    a, r, v = kind
    answer = sp.Rational(0)
    for alpha in range(r+1):
        for ell in range(v, (d+1)//2 + 1):
            beta = d-a-r-alpha-2*ell
            if beta < 0 or (a == 0 and beta):
                continue
            negative_binomial = (1 if beta == 0 else
                                 (-1)**beta*comb(a+beta-1, beta))
            coefficient = Fraction(
                comb(r, alpha)*2**(r-alpha)*negative_binomial
                * factorial(v)*stirling2(ell, v), factorial(ell))
            answer += sp.Rational(coefficient.numerator,
                                  coefficient.denominator) * t**(
                                      r+alpha+beta+ell)
    return sp.Poly(answer, t)


def polynomial_valuation(poly: sp.Poly) -> int:
    if poly.is_zero:
        return 10**9
    return min(monomial[0] for monomial, _coefficient in poly.terms())


def tail_certificate():
    """Check the coefficient bound and derive the finite boundary interface.

    Deficits 32..49 are retained, not declared redundant.  Only d>=50 is
    eliminated by the uniform t^3 recurrence estimate.
    """
    samples = {}
    for d in range(32, 65):
        valuations = [polynomial_valuation(w_coefficient(kind, d))
                      for kind in CHART]
        lower_bound = (d-D+1)//2  # ceil((d-D)/2)
        assert min(valuations) >= lower_bound
        samples[d] = min(valuations)

    # Smith max 19 means every entry of the inverse leading-jet map has
    # valuation >= -19.  Hence h_d G^-1 has valuation at least this bound.
    # There are three old boundary layers B,B+1,B+2.  A t^2 coefficient
    # would send the last one only to B, where deficits 0,1 are not imposed.
    # Starting at d=50 the coefficient is divisible by t^3, so every one of
    # the three layers lands in the wholly old range q<=B-1.
    first_pointed_degree = 50
    assert (first_pointed_degree-D+1)//2 - 19 >= 3
    assert ((first_pointed_degree-1-D+1)//2 - 19) < 3
    return {
        "retained_lower_deficits": (0, first_pointed_degree-1),
        "retained_old_boundary_deficits": (2, first_pointed_degree-1),
        "boundary_radial_degrees": ("B", "B+1", "B+2"),
        "finite_transition_band_not_claimed_redundant":
            (32, first_pointed_degree-1),
        "pointed_tail_starts": first_pointed_degree,
        "tail_recurrence_valuation_bound": "ceil((d-7)/2)-19 >= 3",
        "sample_minimum_generator_valuations": samples,
    }


if __name__ == "__main__":
    chart = saturated_chart_certificate()
    smith = GENERAL.cokernel_profile(3)
    assert smith == {
        "all_families": 40,
        "function_field_rank": 32,
        "smith_valuations": ([0]*8 + [2, 2, 3, 4, 5, 5, 6, 7, 7, 8,
                              9, 9, 10, 10, 11, 12, 12, 13, 14, 15, 15,
                              17, 17, 19]),
        "total_defect": 232,
        "maximum_exponent": 19,
    }
    tail = tail_certificate()
    print({"saturated_chart": CHART,
           "block_certificates": chart,
           "intrinsic_smith": smith,
           "tail": tail})
    print("PASS: third endpoint has a saturated 32-family chart, memory 19, "
          "a retained 0..49 interface, and a t^3 tail from w-degree 50")
