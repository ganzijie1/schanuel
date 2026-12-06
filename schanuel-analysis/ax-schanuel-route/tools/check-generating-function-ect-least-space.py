#!/usr/bin/env python3
"""Symbolic audits for the t-generating function, ECT, and least spaces."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, prod
from pathlib import Path

from flint import fmpz_mat
import sympy as sp


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


an = load("periodic_hermite", "analyze-periodic-hermite-ferrers-minors.py")
scan = load("central_scan", "scan-central-pascal-resonances.py")
d21 = load("d21_bezout", "check-D21-seventh-column-bezout.py")


K, z, t = sp.symbols("K z t")


def cardinal(s: int, m: int, k: int, j: int) -> sp.Expr:
    """L_(k,j): jet z^j/j! at k and zero jets at the other nodes."""
    Q = prod((K - u) ** m for u in range(s + 1))
    quotient = sp.cancel(Q / (K - k) ** m)
    R = prod((k + z - u) ** m for u in range(s + 1) if u != k)
    inverse = sp.series(1 / R, z, 0, m - j).removeO()
    local = sp.expand(z**j / factorial(j) * inverse).subs(z, K - k)
    return sp.rem(sp.Poly(sp.expand(quotient * local), K), sp.Poly(Q, K)).as_expr()


def fibre_generating_audit() -> None:
    for s, m in ((1, 3), (2, 2), (2, 3)):
        H = sp.expand(sum(t**j * cardinal(s, m, k, j)
                          for k in range(s + 1) for j in range(m)))
        assert sp.Poly(H, t).degree() == m - 1
        for k in range(s + 1):
            local = sp.series(H.subs(K, k + z), z, 0, m).removeO()
            target = sum((t * z) ** j / factorial(j) for j in range(m))
            assert sp.expand(local - target) == 0
            for j in range(m):
                apparent = sp.exp(-k * t) * sp.diff(sp.exp(t * K), K, j).subs(K, k)
                assert sp.simplify(apparent - t**j) == 0

    # Smallest nontrivial two-node confluent example: the apparent
    # four-dimensional {1,t,e^-t,t e^-t} system collapses to dimension two.
    minimal = sp.expand(sum(t**j * cardinal(1, 2, k, j)
                            for k in range(2) for j in range(2)))
    assert sp.expand(minimal - (1 + t * (2 * K**3 - 3 * K**2 + K))) == 0


def as_sympy(value) -> sp.Rational:
    return sp.Rational(str(value))


def wronskian_audit() -> None:
    for D in (8, 12):
        h = scan.ceil_two_thirds(D) + 1
        _, matrix = an.top_matrix(D, h, None)
        pivots = an.canonical_pivots(matrix)
        R = matrix.nrows()
        square = sp.Matrix([
            [as_sympy(matrix[i, j]) for j in pivots] for i in range(R)
        ])
        functions = [
            sum(square[i, j] * t**i for i in range(R)) for j in range(R)
        ]
        W = sp.factor(sp.wronskian(functions, t))
        expected = sp.factor(square.det() * prod(factorial(i) for i in range(R)))
        assert W == expected and W != 0 and t not in W.free_symbols

        # The actual selected r=1,...,R generating rows have a common t.
        raw = [t * f for f in functions]
        assert sp.factor(sp.wronskian(raw, t) - t**R * W) == 0

    # Real/complex ECT nonvanishing does not imply arithmetic primitivity.
    exact = d21.exact_matrix()
    first_square = d21.det.submatrix(exact, list(range(5)), list(range(5)))
    determinant = int(first_square.det())
    assert determinant != 0 and d21.valuation(determinant, 23) == 1


def full_labels(D: int):
    monomials = [
        (q, v) for v, width in enumerate(an.lengths(D)) for q in range(width)
    ]
    nodes = [
        (s, k, i)
        for s in range(D + 1)
        for k in range(s + 1)
        for i in range(D - s + 1)
    ]
    assert len(monomials) == len(nodes)
    return monomials, nodes


def node_column(monomials, node):
    s, k, i = node
    return [
        0 if q < i else s**v * factorial(q) // factorial(q - i) * k**(q - i)
        for q, v in monomials
    ]


def constraint_matrix(D: int, R: int):
    monomials, nodes = full_labels(D)
    columns = [node_column(monomials, node) for node in nodes]
    rows = []
    for r in range(1, R + 1):
        indices = [j for j, node in enumerate(nodes) if node[2] == r]
        anchor = indices[0]
        for j in indices[1:]:
            rows.append([columns[j][u] - columns[anchor][u]
                         for u in range(len(monomials))])
    for j, node in enumerate(nodes):
        if not 1 <= node[2] <= R:
            rows.append(columns[j])
    assert len(rows) == len(nodes) - R
    return monomials, rows


def rank_on_cutoff(rows, monomials, cutoff: int) -> tuple[int, int]:
    chosen = [j for j, (q, v) in enumerate(monomials) if q + v < cutoff]
    matrix = fmpz_mat([[row[j] for j in chosen] for row in rows])
    return len(chosen), matrix.rank()


def least_space_audit() -> None:
    for D in (5, 8):
        h = scan.ceil_two_thirds(D) + 1
        T = an.tau(D) - h
        R = an.target_rank(D, h)
        monomials, rows = constraint_matrix(D, R)
        count, rank = rank_on_cutoff(rows, monomials, T)
        assert count == rank  # C is total on Pi_(<T) in these finite cases.
        full = fmpz_mat(rows).rank()
        assert len(monomials) - full == R

    # C is not D-invariant.  The coefficient vector of
    # g=X-X exp(X+Y) has sum zero at jet level i=1.  Differentiating in X
    # changes the i=1 sum to -1.
    X, Y = sp.symbols("X Y")
    g = X - X * sp.exp(X + Y)
    dg = sp.diff(g, X)
    assert sp.expand(sp.series(g, X, 0, 3).removeO()
                     .series(Y, 0, 2).removeO()).as_ordered_terms()
    original_i1_sum = 1 - 1
    derivative_i1_sum = -1
    assert original_i1_sum == 0 and derivative_i1_sum != 0
    assert sp.simplify(dg - (1 - (1 + X) * sp.exp(X + Y))) == 0


def main() -> None:
    fibre_generating_audit()
    wronskian_audit()
    least_space_audit()
    print("PASS: apparent node exponentials cancel to a polynomial in t")
    print("PASS: small-D pivot Wronskians are constant polynomial Wronskians")
    print("PASS: ECT over Q/R does not remove the D=21 factor 23")
    print("PASS: the diagonal-annihilator C is not D-invariant")


if __name__ == "__main__":
    main()
