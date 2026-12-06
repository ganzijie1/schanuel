#!/usr/bin/env python3
"""Exact Bernstein-sign audit for the small actual log-border birth minors."""

from __future__ import annotations

import importlib.util
from math import comb
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
x = sp.symbols("lambda")


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FIT = load("check-log-border-fitting-small-L.py", "birth_bernstein_fitting")


def valuation(poly):
    P = sp.Poly(sp.expand(poly), x, domain=sp.QQ)
    return min(monomial[0] for monomial, coefficient in P.terms() if coefficient)


def bernstein_coefficients(poly):
    P = sp.Poly(sp.expand(poly), x, domain=sp.QQ)
    degree = P.degree()
    power = [P.nth(j) for j in range(degree+1)]
    return [sp.factor(sum(sp.Rational(comb(k, j), comb(degree, j))*power[j]
                          for j in range(k+1)))
            for k in range(degree+1)]


def same_strict_sign(values):
    return all(value > 0 for value in values) or all(value < 0 for value in values)


def audit(L, axis):
    report = FIT.audit(L, axis)
    # ``lambda`` is a Python keyword, so SymPy's string parser treats it as
    # lambda notation before consulting locals.  Rename the printed variable
    # to a parser-safe token first.
    minor = sp.sympify(report["birth_minor"].replace("lambda", "lam"),
                       locals={"lam": x})
    order = valuation(minor)
    reduced = sp.cancel(minor/x**order)
    coefficients = bernstein_coefficients(reduced)
    assert same_strict_sign(coefficients)
    answer = {"L": L, "axis": axis, "birth_labels": report["birth_labels"],
              "birth_minor": str(sp.factor(minor)), "lambda_order": order,
              "reduced_minor": str(sp.factor(reduced)),
              "bernstein_coefficients": [str(c) for c in coefficients],
              "same_strict_sign": True, "minor_at_1": str(minor.subs(x, 1))}
    print(answer, flush=True)
    return answer


if __name__ == "__main__":
    for L in (1, 2):
        for axis in ("X", "Y"):
            audit(L, axis)
    # A first-jet-nonzero minor which nevertheless cancels at lambda=1.
    bad = x**2*(1-x)/2
    assert valuation(bad) == 2 and bad.subs(x, 1) == 0
    print({"minimal_nonbirth_counterexample": str(bad),
           "leading_coefficient_nonzero": True, "value_at_1": 0}, flush=True)
    print("PASS over Q: birth Bernstein signs and minimal cancellation counterexample")
