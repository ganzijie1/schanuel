"""Exact audits for Note 1760's rowwise Casoratian divisor theorem."""

import sympy as s


x, tau = s.symbols("x tau")


def pade_row(nodes, values, k, top=True):
    if top:
        # A is monic of degree k; B has degree below k.
        unknown = s.symbols(f"u0:{2*k}")
        A = x**k + sum(unknown[i]*x**i for i in range(k))
        B = sum(unknown[k+i]*x**i for i in range(k))
    else:
        # D is monic of degree k; C has degree below k.
        unknown = s.symbols(f"v0:{2*k}")
        C = sum(unknown[i]*x**i for i in range(k))
        D = x**k + sum(unknown[k+i]*x**i for i in range(k))
        A, B = C, D
    equations = [s.expand(A.subs(x, node) + value*B.subs(x, node))
                 for node, value in zip(nodes, values)]
    solution = s.solve(equations, unknown, dict=True)[0]
    return s.expand(A.subs(solution)), s.expand(B.subs(solution))


def sample_matrix(row_count, width=4):
    alpha, base, theta = s.Rational(2, 7), s.Integer(2), s.Integer(3)
    labels = [(i, j) for j in range(row_count) for i in range(width)]
    nodes = [s.Rational(i) + alpha*j for i, j in labels]
    values = [base**i * theta**j for i, j in labels]
    k = len(labels)//2
    A, B = pade_row(nodes, values, k, True)
    C, D = pade_row(nodes, values, k, False)
    S = s.Matrix([[A, B], [C, D]])
    return S, labels, nodes, values, alpha, base


def audit_rows(row_count):
    S, labels, nodes, values, alpha, base = sample_matrix(row_count)
    A, B, C, D = S[0, 0], S[0, 1], S[1, 0], S[1, 1]
    for node, value in zip(nodes, values):
        assert S.subs(x, node) * s.Matrix([1, value]) == s.zeros(2, 1)
    determinant = s.factor(S.det())
    expected = s.prod(x-node for node in nodes)
    assert s.expand(determinant-expected) == 0

    F = s.expand(base*A*B.subs(x, x+1)-B*A.subs(x, x+1))
    divisor = s.prod(x-(i+alpha*j)
                     for j in range(row_count) for i in range(3))
    quotient = s.cancel(F/divisor)
    assert s.denom(quotient) == 1
    assert s.degree(quotient, x) <= row_count-1
    assert quotient != 0

    # Independent audit of the terminal high-wedge identity.
    start = s.Rational(5) + alpha*row_count
    scale = s.Rational(7, 3)
    def column(point, weight):
        pair = S.subs(x, point)*s.Matrix([1, weight])
        return s.Matrix([pair[0], point*pair[0], pair[1]])
    H0 = column(start, scale*tau)
    H1 = column(start+1, base*scale*tau)
    W = H0.cross(H1)
    coefficient_matrix = s.Matrix([
        [s.Poly(entry, tau).coeff_monomial(tau**degree) for entry in W]
        for degree in range(3)
    ])
    lhs = s.factor(coefficient_matrix.det())
    rhs = s.factor(-base*scale**3*S.det().subs(x, start)
                   *S.det().subs(x, start+1)*F.subs(x, start))
    assert s.factor(lhs-rhs) == 0


for rows in range(1, 4):
    audit_rows(rows)

print("PASS: one Casoratian boundary degree remains per processed row")

