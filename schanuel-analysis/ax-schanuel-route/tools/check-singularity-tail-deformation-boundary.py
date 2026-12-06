import sympy as sp


t, eps = sp.symbols("t eps")


def log_piece(lo, hi):
    return sum(sp.Rational((-1) ** (r + 1), r) * t**r
               for r in range(lo, hi + 1))


def tail_determinant(D):
    L = D + 1
    shape = [(i, j) for i in range(D + 1)
             for j in range(D + 1 - i)]
    ordered = sorted(shape, key=lambda ij: ij[0] * L + ij[1])
    degrees = [i * L + j for i, j in ordered]
    H = log_piece(1, L) + eps * log_piece(L + 1, max(degrees))
    columns = [sp.expand(H**i * (1 + t)**j) for i, j in ordered]
    matrix = sp.Matrix(len(ordered), len(ordered),
                       lambda r, c: columns[c].coeff(t, degrees[r]))
    return sp.factor(matrix.det())


def audit():
    # A constant zero-dimensional scheme can have a chosen presentation
    # minor that vanishes: (x,(1-e)y,e y)=(x,y) for every e.
    selected_minor = 1 - eps
    assert selected_minor.subs(eps, 0) == 1
    assert selected_minor.subs(eps, 1) == 0

    p1 = tail_determinant(1)
    p2 = tail_determinant(2)
    p3 = tail_determinant(3)
    assert p1 == -1 / sp.Integer(2)
    assert sp.degree(p2, eps) == 2
    assert sp.degree(p3, eps) == 6

    # Normalize by the exact mixed-radix determinant at eps=0.
    q2 = sp.factor(p2 / p2.subs(eps, 0))
    q3 = sp.factor(p3 / p3.subs(eps, 0))
    assert sp.diff(q2, eps).subs(eps, 0) == sp.Rational(117, 80)
    assert q2.subs(eps, 1) == -sp.Rational(11, 160)
    assert sp.diff(q3, eps).subs(eps, 0) == sp.Rational(216105418, 7577955)
    assert q3.subs(eps, 1) == -sp.Rational(169193, 3481123078125)

    print({
        "D2_normalized": q2,
        "D3_degree": sp.degree(q3, eps),
        "D3_linear_ratio": sp.diff(q3, eps).subs(eps, 0),
        "D3_true_over_truncated": q3.subs(eps, 1),
    })
    print("PASS: flat/local singularity data do not control the selected tail minor")


if __name__ == "__main__":
    audit()
