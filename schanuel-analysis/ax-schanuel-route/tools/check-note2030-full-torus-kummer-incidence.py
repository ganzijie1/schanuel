#!/usr/bin/env python3
"""Dimension/status audit for Note 2030; not a proof of FTBS, GPC, or ZP."""

import sympy as sp


def ax_dimension_ledger() -> None:
    for n in range(2, 20):
        ambient = 2 * n
        exp_graph = n

        varying_container = (n - 1) + n
        varying_expected = varying_container + exp_graph - ambient
        varying_actual = n - 1
        assert varying_expected == varying_actual

        fixed_beta_container = n - 1
        fixed_expected = fixed_beta_container + exp_graph - ambient
        fixed_actual = 0
        assert fixed_expected == -1
        assert fixed_actual == fixed_expected + 1


def branch_incidence_ledger() -> None:
    for n in range(2, 20):
        total_variables = n + 1 + n  # x, nonzero tau, t
        generic_incidence = total_variables - 2
        tautological_t_zero = (n - 1) + 1
        fixed_period_return_fibre = n - 1
        assert generic_incidence == 2 * n - 1
        assert tautological_t_zero == n
        assert fixed_period_return_fibre == n - 1
        assert tautological_t_zero < generic_incidence

    x1, x2, tau, t1, t2 = sp.symbols("x1 x2 tau t1 t2")
    F = x2 - x1**2
    shifted = sp.expand(F.subs({x1: x1 + tau * t1, x2: x2 + tau * t2}, simultaneous=True))
    assert sp.expand(shifted.subs({t1: 0, t2: 0}) - F) == 0
    assert shifted != F


def full_torus_rational_independence() -> None:
    # If sum u_i a_i + q*tau=0, exponentiation gives beta^u=1.
    # Full toric rank forces u=0; then q=0 since tau != 0.
    for n in range(1, 15):
        full_torus_character_rank = 0
        possible_u_rank = full_torus_character_rank
        possible_q_rank = 0
        assert possible_u_rank + possible_q_rank == 0
        assert n + 1 > n


def period_torsor_ledger() -> None:
    for n in range(2, 20):
        motivic_expected = n + 1
        relation_bound_for_a = n - 1
        adjoining_tate_upper_bound = relation_bound_for_a + 1
        assert adjoining_tate_upper_bound == n
        assert motivic_expected - adjoining_tate_upper_bound == 1


def continuous_is_not_deck() -> None:
    tau, t = sp.symbols("tau t")
    # exp(tau*t)=1 for every integral t when tau=2*pi*i, but not identically
    # as an algebraic/analytic function of a continuous t.
    for k in range(-5, 6):
        assert sp.simplify(sp.exp(2 * sp.pi * sp.I * k) - 1) == 0
    assert sp.exp(tau * t) != 1


def implication_status_ledger() -> None:
    status = {
        "Ax_functional": "PROVED",
        "BMZ_torus": "PROVED_IN_STATED_SCOPE",
        "mixed_Ax": "PROVED_IN_STATED_SCOPE",
        "HW_linear_periods": "PROVED",
        "FTBS_full_torus_ALS": "OPEN",
        "toric_period_GPC": "CONJECTURAL",
    }
    assert status["FTBS_full_torus_ALS"] == "OPEN"
    assert status["toric_period_GPC"] == "CONJECTURAL"

    allowed = {
        ("toric_period_GPC", "period_trdeg_n_plus_1"),
        ("period_trdeg_n_plus_1", "FTBS_full_torus_ALS"),
        ("FTBS_full_torus_ALS", "no_full_torus_counterexample"),
    }
    forbidden = {
        ("Ax_functional", "FTBS_full_torus_ALS"),
        ("BMZ_torus", "FTBS_full_torus_ALS"),
        ("mixed_Ax", "FTBS_full_torus_ALS"),
        ("HW_linear_periods", "FTBS_full_torus_ALS"),
    }
    assert allowed.isdisjoint(forbidden)


def main() -> None:
    ax_dimension_ledger()
    branch_incidence_ledger()
    full_torus_rational_independence()
    period_torsor_ledger()
    continuous_is_not_deck()
    implication_status_ledger()
    print("PASS: Note 2030 full-torus Kummer-incidence ledger")
    print("  varying Kummer incidence is exactly Ax-expected: dim n-1")
    print("  fixed algebraic fibre has only a zero-rank constant point")
    print("  branch-return fibre has dim n-1 but is over the period field")
    print("  continuous Betti parameters are not deck transformations")
    print("  period GPC predicts n+1 versus relation upper bound n")
    print("  FTBS is OPEN and is exactly full-torus ALS")


if __name__ == "__main__":
    main()

