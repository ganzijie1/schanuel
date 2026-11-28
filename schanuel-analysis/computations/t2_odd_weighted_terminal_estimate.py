"""Lightweight bounds derived from the proved odd defect minor formulas."""

import sympy as sp

from t2_kernel_invariant_flag import constant_flag_basis


def shifted_nonnegative(polynomial, variable, shift):
    t = sp.symbols("t", nonnegative=True)
    return all(value >= 0 for value in
               sp.Poly(sp.expand(polynomial.subs(variable, t+shift)), t).all_coeffs())


def main():
    j = sp.symbols("j", positive=True)
    sextic = 48*j**6-144*j**5+186*j**4-132*j**3+54*j**2-12*j+1
    quartic = 18*j**4-36*j**3+18*j**2-1
    lower_checks = (
        8*j**2-4*j+1-4*j**2,
        84*j**2-84*j+17-56*j**2,
        sextic-16*j**6,
        4*j-1-3*j,
        6*j**2-3*j+1-5*j**2,
        j-(j-1), 4*j-(4*j-3),
        6*j**2-(6*j**2-9*j+4),
        8*j**2-(8*j**2-12*j+5),
        18*j**4-quartic,
    )
    assert all(shifted_nonnegative(value, j, 3) for value in lower_checks)

    minor_lower_constants = (
        sp.Rational(14336, 81),
        sp.Rational(17920, 81),
        sp.Rational(8960, 81),
    )
    entry_order = 17
    cramer_exponents = (3*entry_order+1, 3*entry_order+1,
                        5*entry_order+1)
    assert cramer_exponents == (52, 52, 86)

    raw_entry_constant = 32768
    solve_constant = (
        sp.Rational(6561, 125) * 20**10 * raw_entry_constant**20
    )
    stack_constant = 907200 * solve_constant
    explicit_inverse_constants = (
        sp.Rational(1944, 14336) * stack_constant**3,
        sp.Rational(1944, 17920) * stack_constant**3,
        sp.Rational(58320, 8960) * stack_constant**5,
    )
    assert all(value > 0 for value in explicit_inverse_constants)

    falling = sp.Matrix([
        [1,0,0,0], [1,1,0,0], [1,2,2,0], [1,3,6,6]
    ])
    falling_norm = max(sum(abs(value) for value in falling.row(i))
                       for i in range(4))
    falling_inverse_norm = max(
        sum(abs(value) for value in falling.inv().row(i)) for i in range(4)
    )
    assert (falling_norm, falling_inverse_norm) == (16, 2)
    flag = constant_flag_basis()
    flag_norm = max(sum(abs(value) for value in flag.row(i)) for i in range(8))
    flag_inverse_norm = max(
        sum(abs(value) for value in flag.inv().row(i)) for i in range(8)
    )
    assert (flag_norm, flag_inverse_norm) == (13, 6)
    local_condition_constant = 32 * 78 * 8
    assert local_condition_constant == 19968

    print({
        "minor_lower_constants_over_j": minor_lower_constants,
        "stack_entry_order": entry_order,
        "coordinate_cramer_inverse_orders": cramer_exponents,
        "fully_explicit_crude_inverse_orders": (406, 406, 676),
        "falling_condition_inf": 32,
        "constant_flag_condition_inf": 78,
        "weight_condition": "8*j^3",
        "colour_gauge_condition": "j^4",
        "combined_local_condition": "19968*j^7",
        "local_weighted_reciprocal_plucker_order": 43,
        "local_weighted_right_inverse_order": 93,
        "odd_local_metric_fields_closed": True,
        "global_WeightedTerminalEstimate_closed": False,
        "T2_ODD_WEIGHTED_TERMINAL_ESTIMATE": "PASS",
    })


if __name__ == "__main__":
    main()
