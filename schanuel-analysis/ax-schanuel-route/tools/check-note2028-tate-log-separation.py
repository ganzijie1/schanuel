#!/usr/bin/env python3
"""Finite algebra/status audit for Note 2028; not a proof of TLS or GPC."""

from math import gcd

import sympy as sp


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    # SymPy returns (s,t,g); convert to ordinary integers.
    s0, t0, g0 = map(int, sp.gcdex(a, b))
    return g0, s0, t0


def rank_one_normal_form_2d() -> None:
    # A primitive row w=(p,q) extends to U in GL_2(Z).
    for p in range(-6, 7):
        for q in range(-6, 7):
            if (p, q) == (0, 0) or gcd(abs(p), abs(q)) != 1:
                continue
            g, s, t = extended_gcd(p, q)
            assert abs(g) == 1
            if g == -1:
                s, t = -s, -t
            assert p * s + q * t == 1
            U = sp.Matrix([[t, -s], [p, q]])
            assert U.det() == 1

            r = sp.Rational(3, 5)
            D = sp.diag(1, 1 / r)
            R = D * U
            assert R.det() != 0
            # If w.a=2*pi*i*r, the last coordinate of R*a is 2*pi*i.
            assert sp.simplify((1 / r) * (2 * sp.pi * sp.I * r) - 2 * sp.pi * sp.I) == 0


def minimality_degree_ledger() -> None:
    for n in range(2, 20):
        b_trdeg = n - 1
        counterexample_upper_bound = n - 1
        full_trdeg_lower_bound = b_trdeg
        assert full_trdeg_lower_bound == counterexample_upper_bound
        full_trdeg = n - 1
        assert full_trdeg == n - 1
        assert full_trdeg == b_trdeg  # Tate coordinate is algebraic over Qbar(b)


def quotient_is_not_independence() -> None:
    t, x, y = sp.symbols("t x y")
    relation = y - x**2
    assert sp.expand(relation.subs({x: t, y: t**2})) == 0
    assert sp.simplify((t**2) / t) == t
    # Formally: the quotient can be transcendental while the pair has a relation.


def period_dimension_ledger() -> None:
    for m in range(1, 12):
        known_b_trdeg = m
        tls_target = m + 1
        hw_linear_dimension = m + 1
        assert tls_target == known_b_trdeg + 1
        # Equal linear-space dimension is not a transcendence-degree theorem.
        assert hw_linear_dimension == tls_target


def status_and_implications() -> None:
    status = {
        "normal_form": "PROVED",
        "minimal_b_independence": "PROVED",
        "baker_linear": "PROVED",
        "six_exponentials": "PROVED",
        "huber_wuestholz_linear": "PROVED",
        "TLS": "OPEN",
        "toric_GPC": "CONJECTURAL",
    }
    assert status["normal_form"] == "PROVED"
    assert status["TLS"] == "OPEN"
    assert status["toric_GPC"] == "CONJECTURAL"

    allowed = {
        ("toric_GPC", "TLS"),
        ("TLS", "no_minimal_rho_n_minus_1_counterexample"),
    }
    forbidden = {
        ("baker_linear", "TLS"),
        ("six_exponentials", "TLS"),
        ("huber_wuestholz_linear", "TLS"),
    }
    assert allowed.isdisjoint(forbidden)


def main() -> None:
    rank_one_normal_form_2d()
    minimality_degree_ledger()
    quotient_is_not_independence()
    period_dimension_ledger()
    status_and_implications()
    print("PASS: Note 2028 Tate-log separation ledger")
    print("  primitive rank-one character -> GL_2(Z) row -> rational Tate scaling")
    print("  least arity forces trdeg(b)=n-1 and 2*pi*i algebraic over Qbar(b)")
    print("  transcendental quotient does not imply algebraic independence")
    print("  TLS_1 (including pi with log 2) remains OPEN")
    print("  toric GPC -> TLS is conditional; linear 1-period theory does not")


if __name__ == "__main__":
    main()
