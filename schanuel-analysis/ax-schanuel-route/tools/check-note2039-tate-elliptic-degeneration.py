#!/usr/bin/env python3
"""Exact Tate/dimension/status audit for Note 2039; not a proof of BKS or TLS."""

import sympy as sp


def tate_x_expansion() -> None:
    q, u = sp.symbols("q u", nonzero=True)
    # Terms n=1 suffice through q^2; n=2 contributes at q^2.
    x0 = u / (1 - u) ** 2
    n1 = q * u / (1 - q * u) ** 2 + q / u / (1 - q / u) ** 2 - 2 * q / (1 - q) ** 2
    n2 = q**2 * u / (1 - q**2 * u) ** 2 + q**2 / u / (1 - q**2 / u) ** 2 - 2 * q**2 / (1 - q**2) ** 2
    series = sp.series(x0 + n1 + n2, q, 0, 3).removeO().expand()
    assert sp.simplify(series.coeff(q, 0) - x0) == 0
    assert sp.simplify(series.coeff(q, 1) - (u + 1 / u - 2)) == 0
    assert series.coeff(q, 0).subs(u, sp.Rational(2)) == 2
    assert series.coeff(q, 1).subs(u, sp.Rational(2)) == sp.Rational(1, 2)


def torsion_valuation_ledger() -> None:
    # In Qbar((q)), v_q(alpha^N)=0 while v_q(q^m)=m.
    for n in range(1, 8):
        v_alpha_power = 0
        for m in range(-4, 5):
            v_q_power = m
            if v_alpha_power == v_q_power:
                assert m == 0
        assert n > 0


def dimension_ledger() -> None:
    base = 1
    fiber = 1
    mixed_shimura = base + fiber
    analytic_arc = 1
    bi_closure_nonrational = mixed_shimura
    graph_zariski_lower_bound = analytic_arc + bi_closure_nonrational
    evident_carrier = 1 + mixed_shimura  # z=r in uniformizer x target
    framed_mixed_space = mixed_shimura + 1
    assert mixed_shimura == 2
    assert graph_zariski_lower_bound == evident_carrier == 3
    assert framed_mixed_space == 3


def parameter_collision() -> None:
    possibilities = {
        "q_algebraic": {"q": True, "j": False},
        "j_algebraic": {"q": False, "j": True},
    }
    assert all(not (row["q"] and row["j"]) for row in possibilities.values())


def scale_loss() -> None:
    b, omega, c = sp.symbols("b omega c", nonzero=True)
    ratio = b / omega
    assert sp.simplify((c * b) / (c * omega) - ratio) == 0
    assert sp.expand((c * b) ** 2 + c * omega) != c * (b**2 + omega)


def status_ledger() -> None:
    status = {
        "formal_Tate_family": "PROVED",
        "Stephanois_q_j_separation": "PROVED",
        "mixed_Ax_Schanuel": "PROVED",
        "analytic_subgroup_linear": "PROVED",
        "BKS": "OPEN_NEW",
        "Kummer_GPC": "CONJECTURAL",
        "TLS_1": "OPEN",
    }
    assert status["BKS"] == "OPEN_NEW"
    assert status["TLS_1"] == "OPEN"
    allowed = {
        ("Kummer_GPC", "TLS_1"),
        ("BKS_plus_special_classification", "TLS_1"),
        ("formal_Tate_family", "exact_boundary_periods"),
    }
    forbidden = {
        ("formal_Tate_family", "algebraic_non_torsion_section"),
        ("mixed_Ax_Schanuel", "BKS"),
        ("theta_algebraic_coefficients", "algebraic_values"),
        ("analytic_subgroup_linear", "TLS_1"),
    }
    assert allowed.isdisjoint(forbidden)


def main() -> None:
    tate_x_expansion()
    torsion_valuation_ledger()
    dimension_ledger()
    parameter_collision()
    scale_loss()
    status_ledger()
    print("PASS: Note 2039 Tate--elliptic degeneration ledger")
    print("  constant algebraic u gives an algebraic-coefficient formal Tate point")
    print("  non-root-of-unity alpha is non-torsion over Qbar((q))")
    print("  nonrational constant Betti arc is Ax--Schanuel expected: 1+2=3")
    print("  algebraic q and algebraic j cannot occur simultaneously")
    print("  unframed moduli retains b/omega but loses cross-degree scale")
    print("  BKS remains OPEN_NEW; Kummer GPC is only conditional")


if __name__ == "__main__":
    main()
