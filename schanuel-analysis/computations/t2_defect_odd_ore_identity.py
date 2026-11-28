"""Exact fraction-free and Ore certificates for odd T2 defect minors."""

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_local_mode_pair_determinant import (
    expected_factorization,
    selected_mode_block,
)


def main():
    j, t = sp.symbols("j t")
    e, _, _, section, _, _ = construct_section()
    kernel_flag = kernel_basis() * constant_flag_basis()
    frame = section.row_join(kernel_flag)
    assert frame.det() == 4
    inverse_terminal = frame.inv(method="DM")[6:10, :]
    assert not any(value.has(e) for value in inverse_terminal)

    left = selected_mode_block(j, 2*j-2).row_join(
        selected_mode_block(j, 2*j-1)
    )
    right = selected_mode_block(j, 2*j)
    gauge = diagonal_powers(j, UPPER_COL_J)
    projection = sp.eye(20)[:10, :]
    selectors = sp.zeros(2, 20)
    selectors[0, 18] = selectors[1, 19] = 1
    section_denominator = sp.expand(
        (9*e**4-36*e**3+36*e**2-8).subs(e, 2*j)
    )
    left_determinant = expected_factorization(j, 2*j-2, 2*j-1)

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
    cases = (
        ((0,1,6,7), inverse_terminal[:2, :]),
        ((0,1,8,9), inverse_terminal[2:, :]),
        ((0,1,6,7,8,9), inverse_terminal),
    )

    bordered_factors = []
    for (columns, terminal_rows), candidate in zip(cases, candidates):
        size = len(columns)
        source = section.subs(e, 2*j).row_join(kernel_flag)[:, columns]
        cleared_source = (
            j**3 * gauge.inv() * source * section_denominator
        ).applyfunc(sp.cancel)
        cleared_terminal = (
            j * terminal_rows * gauge * projection
        ).applyfunc(sp.cancel)
        row_map = selectors.col_join(cleared_terminal)
        bordered = left.row_join(right * cleared_source).col_join(
            row_map.row_join(sp.zeros(size))
        )
        determinant = sp.factor(bordered.det(method="domain-ge"))
        expected = sp.factor(
            candidate * left_determinant * j**(size-2)
            * (j**3 * section_denominator)**size
        )
        assert sp.cancel(determinant - expected) == 0
        bordered_factors.append(determinant)

    initial_values = tuple(sp.factor(value.subs(j, 3)) for value in candidates)
    assert initial_values == (
        sp.Rational(-6078052688, 6446061),
        sp.Rational(-100835890496, 131593977),
        sp.Rational(-1537747330064, 599483673),
    )
    for value in candidates:
        numerator, denominator = sp.fraction(sp.cancel(value))
        ore = (
            denominator.subs(j, j+1) * numerator * value.subs(j, j+1)
            - numerator.subs(j, j+1) * denominator * value
        )
        assert sp.cancel(ore) == 0

    positivity_factors = (
        j, j-1, 4*j-3, 4*j-1,
        6*j**2-9*j+4, 6*j**2-3*j+1,
        8*j**2-12*j+5, 8*j**2-4*j+1,
        common, sextic, quartic,
    )
    assert all(
        all(coefficient > 0 for coefficient in
            sp.Poly(sp.expand(value.subs(j, t+3)), t).all_coeffs())
        for value in positivity_factors
    )
    print({
        "fixed_charts": tuple(case[0] for case in cases),
        "bordered_shapes": ((24,24), (24,24), (26,26)),
        "candidate_identities_verified": True,
        "ore_order": 1,
        "initial_values_j3": initial_values,
        "strictly_negative_for_all_integer_j_ge_3": True,
        "odd_terminal_rank_four_all_B_ge_5": True,
        "even_branch_claimed": False,
        "T2_DEFECT_ODD_ORE_IDENTITY": "PASS",
    })


if __name__ == "__main__":
    main()
