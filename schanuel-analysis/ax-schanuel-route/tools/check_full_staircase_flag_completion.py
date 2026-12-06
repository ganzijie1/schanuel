"""Explicit polynomial completion of the full-staircase denominator flag."""
import sympy as sp


x = sp.symbols("x")
for n in range(4, 10, 2):
    s = n // 2
    translation = sp.Matrix([
        [x ** (j - i) / sp.factorial(j - i) if j >= i else 0 for j in range(n)]
        for i in range(n)
    ])
    trunc_exp = sp.Matrix([
        [(-1) ** (i - j) * sp.binomial(i, j) if i >= j else 0 for j in range(n)]
        for i in range(n)
    ])
    S = translation * trunc_exp
    assert sp.factor(S.det()) == 1
    assert all(entry.is_polynomial(x) for entry in S.inv())
    B = S[:s, :]

    C = sp.eye(s)
    D = sp.ones(s, s)
    E = sp.diag(*[sp.Integer(i + 2) for i in range(s)])
    block = C.row_join(sp.zeros(s, s)).col_join(D.row_join(E))
    W = sp.simplify(S.inv() * block * S)
    assert sp.simplify(B * W - C * B) == sp.zeros(s, n)
    assert sp.factor(W.det() - E.det()) == 0

print("full-staircase denominator flag has an explicit polynomial completion: passed")
