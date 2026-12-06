"""Exact finite audits for Note 1761's ECT kernel-evaluation argument."""

import itertools

import sympy as s


x = s.symbols("x")


def kernel_basis(points, k):
    # Coefficients of A and B in A(x)+y B(x).
    matrix = s.Matrix([
        [point**d for d in range(k+1)]
        + [value*point**d for d in range(k+1)]
        for point, value in points
    ])
    assert matrix.rank() == 2*k
    kernel = matrix.nullspace()
    assert len(kernel) == 2
    rows = []
    for vector in kernel:
        A = sum(vector[d]*x**d for d in range(k+1))
        B = sum(vector[k+1+d]*x**d for d in range(k+1))
        rows.append((s.expand(A), s.expand(B)))
    return rows


def audit(processed_rows, width=2):
    # alpha=1/3 and rows 0,1,2 have distinct abscissae; b^alpha=2 exactly.
    base, alpha, theta = s.Integer(8), s.Rational(1, 3), s.Integer(2)
    old_labels = [(i, j) for j in range(processed_rows)
                  for i in range(width)]
    assert len(old_labels) % 2 == 0
    old = [(s.Rational(i)+alpha*j, base**i*theta**j)
           for i, j in old_labels]
    k = len(old)//2
    rows = kernel_basis(old, k)
    S = s.Matrix(rows)
    for point, value in old:
        assert S.subs(x, point)*s.Matrix([1, value]) == s.zeros(2, 1)

    candidates = [(s.Rational(i)+alpha*j, base**i*theta**j)
                  for j in range(processed_rows, 3)
                  for i in range(3)]
    for left, right in itertools.combinations(candidates, 2):
        p, u = left
        q, v = right
        transformed = s.Matrix.hstack(
            S.subs(x, p)*s.Matrix([1, u]),
            S.subs(x, q)*s.Matrix([1, v]))
        assert transformed.det() != 0


for rows in range(1, 3):
    audit(rows)

print("PASS: every unused pair is legal after real exponential specialization")

