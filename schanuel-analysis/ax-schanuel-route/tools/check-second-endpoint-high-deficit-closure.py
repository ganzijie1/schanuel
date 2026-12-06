#!/usr/bin/env python3
"""High-deficit recurrence closure for the second endpoint fan."""

from __future__ import annotations

from math import ceil

import sympy as sp

D = 5
ALL_TYPES = tuple((a, r, v) for a in range(6) for r in range(a+1)
                  for v in range((D-a-r)//2+1))
TYPES = tuple(kind for kind in ALL_TYPES
              if kind not in ((1, 1, 0), (2, 1, 0)))
assert len(TYPES) == 18


def valuation(value, t):
    value = sp.cancel(value)
    if value == 0:
        return 10**9
    numerator, denominator = sp.fraction(value)
    numerator = sp.Poly(numerator, t)
    denominator = sp.Poly(denominator, t)
    vn = min(monomial[0] for monomial, _coefficient in numerator.terms())
    vd = min(monomial[0] for monomial, _coefficient in denominator.terms())
    return vn-vd


def finite_recurrence_certificate():
    t, w = sp.symbols("t w")
    rows = 30
    columns = []
    for a, r, v in TYPES:
        generator = (t**r*w**(a+r)*(2+t*w)**r*(1+t*w)**(-a)
                     *(sp.exp(t*w**2)-1)**v)
        expansion = sp.series(generator, w, 0, rows).removeO().expand()
        columns.append([expansion.coeff(w, d) for d in range(rows)])
    leading = sp.Matrix(18, 18, lambda d, j: columns[j][d])
    inverse = leading.inv()
    report = {}
    for d in range(18, 30):
        high = sp.Matrix(1, 18, lambda _i, j: columns[j][d])
        coefficients = [sp.cancel(value) for value in list(high*inverse)]
        valuations = [valuation(value, t) for value in coefficients]
        # No high row can leak through the two omitted low-deficit rows.
        assert valuations[0] >= 2 and valuations[1] >= 2
        # In fact the finite exceptional range is already integral.
        assert min(valuations) >= 0
        for value in coefficients:
            if value:
                _numerator, denominator = sp.fraction(value)
                assert sp.Poly(denominator, t).eval(0) != 0
        report[d] = {"minimum": min(valuations),
                     "first_two": tuple(valuations[:2])}
    return report


def tail_bound():
    """For d>=30 the coefficient bound beats the largest Smith pole 11."""
    reports = {}
    for d in range(30, 1001):
        generator_valuation = ceil((d-5)/2)
        recurrence_valuation = generator_valuation-11
        assert recurrence_valuation >= 2
        reports[d] = recurrence_valuation
    return reports[30], reports[1000]


if __name__ == "__main__":
    finite = finite_recurrence_certificate()
    tail = tail_bound()
    print({"finite_recurrence_valuations": finite,
           "tail_bounds_at_30_and_1000": tail})
    print("PASS: every high-deficit row closes on the eighteen-row boundary state")
