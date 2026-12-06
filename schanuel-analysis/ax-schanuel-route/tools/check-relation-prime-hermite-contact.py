import sympy as sp


X, Y, a = sp.symbols("X Y a", nonzero=True)
P = X + Y + 1
U = X**2 + 2 * Y + 3


def D(f):
    return sp.expand(sp.diff(f, X) + a * Y * sp.diff(f, Y))


def D_n(f, n):
    for _ in range(n):
        f = D(f)
    return sp.expand(f)


def p_order(f, limit=12):
    f = sp.Poly(sp.expand(f), X, domain=sp.QQ.frac_field(a, Y))
    p = sp.Poly(P, X, domain=sp.QQ.frac_field(a, Y))
    order = 0
    while order < limit:
        q, r = sp.div(f, p)
        if not r.is_zero:
            break
        order += 1
        f = q
    return order


assert p_order(D(P)) == 0

for T in range(1, 7):
    Q = sp.expand(P**T * U)
    current = Q
    for r in range(T + 1):
        assert p_order(current) == T - r
        current = D(current)


for T in range(1, 7):
    Q = sp.expand(P**T * U)
    residue = sp.rem(
        sp.Poly(D_n(Q, T), X, domain=sp.QQ.frac_field(a, Y)),
        sp.Poly(P, X, domain=sp.QQ.frac_field(a, Y)),
    ).as_expr()
    expected = sp.rem(
        sp.Poly(sp.factorial(T) * D(P) ** T * U, X, domain=sp.QQ.frac_field(a, Y)),
        sp.Poly(P, X, domain=sp.QQ.frac_field(a, Y)),
    ).as_expr()
    assert sp.simplify(residue - expected) == 0


print("relation-prime Hermite-contact checks: PASS")
