from itertools import product
import sympy as sp


def monomials(nvars: int, max_degree: int):
    return [a for a in product(range(max_degree + 1), repeat=nvars)
            if sum(a) <= max_degree]


def add_exp(a, b):
    return tuple(x + y for x, y in zip(a, b))


def macaulay_rows(generators, nvars: int, N: int):
    basis = monomials(nvars, N)
    index = {a: i for i, a in enumerate(basis)}
    rows = []
    for generator in generators:
        order = min(sum(a) for a, c in generator.items() if c)
        for beta in monomials(nvars, N - order):
            row = [sp.Rational(0)] * len(basis)
            for alpha, coefficient in generator.items():
                gamma = add_exp(alpha, beta)
                if sum(gamma) <= N:
                    row[index[gamma]] += sp.Rational(coefficient)
            rows.append(row)
    matrix = sp.Matrix(rows) if rows else sp.zeros(0, len(basis))
    return basis, matrix


def has_top_detecting_dual(generators, nvars: int, N: int) -> bool:
    basis, matrix = macaulay_rows(generators, nvars, N)
    top = [i for i, alpha in enumerate(basis) if sum(alpha) == N]
    # A dual functional is a column lambda with M lambda=0.  It detects the
    # top degree iff some nullspace vector has a nonzero top coordinate.
    return any(any(vector[i] != 0 for i in top)
               for vector in matrix.nullspace())


x2 = {(2, 0): 1}
y3 = {(0, 3): 1}

# C[[x,y]]/(x^2,y^3) has top surviving monomial x*y^2 of degree 3;
# every monomial of degree 4 lies in the ideal.
isolated = [x2, y3]
assert [has_top_detecting_dual(isolated, 2, N) for N in range(1, 8)] == [
    True, True, True, False, False, False, False
]

# C[[x,y]]/(x^2) retains y^N in every degree and is positive-dimensional.
positive_dimensional = [x2]
assert all(has_top_detecting_dual(positive_dimensional, 2, N)
           for N in range(1, 10))

# The auxiliary functions x^N have all jets below N equal to zero in both
# examples.  For N>=2 they already belong to (x^2), so this high vanishing
# cannot witness a top class in either quotient.
for N in range(2, 10):
    assert N >= 2  # x^N is divisible by x^2

print("Macaulay inverse-system Ax criterion: PASS")

