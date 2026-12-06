"""Exact audit for Note 1751's valuation-initial exterior formula."""

import itertools

import sympy as s


q, z, u = s.symbols("q z u")
B = s.Integer(3)


def v(m, x):
    return s.Matrix([x**r for r in range(m)])


def interpolant(m):
    nodes = [q + h for h in range(m + 1)]
    lagrange = [
        s.prod((z - nodes[t]) / (nodes[h] - nodes[t])
               for t in range(m + 1) if t != h)
        for h in range(m + 1)
    ]
    return sum((lagrange[h] * B**h * v(m, nodes[h])
                for h in range(m + 1)), s.zeros(m, 1))


def det_with_positions(m, columns):
    return s.expand(s.Matrix.hstack(*columns, v(m, z)).det())


def predicted_row(m, d, ell, R):
    overlap = [a for a in range(1, m) if 0 <= a - d <= m]
    outside = [a for a in range(1, m) if a not in overlap]
    u0 = B**d
    rd = {a: R.subs(z, a).subs(q, d) for a in range(1, m)}
    error = {
        a: -u0 * R.subs(z, a).diff(q).subs(q, d) for a in overlap
    }
    fixed = {a: B**a * v(m, a) - u0 * rd[a] for a in outside}

    answer = 0
    if ell <= len(overlap):
        choices = itertools.combinations(overlap, ell)
        for chosen_tuple in choices:
            chosen = set(chosen_tuple)
            columns = []
            for a in range(1, m):
                if a in overlap:
                    columns.append(-rd[a] if a in chosen else error[a])
                else:
                    columns.append(fixed[a])
            answer += det_with_positions(m, columns)
    else:
        choices = itertools.combinations(outside, ell - len(overlap))
        for chosen_tuple in choices:
            chosen = set(chosen_tuple)
            columns = []
            for a in range(1, m):
                if a in overlap:
                    columns.append(-rd[a])
                else:
                    columns.append(-rd[a] if a in chosen else fixed[a])
            answer += det_with_positions(m, columns)
    return s.expand(s.factorial(ell) * answer)


def audit(m):
    R = interpolant(m)
    fixed_columns = [B**a * v(m, a) - u * R.subs(z, a)
                     for a in range(1, m)]
    A = det_with_positions(m, fixed_columns)
    for d in range(-(m - 1), m):
        h = m - 1 if d == 0 else m - abs(d)
        overlap = [a for a in range(1, m) if 0 <= a - d <= m]
        assert len(overlap) == h
        rows = []
        for ell in range(m):
            weight = max(h - ell, 0)
            actual = s.cancel(s.diff(A, u, ell).subs(u, B**d)
                              / (q - d)**weight).subs(q, d)
            predicted = predicted_row(m, d, ell, R)
            assert s.expand(actual - predicted) == 0
            rows.append([s.Poly(predicted, z).coeff_monomial(z**r)
                         for r in range(m)])
        assert s.Matrix(rows).det() != 0


for size in range(1, 6):
    audit(size)

print("PASS: collision units are valuation-initial exterior transitions")

