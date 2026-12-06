#!/usr/bin/env python3
"""Exact checks for Note 1506: repeated p-Spencer recontact ledger."""

from __future__ import annotations

from math import comb, factorial, prod

import sympy as sp


def primes_upto(n: int) -> list[int]:
    out = []
    for q in range(2, n + 1):
        if all(q % d for d in range(2, int(q**0.5) + 1)):
            out.append(q)
    return out


def vp(n: int, p: int) -> int:
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def vp_factorial(n: int, p: int) -> int:
    e = 0
    while n:
        n //= p
        e += n
    return e


def delta(f, x, y):
    return sp.diff(f, x) + y * sp.diff(f, y)


def iterate(op, f, n: int):
    for _ in range(n):
        f = op(f)
    return sp.expand(f)


def check_contact_reset() -> None:
    x, y = sp.symbols("x y")
    p = 5
    E = sum((-x) ** j / factorial(j) for j in range(p))
    F = sp.expand(factorial(p - 1) * (y * E - 1))
    jets = [iterate(lambda h: delta(h, x, y), F, j).subs({x: 0, y: 1})
            for j in range(p + 1)]
    assert jets[:p] == [0] * p and jets[p] == factorial(p - 1)
    C = sp.expand((iterate(lambda h: delta(h, x, y), F, p)
                   - delta(F, x, y) + sp.diff(F, x)) / p)
    assert C == 4 * x**3 * y + 12 * x**2 * y + 24 * x * y
    cjets = [iterate(lambda h: delta(h, x, y), C, j).subs({x: 0, y: 1})
             for j in range(2)]
    assert cjets == [0, 24]


def check_monomial_formula() -> None:
    x, y = sp.symbols("x y")
    for p in primes_upto(7):
        for a in range(0, 7):
            for b in range(0, 5):
                f = x**a * y**b
                direct = sp.expand((iterate(lambda h: delta(h, x, y), f, p)
                                    - delta(f, x, y) + sp.diff(f, x)) / p)
                rhs = sp.Integer((b**p - b) // p) * f
                falling = 1
                for k in range(1, min(p, a) + 1):
                    falling *= a - k + 1
                    coeff = sp.Rational(comb(p, k) * falling * b ** (p-k), p)
                    assert coeff.q == 1
                    rhs += coeff * x ** (a-k) * y**b
                assert sp.expand(direct - rhs) == 0


def check_ledgers() -> None:
    equality = []
    for p in primes_upto(31):
        for r in range(1, 15):
            for S in range(1, 12):
                T = S + r * p
                A = factorial(T - 1) // factorial(S - 1)
                ell = vp_factorial(T - 1, p) - vp_factorial(S - 1, p)
                assert vp(A, p) == ell
                assert p**ell <= A
                if S == 1:
                    assert ell == r + vp_factorial(r, p)
                    if p**ell == A:
                        equality.append((p, r, S, T))
    assert equality == [(2, 1, 1, 3)]


def layer_modulus(T: int, r: int, bad: set[int] | None = None) -> int:
    bad = bad or set()
    # Corrected theorem: one p per one-dimensional order-r line, not p**r.
    return prod(p for p in primes_upto((T - 1) // r) if p not in bad)


def check_filtered_content() -> None:
    # One quotient line per r: rank R, not the number of multi-indices.
    for T in range(5, 80):
        for R in range(1, min(10, T // 2) + 1):
            layers = [layer_modulus(T, r) for r in range(1, R + 1)]
            total = prod(layers)
            for p in primes_upto(T):
                m = min(R, (T - 1) // p)
                assert vp(total, p) == m
            # A diagonal filtered model has rank R and exact determinant
            # content equal to the product of its R line factors.
            diagonal = sp.diag(*layers)
            assert diagonal.rank() == R
            assert int(diagonal.det()) == total


def check_commutativity_does_not_give_p_squared() -> None:
    x, y = sp.symbols("x y")
    p = 2
    E = sum((-x)**j / factorial(j) for j in range(5))
    H = sp.expand(factorial(4) * (y * E - 1))
    F = sp.expand((1 + x) * H)

    def d(h):
        return delta(h, x, y)

    def Q(h):
        return sp.expand(iterate(d, h, p) - d(h))

    def C(h):
        return sp.expand((Q(h) + sp.diff(h, x)) / p)

    at_v = {x: 0, y: 1}
    jets = [iterate(d, F, j).subs(at_v) for j in range(5)]
    assert jets == [0] * 5

    # Operators commute, but the mixed C*Q term survives restriction.
    assert sp.expand(d(C(F)) - C(d(F))) == 0
    dx2 = sp.diff(F, x, 2).subs(at_v)
    four_c2 = (4 * C(C(F))).subs(at_v)
    cq = C(Q(F)).subs(at_v)
    q2 = Q(Q(F)).subs(at_v)
    assert (dx2, four_c2, cq, q2) == (-24, 24, 12, 0)
    assert dx2 == four_c2 - 4 * cq + q2
    assert dx2 != four_c2

    # The valid statement is only modulo p: d_x^r F agrees with (-Q)^r F.
    assert int(dx2 - Q(Q(F)).subs(at_v)) % p == 0


def main() -> None:
    check_contact_reset()
    check_monomial_formula()
    check_ledgers()
    check_filtered_content()
    check_commutativity_does_not_give_p_squared()
    print("PASS: reset, p-not-p^r counterexample, Smith lengths, corrected content")


if __name__ == "__main__":
    main()
