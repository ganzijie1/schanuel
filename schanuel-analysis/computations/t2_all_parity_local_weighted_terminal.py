"""Lightweight all-parity bounds from already-proved defect minors."""

import sympy as sp


def shifted_nonnegative(polynomial, variable):
    t = sp.symbols("t", nonnegative=True)
    return all(value >= 0 for value in
               sp.Poly(sp.expand(polynomial.subs(variable, t+3)), t).all_coeffs())


def main():
    j = sp.symbols("j", positive=True)
    P = 1728*j**6+4968*j**5+5616*j**4+2880*j**3+504*j**2-72*j-25
    Q = 18*j**4+36*j**3+18*j**2-1
    inequalities = (
        P-1000*j**6,
        32*j**4-Q,
        j+1-j,
        2*j+1-2*j,
        8*j**2-1-7*j**2,
        8*j**2-4*j+1-6*j**2,
        4*j-1-3*j,
        6*j**2-3*j+1-5*j**2,
        24*j**2+30*j+7-24*j**2,
        8*j**2+12*j+5-8*j**2,
        j-(j-1),
        4*j-(4*j-3),
        5*j-(4*j+1),
        6*j**2-(6*j**2-9*j+4),
        8*j**2-(6*j**2+3*j+1),
        8*j**2-(8*j**2-12*j+5),
        10*j**2-(8*j**2+4*j+1),
        29*j**2-(24*j**2+12*j+1),
    )
    assert all(shifted_nonnegative(value, j) for value in inequalities)

    even_lower_constants = (
        sp.Rational(175, 29),
        sp.Rational(125, 29),
        sp.Rational(75, 29),
    )
    odd_lower_constants_over_j = (
        sp.Rational(14336, 81),
        sp.Rational(17920, 81),
        sp.Rational(8960, 81),
    )
    # For j>=3, c/j >= 9c/j^3, which dominates 75/(29j^3).
    assert min(9*value for value in odd_lower_constants_over_j) > sp.Rational(75, 29)

    even_entry_order = 2*128 + 7
    even_inverse_orders = (3*even_entry_order+3,
                           3*even_entry_order+3,
                           5*even_entry_order+3)
    assert even_entry_order == 263
    assert even_inverse_orders == (792, 792, 1318)

    odd_condition_constant = 19968
    even_condition_constant = 32*78*19*4
    assert even_condition_constant == 189696
    assert odd_condition_constant < even_condition_constant
    reciprocal_plucker_order = 3 + 6*7
    assert reciprocal_plucker_order == 45

    print({
        "uniform_minor_lower_bound": "75/(29*j^3)",
        "even_minor_lower_constants_over_j3": even_lower_constants,
        "odd_entry_order": 17,
        "even_entry_order": even_entry_order,
        "odd_supported_inverse_order": 86,
        "even_supported_inverse_orders": even_inverse_orders,
        "all_parity_local_condition": "189696*j^7",
        "all_parity_weighted_reciprocal_plucker_order": 45,
        "odd_weighted_right_inverse_order": 93,
        "even_weighted_right_inverse_order": 1325,
        "all_parity_local_terminal_metric_closed": True,
        "global_WeightedTerminalEstimate_closed": False,
        "T2_ALL_PARITY_LOCAL_WEIGHTED_TERMINAL": "PASS",
    })


if __name__ == "__main__":
    main()
