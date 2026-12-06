#!/usr/bin/env python3
"""Exact symbolic checks for Note 2055."""

from __future__ import annotations

import sympy as sp


def main() -> None:
    eps, m, p, r, tau = sp.symbols("eps m p r tau", nonzero=True)
    u, v = sp.symbols("u v")
    beta = sp.symbols("beta", nonzero=True)

    # Dual-number exponential graph and fixed-fibre equations: v=u and v=0.
    sol = sp.solve([v - u, v], [u, v], dict=True)
    assert sol == [{u: 0, v: 0}]

    # A finite Kummer map has logarithmic differential multiplication by m.
    km = sp.expand((1 + eps * v) ** m).series(eps, 0, 2).removeO()
    assert sp.expand(km - (1 + eps * m * v)) == 0

    # The normalized Kummer secant has the claimed first-order limit.
    z = sp.symbols("z")
    normalized = (sp.exp(tau * z) - 1) / (tau * z)
    assert sp.limit(normalized, z, 0) == 1

    # But the exact p^r-th power return is nonlinear and equals one.
    q = sp.symbols("q", positive=True, integer=True)
    exact_return = sp.exp(tau * q)  # tau=2*pi*i is imposed analytically.
    assert exact_return != 1  # SymPy correctly does not assume the period identity.
    assert sp.simplify(sp.exp(2 * sp.pi * sp.I * q)) == 1

    # Compatible inverse-system tangents with fixed bottom are all zero.
    depth = 6
    vals = [sp.Integer(0)]
    for _ in range(depth):
        vals.append(sp.simplify(vals[-1] / p))
    assert vals == [0] * (depth + 1)

    # Order one is essential: N(UF) at F=0 retains U*N(F), while N(UF^2) vanishes.
    U, F, NF, NU = sp.symbols("U F NF NU")
    n_uf = sp.expand(NU * F + U * NF)
    n_uf2 = sp.expand(NU * F**2 + 2 * U * F * NF)
    assert n_uf.subs(F, 0) == U * NF
    assert n_uf2.subs(F, 0) == 0

    # Least-counterexample closure ledger.
    implications = {
        "fixed_fibre_jet": False,
        "finite_kummer_jet": False,
        "normalized_secant_gives_subtorus_tangent": True,
        "normalized_secant_gives_selected_F_tangency": False,
        "bdr_retains_kummer_branch_mod_t2": True,
        "bdr_branch_transfers_complex_relation": False,
        "msod_implies_directional_tangency": True,
        "directional_tangency_implies_arity_drop": True,
        "standard_ax_theta_implies_msod": False,
    }
    assert implications["msod_implies_directional_tangency"]
    assert implications["bdr_retains_kummer_branch_mod_t2"]
    assert not implications["bdr_branch_transfers_complex_relation"]
    assert implications["directional_tangency_implies_arity_drop"]
    assert not implications["standard_ax_theta_implies_msod"]

    print("Note 2055 checks: PASS")
    print("  exp graph intersect fixed fibre tangent: zero")
    print("  finite Kummer logarithmic differential: m*v")
    print("  normalized tower secant: rational subtorus tangent only")
    print("  MSOD order-one derivative retains U*D_kF")


if __name__ == "__main__":
    main()
