from __future__ import annotations

import itertools
import sympy as sp


def valuation(expr, theta):
    poly = sp.Poly(sp.expand(expr), theta)
    return min(k[0] for k, c in poly.terms() if c != 0)


def exact_smith_exponents(T=4, r=3):
    theta = sp.symbols("Theta")
    alpha = sp.Rational(7, 3)  # no collisions in the 3 by 3 test box
    b = sp.Integer(2)
    cols = [(i, j) for i in range(r) for j in range(r)]
    cols.sort(key=lambda c: sp.Rational(c[0]) + alpha * c[1])
    cols = cols[: 2 * T]
    rows = []
    for n in range(2):
        for t in range(T):
            rows.append([
                (i + alpha*j)**t * b**(i*n) * theta**(j*n)
                for i, j in cols
            ])
    M = sp.Matrix(rows)
    d = [0]
    size = 2 * T
    for k in range(1, size + 1):
        best = None
        for rs in itertools.combinations(range(size), k):
            for cs in itertools.combinations(range(size), k):
                det = sp.cancel(M.extract(rs, cs).det(method="berkowitz"))
                if det != 0:
                    v = valuation(det, theta)
                    best = v if best is None else min(best, v)
                    if best == 0:
                        break
            if best == 0:
                break
        assert best is not None
        d.append(best)
    exponents = [d[k] - d[k-1] for k in range(1, size + 1)]
    levels = sorted(j for _, j in cols)
    predicted = [0] * T + levels[:T]
    assert exponents == predicted
    return cols, exponents


def check_tropical_distribution():
    for T, r in [(3, 3), (5, 4), (8, 5), (12, 6)]:
        levels = sorted(j for j in range(r) for _ in range(r))[: 2*T]
        predicted = [0] * T + levels[:T]
        cumulative = [sum(predicted[:k]) for k in range(1, 2*T + 1)]
        for ell in range(1, T + 1):
            assert cumulative[T + ell - 1] == sum(levels[:ell])
        assert max(predicted) == levels[T-1]


def check_direct_crt_powers_and_displacement():
    alpha = sp.Rational(7, 3)
    T, width = 6, 8
    C = sp.Matrix([
        [sp.binomial(alpha*j, k) for j in range(width)]
        for k in range(T)
    ])
    M = sp.Matrix([
        [sp.binomial(alpha, k-ell) if ell <= k else 0
         for ell in range(T)]
        for k in range(T)
    ])
    for j in range(width - 1):
        assert M * C[:, j] == C[:, j+1]
    # With the left-shifted column matrix, only one boundary column remains.
    shifted = sp.zeros(T, width)
    for j in range(width - 1):
        shifted[:, j] = C[:, j+1]
    displacement = shifted - M * C
    assert displacement.rank() <= 1


if __name__ == "__main__":
    cols, exponents = exact_smith_exponents()
    check_tropical_distribution()
    check_direct_crt_powers_and_displacement()
    print("theta Smith layer-quantile checks passed")
    print("columns:", cols)
    print("exponents:", exponents)

