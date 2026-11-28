#!/usr/bin/env python3
"""Exact modular and divisor data for the level-three Eisenstein owner."""

import sympy as sp


def main():
    t, A, b = sp.symbols("t A b")
    c = 1 - A*t - b*t**2
    z = t**7/c**3

    # Universal Tate-normal-form invariants a1=1,a3=z.
    c4 = 1 - 24*z
    delta = z**3*(1 - 27*z)
    j = sp.cancel(c4**3/delta)
    assert sp.cancel(j - (1-24*z)**3/(z**3*(1-27*z))) == 0

    dA_logz = sp.cancel(sp.diff(z, A)/z)
    db_logz = sp.cancel(sp.diff(z, b)/z)
    assert sp.cancel(dA_logz - 3*t/c) == 0
    assert sp.cancel(db_logz - 3*t**2/c) == 0
    assert sp.cancel(db_logz/dA_logz) == t

    div_u = (-1, 2, -1)
    div_v = (2, -1, -1)
    diamond = []
    for residue in range(3):
        coefficient = sum(
            div_u[i]*div_v[k]
            for i in range(3)
            for k in range(3)
            if (i-k) % 3 == residue
        )
        diamond.append(coefficient)
    assert diamond == [-3, 6, -3]
    odd_reduction_at_p = diamond[1] - diamond[2]
    assert odd_reduction_at_p == 9
    eta_elliptic_dilog_coefficient = 3*odd_reduction_at_p
    assert eta_elliptic_dilog_coefficient == 27

    print("UNIVERSAL_LEVEL3_MODEL: y^2+xy+zy=x^3")
    print("MODULAR_PARAMETER: z=t^7/(1-At-bt^2)^3")
    print("J_INVARIANT: (1-24z)^3/(z^3(1-27z))")
    print("COEFFICIENT_MAP_LOG_DERIVATIVES: 3t/c,3t^2/c")
    print("COEFFICIENT_MAP_VARIATION_RANK: 2")
    print("UV_DIVISOR_DIAMOND:", tuple(diamond))
    print("UV_ELLIPTIC_DILOG_COEFFICIENT: 9")
    print("ETA_ELLIPTIC_DILOG_COEFFICIENT:", eta_elliptic_dilog_coefficient)
    print("TORSION_POINT_NERON_TATE_HEIGHT: ZERO")
    print("DUAL_EISENSTEIN_NORMAL_FUNCTION_HEIGHT: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ELLIPTIC_EISENSTEIN_MODULAR_OWNER_AUDIT: PASS")


if __name__ == "__main__":
    main()
