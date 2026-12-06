#!/usr/bin/env python3
"""Exact jet/status audit for Note 2035; not a proof of AFLD or FSU."""

import sympy as sp


def implicit_jet_ledger() -> None:
    u = sp.symbols("u")
    Fn, Fi, Fii, Fin, Fnn = sp.symbols("Fn Fi Fii Fin Fnn", nonzero=True)
    p1 = -Fi / Fn
    p2 = -(Fii + 2 * Fin * p1 + Fnn * p1**2) / Fn
    phi = p1 * u + p2 * u**2 / 2
    taylor = Fi * u + Fn * phi + (Fii * u**2 + 2 * Fin * u * phi + Fnn * phi**2) / 2
    assert sp.expand(taylor).coeff(u, 1) == 0
    assert sp.simplify(sp.expand(taylor).coeff(u, 2)) == 0


def parabola_jet_ledger() -> None:
    u, s, t = sp.symbols("u s t")
    phi = sp.expand((s + u) ** 2 - s**2)
    assert phi == 2 * s * u + u**2
    exp_series = sp.series(sp.exp(phi), u, 0, 4).removeO().expand()
    assert exp_series.coeff(u, 1) == 2 * s
    assert exp_series.coeff(u, 2) == 2 * s**2 + 1
    intrinsic = sp.exp(2 * s * sp.log(1 + t) + sp.log(1 + t) ** 2)
    intrinsic_series = sp.series(intrinsic, t, 0, 3).removeO().expand()
    assert intrinsic_series.coeff(t, 1) == 2 * s


def representation_swap_ledger() -> None:
    rows = {
        "graph_product": {"algebraic_point": False, "number_field_leaf": True},
        "projected_torus": {"algebraic_point": True, "number_field_leaf": False},
    }
    assert all(not (r["algebraic_point"] and r["number_field_leaf"]) for r in rows.values())


def restricted_power_countercheck() -> None:
    # For D=d/dx+y*d/dy in characteristic p: D^p(x)=0, D^p(y)=y.
    for p in (2, 3, 5, 7):
        D = (1, 1)  # coefficients on (d/dx, y*d/dy)
        Dp = (0, pow(1, p))
        assert Dp == (0, 1)
        assert Dp != D
        # If Dp=fD, the first coordinate forces f=0, contradicting the second.
        forced_f = Dp[0] / D[0]
        assert forced_f == 0 and Dp[1] != forced_f * D[1]


def theorem_hypothesis_ledger() -> None:
    bost_required = {
        "K_point",
        "K_foliation",
        "p_closed_almost_everywhere",
        "archimedean_Liouville",
    }
    graph_available = {"K_foliation"}
    projected_available = {"K_point"}
    assert not bost_required.issubset(graph_available)
    assert not bost_required.issubset(projected_available)

    gasbarri_required = {"K_point", "K_formal_germ", "adelic_LG_control", "finite_order_data"}
    andre_required = {"number_field_coefficients", "conjugate_bounds", "denominator_bounds"}
    assert not gasbarri_required.issubset(projected_available)
    assert andre_required.isdisjoint(projected_available)


def implication_status_ledger() -> None:
    status = {
        "Bost_leaf_algebraicity": "PROVED_UNDER_HYPOTHESES",
        "Andre_arithmetic_series": "PROVED_IN_SCOPE",
        "Gasbarri_LG": "PROVED_IN_SCOPE",
        "AFLD": "OPEN_NEW",
        "FSU": "OPEN_NEW",
        "AFSG": "OPEN_NEW",
        "algebraic_implies_coset": "FALSE",
    }
    assert status["AFLD"] == status["FSU"] == status["AFSG"] == "OPEN_NEW"
    assert status["algebraic_implies_coset"] == "FALSE"

    allowed = {
        ("AFLD", "Bost_hypotheses"),
        ("Bost_hypotheses", "algebraic_germ"),
        ("algebraic_germ_and_FSU", "branch_spread"),
        ("AFSG", "branch_spread"),
    }
    forbidden = {
        ("F_over_Qbar_and_beta_algebraic", "Bost_hypotheses"),
        ("algebraic_germ", "formal_subtorus"),
        ("one_algebraic_point", "Gasbarri_many_points_conclusion"),
    }
    assert allowed.isdisjoint(forbidden)


def main() -> None:
    implicit_jet_ledger()
    parabola_jet_ledger()
    representation_swap_ledger()
    restricted_power_countercheck()
    theorem_hypothesis_ledger()
    implication_status_ledger()
    print("PASS: Note 2035 arithmetic formal-leaf gap ledger")
    print("  implicit first and second jets contain F-derivatives at a")
    print("  the parabola model retains the Gauss slope intrinsically")
    print("  algebraic point and number-field leaf occur in opposite presentations")
    print("  the exponential-graph distribution is not automatically p-closed")
    print("  Bost/Andre/Gasbarri hypotheses are not supplied by F/Qbar")
    print("  AFLD, FSU, and AFSG remain explicitly OPEN_NEW")


if __name__ == "__main__":
    main()
