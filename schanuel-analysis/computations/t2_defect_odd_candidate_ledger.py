"""Lightweight ledger for unproved odd fixed-chart minor candidates."""

import sympy as sp


def main():
    j, t = sp.symbols("j t")
    sextic = 48*j**6-144*j**5+186*j**4-132*j**3+54*j**2-12*j+1
    quartic = 18*j**4-36*j**3+18*j**2-1
    common = 84*j**2-84*j+17
    candidates = (
        -64*(8*j**2-4*j+1)*common*sextic /
        (9*j**3*(j-1)**2*(8*j**2-12*j+5)*quartic),
        -64*(4*j-1)*(6*j**2-3*j+1)*common*sextic /
        (9*j**4*(j-1)*(4*j-3)*(6*j**2-9*j+4)*quartic),
        -64*(4*j-1)*(6*j**2-3*j+1)*(8*j**2-4*j+1)*common*sextic /
        (9*j**2*(j-1)**3*(4*j-3)*(6*j**2-9*j+4) *
         (8*j**2-12*j+5)*quartic),
    )
    degrees = tuple(
        (sp.degree(sp.fraction(sp.cancel(value))[0], j),
         sp.degree(sp.fraction(sp.cancel(value))[1], j))
        for value in candidates
    )
    assert degrees == ((10, 11), (11, 12), (13, 14))

    factors = (
        4*j-1, 6*j**2-3*j+1, 8*j**2-4*j+1,
        common, sextic, 4*j-3, 6*j**2-9*j+4,
        8*j**2-12*j+5, quartic,
    )
    shifted_coefficients = tuple(
        tuple(sp.Poly(sp.expand(value.subs(j, t+3)), t).all_coeffs())
        for value in factors
    )
    assert all(all(coefficient > 0 for coefficient in row)
               for row in shifted_coefficients)

    tropical_bounds = ((293, 238), (293, 238), (441, 358))
    cross_degree_bounds = tuple(
        max(bound[0] + degree[1], bound[1] + degree[0])
        for bound, degree in zip(tropical_bounds, degrees)
    )
    assert cross_degree_bounds == (304, 305, 455)
    print({
        "charts": ((0,1,6,7), (0,1,8,9), (0,1,6,7,8,9)),
        "candidate_degrees": degrees,
        "exact_fit_window": (3, 45),
        "exact_holdout_window": (46, 55),
        "tropical_num_den_bounds": tropical_bounds,
        "cross_degree_bounds": cross_degree_bounds,
        "points_needed_for_bare_identity": (305, 306, 456),
        "candidate_negative_for_every_integer_j_ge_3": True,
        "all_B_identity_proved": False,
        "even_branch_completed": False,
        "T2_ODD_CANDIDATE_LEDGER": "PASS",
    })


if __name__ == "__main__":
    main()
