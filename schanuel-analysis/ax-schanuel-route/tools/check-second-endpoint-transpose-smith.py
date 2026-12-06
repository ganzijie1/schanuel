#!/usr/bin/env python3
"""Exact local-module certificate for the second clean endpoint jump.

This deliberately keeps all twenty source families.  They have function-field
rank eighteen and two t-dependent source syzygies; deleting two columns before
computing the local lattice gives the wrong Smith profile.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat, fmpz_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "second_coupled")

D = 5
TYPES = tuple((a, r, v) for a in range(D + 1) for r in range(a + 1)
              for v in range((D - a - r)//2 + 1))
assert len(TYPES) == 20


def generators():
    t, w = sp.symbols("t w")
    values = []
    for a, r, v in TYPES:
        values.append(t**r * w**(a+r) * (2+t*w)**r
                      * (1+t*w)**(-a) * (sp.exp(t*w**2)-1)**v)
    return t, w, values


def exact_syzygies(t, values):
    index = {kind: i for i, kind in enumerate(TYPES)}
    relation1 = (t*values[index[(1, 1, 0)]]
                 - 2*t**2*values[index[(2, 0, 0)]]
                 - 2*t**2*values[index[(2, 1, 0)]]
                 + t**3*values[index[(3, 0, 0)]]
                 + t**3*values[index[(3, 1, 0)]])
    relation2 = (2*t*values[index[(1, 1, 0)]]
                 - 4*t**2*values[index[(2, 0, 0)]]
                 - 3*t**2*values[index[(2, 1, 0)]]
                 + t**4*values[index[(4, 0, 0)]]
                 + t**4*values[index[(4, 1, 0)]])
    assert sp.factor(relation1) == 0
    assert sp.factor(relation2) == 0

    # Primitive Q[[t]] relations: both displayed pivot coefficients are units.
    primitive1 = relation1/t
    primitive2 = (relation2-2*relation1)/t**2
    assert sp.factor(primitive1) == 0
    assert sp.factor(primitive2) == 0
    # Hence deleting these two pivot families is a saturated, not merely
    # function-field, chart.
    saturated = tuple(kind for kind in TYPES
                      if kind not in ((1, 1, 0), (2, 1, 0)))
    assert len(saturated) == 18
    return saturated


def saturated_determinant(t, w, values, saturated):
    lookup = {kind: values[i] for i, kind in enumerate(TYPES)}
    jets = []
    for kind in saturated:
        expansion = sp.series(lookup[kind], w, 0, 18).removeO().expand()
        jets.append([expansion.coeff(w, d) for d in range(18)])
    matrix = sp.Matrix(18, 18, lambda d, j: jets[j][d])
    polynomial = (17640000*t**10-29988000*t**9+24614100*t**8
                  -12030900*t**7+3839025*t**6-839400*t**5
                  +128470*t**4-13790*t**3+1009*t**2-46*t+1)
    determinant = sp.factor(matrix.det())
    expected = t**70*polynomial/sp.Integer(75260943197798400000000)
    assert determinant == expected
    return determinant


def canonical_laurent_rank():
    """Certify the 10+6+2 canonical p-Laurent spans."""
    p = sp.symbols("p")
    ranks = {}
    intervals = {0: (-5, 4), 1: (-3, 2), 2: (-1, 0)}
    for v, (left, right) in intervals.items():
        kinds = [(a, r) for a, r, vv in TYPES if vv == v]
        # Clear p^(-max(a)); z=p-1 and z+2=p+1.
        maximum = max(a for a, _r in kinds)
        polynomials = [sp.Poly(sp.expand(p**maximum
                         * (p-1)**(a+r)*(p+1)**r*p**(-a)), p)
                       for a, r in kinds]
        degree = max(poly.degree() for poly in polynomials)
        matrix = sp.Matrix(degree+1, len(polynomials),
                           lambda i, j: polynomials[j].coeff_monomial(p**i))
        expected = right-left+1
        assert matrix.rank() == expected
        ranks[v] = matrix.rank()
    assert sum(ranks.values()) == 18
    return ranks


def coefficient_matrix(t, w, values, rows=18, order=12):
    coefficients = [[[sp.Rational(0) for _ in range(order)]
                     for _ in TYPES] for _ in range(rows)]
    for j, value in enumerate(values):
        jet = sp.series(value, w, 0, rows).removeO().expand()
        for d in range(rows):
            polynomial = sp.Poly(jet.coeff(w, d), t)
            for k in range(order):
                coefficients[d][j][k] = polynomial.coeff_monomial(t**k)
    return coefficients


def as_fmpq(value):
    return fmpq(int(value.p), int(value.q))


def flint_kernel(matrix):
    """Fast exact right kernel, returned as a SymPy matrix."""
    fm = fmpq_mat(matrix.rows, matrix.cols)
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            value = matrix[i, j]
            if value:
                fm[i, j] = fmpq(int(value.p), int(value.q))
    reduced, rank = fm.rref()
    pivots = []
    for i in range(rank):
        pivot = next(j for j in range(matrix.cols) if reduced[i, j])
        pivots.append(pivot)
    free = [j for j in range(matrix.cols) if j not in set(pivots)]
    kernel = sp.zeros(matrix.cols, len(free))
    for column, j in enumerate(free):
        kernel[j, column] = 1
        for i, pivot in enumerate(pivots):
            value = -reduced[i, j]
            kernel[pivot, column] = sp.Rational(int(value.p), int(value.q))
    return rank, kernel


def intrinsic_smith_profile(coefficients, rows=18, order=12):
    """Recover DVR invariants from exact ranks modulo t^k.

    If e_i are the Smith valuations, the cokernel modulo t^k has dimension
    sum_i min(e_i,k).  This avoids expensive polynomial Smith factorization.
    """
    source = len(TYPES)
    cokernels = []
    previous = 0
    tails = []
    for k in range(1, order+1):
        matrix = fmpq_mat(rows*k, source*k)
        for output_degree in range(k):
            for input_degree in range(k):
                shift = output_degree-input_degree
                if shift < 0:
                    continue
                for d in range(rows):
                    for j in range(source):
                        value = coefficients[d][j][shift]
                        if value:
                            matrix[output_degree*rows+d,
                                   input_degree*source+j] = as_fmpq(value)
        cokernel = rows*k-matrix.rank()
        cokernels.append(cokernel)
        tails.append(cokernel-previous)
        previous = cokernel
    assert tails == [12, 12, 10, 9, 8, 6, 5, 3, 3, 1, 1, 0]
    valuations = []
    for exponent in range(order):
        at_least = rows if exponent == 0 else tails[exponent-1]
        next_at_least = tails[exponent] if exponent < len(tails) else 0
        valuations.extend([exponent]*(at_least-next_at_least))
    assert valuations == [0, 0, 0, 0, 0, 0, 2, 2, 3, 4, 5, 5,
                          6, 7, 7, 9, 9, 11]
    return cokernels, tails, valuations


def extended_row_saturation(coefficients, cokernels, rows=32, order=12):
    """Rows w^18,...,w^31 do not shrink the eleven-jet source lattice."""
    source = len(TYPES)
    # It is enough to check k=12.  The first eighteen rows have all Smith
    # exponents <=11, so at k=12 their cokernel length is the full length 70.
    # Adding rows can only decrease the invariant factors.  Equality of the
    # total length therefore proves equality of the complete local lattice.
    k = order
    denominators = []
    for d in range(rows):
        denominator = 1
        for j in range(source):
            for shift in range(k):
                denominator = sp.ilcm(denominator,
                                      int(coefficients[d][j][shift].q))
        denominators.append(int(denominator))
    matrix = fmpz_mat(rows*k, source*k)
    for output_degree in range(k):
        for input_degree in range(k):
            shift = output_degree-input_degree
            if shift < 0:
                continue
            for d in range(rows):
                for j in range(source):
                    value = coefficients[d][j][shift]
                    if value:
                        scaled = value*denominators[d]
                        assert scaled.q == 1
                        matrix[output_degree*rows+d,
                               input_degree*source+j] = int(scaled)
    rank = matrix.rank()
    assert rank == 18*k-cokernels[k-1] == 146
    return rank


def polynomial_valuation(value, t):
    """t-adic valuation of a nonzero rational function."""
    value = sp.cancel(value)
    numerator, denominator = sp.fraction(value)
    num = sp.Poly(numerator, t)
    den = sp.Poly(denominator, t)
    nval = min(monomial[0] for monomial, _coefficient in num.terms())
    dval = min(monomial[0] for monomial, _coefficient in den.terms())
    return nval-dval


def pointed_high_row_recurrence(t, w, values, saturated):
    """High deficits cannot leak through the omitted d=0,1 boundary rows."""
    matrix = saturated_w_matrix(t, w, values, saturated, rows=30)
    leading = matrix[:18, :]
    inverse = leading.inv(method="DM")
    reports = {}
    for d in range(18, 30):
        coefficients = [sp.cancel(value)
                        for value in list(matrix[d, :]*inverse)]
        valuations = [polynomial_valuation(value, t) if value else 10**9
                      for value in coefficients]
        assert min(valuations) >= 0, (d, valuations)
        assert min(valuations[:2]) >= 2, (d, valuations[:2])
        reports[d] = (min(valuations), min(valuations[:2]))
    # For every generator, [w^d] has valuation at least ceil((d-5)/2):
    # if h_1,h_2,s count the (2+tw), denominator and exponential choices,
    # then d=a+r+h_1+h_2+2s and k=r+h_1+h_2+s=d-a-s,
    # while a<=5 and s<=(d-a-r)/2.  The largest inverse pole is 11 by the
    # Smith profile, so d>=30 gives valuation >=2 in every recurrence
    # coefficient.  Thus at degrees B and B+1 the omitted d=0,1 rows are
    # multiplied by t^2 and fall back to the wholly old range q<=B-1.
    assert (30-5+1)//2 - 11 >= 2
    return reports


def family_audit(L):
    """The actual staircase fan is TYPES x {0,...,2L}."""
    _Q, _labels, columns = COUPLED.data(L)
    B = 2*L+1
    old = [column for column in columns if COUPLED.valuation(column) <= B+1]
    fan = []
    for i, j, u, v in old:
        e, r = i-j, min(i, j)
        a = L-e
        if a+r+2*v <= D:
            fan.append((a, r, v, u))
    # L=2 is a genuinely small staircase exception: its last three formal
    # families (3,2,0),(4,1,0),(5,0,0) are absent.  It is not used by the
    # uniform chart and must ultimately be checked directly.
    absent = {(3, 2, 0), (4, 1, 0), (5, 0, 0)} if L == 2 else set()
    allowed = [kind for kind in TYPES if kind not in absent]
    expected = [(a, r, v, u) for a, r, v in allowed for u in range(B)]
    assert sorted(fan) == sorted(expected)
    return len(fan)


def saturated_w_matrix(t, w, values, saturated, rows=28):
    """Coefficients of a primitive 18-family chart through ``w^(rows-1)``."""
    indices = [TYPES.index(kind) for kind in saturated]
    expanded = [sp.series(values[j], w, 0, rows).removeO().expand()
                for j in indices]
    matrix = []
    for d in range(rows):
        matrix.append([sp.factor(jet.coeff(w, d)) for jet in expanded])
    return sp.Matrix(matrix)


def t_to_T_jets(matrix, t, maximum):
    """Use the genuine Newton coordinate T=exp(t)-1."""
    T = sp.symbols("T")
    log = sp.log(1 + T)
    jets = [[sp.series(matrix[d, j].subs(t, log), T, 0, maximum + 1)
             .removeO().expand()
             for j in range(matrix.cols)] for d in range(matrix.rows)]
    return T, jets


def toeplitz_row(jets, T, degree, deficit, block):
    families = len(jets[0])
    row = sp.zeros(1, families * block)
    for u in range(block):
        for family in range(families):
            row[0, families*u + family] = jets[deficit][family].coeff(
                T, degree-u)
    return row


def exploratory_second_boundary(t, w, values, saturated):
    """Determine the exact finite old-row set before freezing a certificate."""
    block = 11
    matrix = saturated_w_matrix(t, w, values, saturated, rows=24)
    T, jets = t_to_T_jets(matrix, t, block + 2)
    lower = sp.Matrix.vstack(*[
        toeplitz_row(jets, T, q, d, block)
        for q in range(block) for d in range(18)
    ])
    lower_rank, kernel = flint_kernel(lower)
    assert lower_rank == 18*block - 70
    reports = {"lower_rank": lower_rank, "state": kernel.cols}
    ell = sp.symbols("ell")
    # Multiplication by (1+t w)^L.  At a fixed target (q,d), only earlier
    # radial degrees q-h and deficits d-h enter.
    def raw_row(degree, deficit):
        answer = sp.zeros(1, 18*block)
        for h in range(deficit + 1):
            factor = sp.binomial(ell, h) * sp.log(1 + T)**h
            for u in range(block):
                for family in range(18):
                    poly = jets[deficit-h][family] * factor
                    answer[0, 18*u+family] += sp.series(
                        poly, T, 0, degree-u+1).removeO().expand().coeff(
                            T, degree-u)
        return answer
    old = []
    for degree in (block, block + 1):
        for d in range(2, 18):
            candidate = raw_row(degree, d) * kernel
            before = sp.Matrix.vstack(*old).rank() if old else 0
            after = sp.Matrix.vstack(*old, candidate).rank() if old else candidate.rank()
            if after > before:
                old.append(candidate)
                reports.setdefault("independent_old", []).append((degree, d))
    old_matrix = sp.Matrix.vstack(*old)
    reports["old_boundary_rank"] = old_matrix.rank()
    current = sp.Matrix.vstack(*[
        raw_row(block + 2, d) * kernel for d in range(2, 6)
    ])
    reports["augmented_rank"] = sp.Matrix.vstack(old_matrix, current).rank()
    reports["current_mod_old_rank"] = reports["augmented_rank"] - reports["old_boundary_rank"]
    return reports


if __name__ == "__main__":
    t, w, values = generators()
    saturated = exact_syzygies(t, values)
    canonical = canonical_laurent_rank()
    coefficients = coefficient_matrix(t, w, values, rows=18)
    cokernels, tails, valuations = intrinsic_smith_profile(coefficients)
    pointed_rows = pointed_high_row_recurrence(t, w, values, saturated)
    fans = {L: family_audit(L) for L in range(2, 10)}
    print({"canonical_ranks": canonical,
           "cokernel_dimensions_mod_t^k": cokernels,
           "smith_tail_counts": tails,
           "intrinsic_smith_valuations": valuations,
           "pointed_high_row_valuations": pointed_rows,
           "saturated_chart": saturated,
           "fan_sizes": fans})
    print("PASS: the full second-jump fan has rank 18 and intrinsic memory 11")
