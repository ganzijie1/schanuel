"""Exact symbolic verification of the monic-division Koszul SDR."""

import sympy as sp

x, y = sp.symbols("x y")


def div_x(q, f):
    quotient, remainder = sp.div(sp.Poly(q, x, domain=sp.QQ.frac_field(y)),
                                 sp.Poly(f, x, domain=sp.QQ.frac_field(y)))
    return sp.expand(quotient.as_expr()), sp.expand(remainder.as_expr())


def div_y(q, g):
    quotient, remainder = sp.div(sp.Poly(q, y, domain=sp.QQ.frac_field(x)),
                                 sp.Poly(g, y, domain=sp.QQ.frac_field(x)))
    return sp.expand(quotient.as_expr()), sp.expand(remainder.as_expr())


def h0(q, f, g):
    qf, rf = div_x(q, f)
    qg, remainder = div_y(rf, g)
    return qf, qg, remainder


def h1(a, b, f):
    qb, _rb = div_x(b, f)
    return qb


def check_pair(f, g, tests):
    for q, a, b, c in tests:
        qf, qg, remainder = h0(q, f, g)
        assert sp.expand(f*qf + g*qg + remainder - q) == 0

        left_a, left_b, _ = h0(f*a + g*b, f, g)
        overlap = h1(a, b, f)
        assert sp.expand(left_a - g*overlap - a) == 0
        assert sp.expand(left_b + f*overlap - b) == 0

        assert sp.expand(h1(-g*c, f*c, f) - c) == 0


if __name__ == "__main__":
    tests = []
    for n in range(1, 7):
        q = (x + 2*y + 1)**n + x**(n+2)*y
        a = x**n + y**(n+1) + 2
        b = (x-y)**n + x*y
        c = x**(n-1) + y**n
        tests.append((q, a, b, c))

    pairs = [
        (x**2+x+1, y**3-2*y+1),
        (x**3-2*x+5, y**2+y+3),
        (sp.prod(x-m for m in range(5)), sp.prod(y-m for m in range(5))),
        (sp.prod(x-m for m in range(7)), sp.prod(y-m for m in range(7))),
    ]
    for f, g in pairs:
        check_pair(sp.expand(f), sp.expand(g), tests)
    print("PASS: monic frequency-grid Koszul strong deformation retract")

