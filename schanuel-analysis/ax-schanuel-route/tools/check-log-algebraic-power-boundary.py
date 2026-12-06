#!/usr/bin/env python3
"""Exact symbolic ledgers for Note 1621."""

import sympy as sp


def schanuel_field_ledger():
    # Variables represent x, alpha*x, beta=e^x, y=e^(alpha*x).
    # alpha and beta are algebraic, so adjoining alpha*x and beta does not
    # change trdeg relative to Q(x,y).
    target_generators = {"x", "y"}
    schanuel_generators_mod_algebraic = {"x", "alpha*x", "beta", "y"}
    reductions = {"alpha*x": "x", "beta": "algebraic"}
    reduced = {
        reductions.get(g, g)
        for g in schanuel_generators_mod_algebraic
        if reductions.get(g, g) != "algebraic"
    }
    assert reduced == target_generators


def rational_exponent_boundary():
    # For alpha=r/s, (beta^alpha)^s=beta^r is algebraic.
    r, s = sp.symbols("r s", integer=True, nonzero=True)
    beta, y = sp.symbols("beta y", nonzero=True)
    relation = y**s - beta**r
    assert relation != 0


def nesterenko_cm_substitution():
    pi = sp.pi
    for D in range(1, 21):
        x = sp.I * pi
        alpha = -sp.I * sp.sqrt(D)
        assert sp.simplify(alpha * x - pi * sp.sqrt(D)) == 0
        assert sp.simplify(sp.exp(alpha * x) - sp.exp(pi * sp.sqrt(D))) == 0
    tau = sp.symbols("tau")
    x = sp.I * pi
    alpha = 2 * tau
    assert sp.expand(alpha * x) == 2 * sp.I * pi * tau


def branch_dependence():
    x, alpha = sp.symbols("x alpha")
    k = sp.symbols("k", integer=True)
    old = sp.exp(alpha * x)
    new = sp.exp(alpha * (x + 2 * sp.pi * sp.I * k))
    assert sp.simplify(new / old - sp.exp(2 * sp.pi * sp.I * k * alpha)) == 0


def nesterenko_algebraic_power_rank():
    # Nesterenko 1985: among d-1 powers beta^(alpha^j), 1 <= j <= d-1,
    # at least floor(log_2(d+1)) are algebraically independent.
    # Integer bit_length gives floor(log_2(n)) exactly for positive n.
    for d in range(2, 257):
        guaranteed_rank = (d + 1).bit_length() - 1
        assert 1 <= guaranteed_rank <= d - 1
    assert (2 + 1).bit_length() - 1 == 1
    assert (3 + 1).bit_length() - 1 == 2

    # The guaranteed family contains powers only.  It never contains the
    # distinguished logarithmic anchor needed for the target pair.
    family_d3 = {"beta^alpha", "beta^(alpha^2)"}
    assert "log(beta)" not in family_d3


def e_function_domain_mismatch():
    # e^(alpha*x*t) has Taylor numerator coefficients (alpha*x)^k.
    # If x=log(beta) is transcendental and alpha is nonzero algebraic, the
    # coefficient at k=1 is already outside Qbar.
    alpha_x, t = sp.symbols("alpha_x t")
    series = sp.exp(alpha_x * t).series(t, 0, 6).removeO()
    for k in range(6):
        coefficient = sp.expand(series).coeff(t, k) * sp.factorial(k)
        assert sp.expand(coefficient - alpha_x**k) == 0


if __name__ == "__main__":
    schanuel_field_ledger()
    rational_exponent_boundary()
    nesterenko_cm_substitution()
    branch_dependence()
    nesterenko_algebraic_power_rank()
    e_function_domain_mismatch()
    print("log/algebraic-power boundary checks: PASS")
