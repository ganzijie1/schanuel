#!/usr/bin/env python3
"""Finite symbolic checks for Note 1771's leading-slope ledger."""

import sympy as sp


def main():
    S, T, delta, A, Cp, ell = sp.symbols(
        "S T delta A Cp ell", positive=True
    )

    # r ~ sqrt((1+delta) S T), hence the exact raw sum has S/4 as
    # the coefficient of T^2 log(T).
    raw_sum = S * T * (T - 1) / 2
    log_r_leader = sp.Rational(1, 2)
    assert sp.expand(raw_sum).coeff(T, 2) * log_r_leader == S / 4

    phi = S * (1 + ell) / 2 - A / delta - Cp * S * ell
    assert sp.simplify(phi.subs(ell, 0) - (S / 2 - A / delta)) == 0
    assert sp.simplify(
        phi.subs(ell, delta)
        - (S / 2 - A / delta + S * delta * (sp.Rational(1, 2) - Cp))
    ) == 0

    coarse_cost = A / delta + Cp * S * delta
    delta_star = sp.sqrt(A / (Cp * S))
    optimized = sp.simplify(coarse_cost.subs(delta, delta_star))
    assert optimized == 2 * sp.sqrt(A * Cp * S)
    # S/2 > 2 sqrt(A Cp S) is equivalent to S > 16 A Cp.
    assert sp.simplify((S / 2) ** 2 - optimized**2) == S * (S - 16 * A * Cp) / 4

    print("Hermite/Liouville slope ledger checks: ok")


if __name__ == "__main__":
    main()
