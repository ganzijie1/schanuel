"""All-B symbolic certificate for the T2 bottom Plucker content.

For B >= 5 put t=B-1.  The exact Hungarian equalities show that the bottom
two colors have one fixed 40 by 48 tight template: ten incoming mode-4
columns and 38 exclusive columns at modes 0,1,2,3.  Only the row colors,
t and t+1, vary.  This script gives an explicit 2 by 40 left annihilator,
checks it against the raw scalar entries, proves rank 38 by one pivot minor,
and computes all maximal minors of the induced 2 by 10 covector matrix.

There is no symbolic 40 by 38 inverse or nullspace computation.
"""

from functools import reduce
from math import factorial

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_q_initial_state_transfer import (
    indices_by_color_and_mode,
    tight_data,
)


def raw_entry(row, column):
    output_degree, color, output_jet = row
    is_endpoint, mode, multiplier, source_jet = column
    shift = output_degree - multiplier
    if not 0 <= shift <= 3:
        return sp.Integer(0)
    delta = output_jet - source_jet
    bulk = (
        sp.binomial(shift, delta) * (-color) ** (shift - delta)
        if 0 <= delta <= shift
        else 0
    )
    coefficient = bulk
    if is_endpoint:
        finite = sum(
            sp.binomial(source_jet, degree)
            * color ** (source_jet - degree)
            * sp.binomial(degree + shift, output_jet)
            * (-color) ** (degree + shift - output_jet)
            for degree in range(source_jet + 1)
            if degree + shift <= 3 and output_jet <= degree + shift
        )
        coefficient = finite - bulk
    return mode**shift * coefficient / sp.Integer(factorial(shift))


def bottom_template():
    """Return the fixed combinatorial template, instantiated once at B=5."""
    rows, columns, tight = tight_data(5)
    row_groups, column_groups = indices_by_color_and_mode(rows, columns)
    row_indices = row_groups[4] + row_groups[5]
    column_indices = sum(
        (column_groups[mode] for mode in (4, 0, 1, 2, 3)), []
    )
    return rows, columns, tight, row_indices, column_indices


def symbolic_template():
    t = sp.symbols("t", positive=True, integer=True)
    rows, columns, tight, row_indices, column_indices = bottom_template()
    symbolic_rows = [
        (degree, t if color == 4 else t + 1, jet)
        for degree, color, jet in (rows[index] for index in row_indices)
    ]
    return (
        t,
        rows,
        columns,
        tight,
        row_indices,
        column_indices,
        symbolic_rows,
    )


def explicit_annihilator(t):
    result = sp.zeros(2, 40)
    first = {
        2: 1,
        8: t**-4,
        9: sp.Rational(2, 3) * t**-3,
        10: sp.Rational(1, 3) * t**-2,
        12: sp.Rational(10, 3) * t**-5,
        13: sp.Rational(5, 3) * t**-4,
        14: sp.Rational(5, 9) * t**-3,
        16: sp.Rational(10, 3) * t**-6,
        17: sp.Rational(4, 3) * t**-5,
        18: sp.Rational(1, 3) * t**-4,
        22: -1,
        28: sp.Rational(25, 18) * (t + 1) ** -4,
        29: sp.Rational(25, 27) * (t + 1) ** -3,
        30: sp.Rational(25, 54) * (t + 1) ** -2,
        32: sp.Rational(25, 3) * (t + 1) ** -5,
        33: sp.Rational(25, 6) * (t + 1) ** -4,
        34: sp.Rational(25, 18) * (t + 1) ** -3,
        36: sp.Rational(125, 9) * (t + 1) ** -6,
        37: sp.Rational(50, 9) * (t + 1) ** -5,
        38: sp.Rational(25, 18) * (t + 1) ** -4,
    }
    second = {
        4: 1,
        5: t,
        6: t**2,
        7: t**3,
        8: sp.Rational(7, 3) / t,
        9: sp.Rational(7, 4),
        10: sp.Rational(7, 6) * t,
        11: sp.Rational(7, 12) * t**2,
        12: -sp.Rational(5, 6) / t**2,
        13: -sp.Rational(1, 2) / t,
        14: -sp.Rational(1, 4),
        15: -t / 12,
        16: -5 / t**3,
        17: -sp.Rational(5, 2) / t**2,
        18: -1 / t,
        19: -sp.Rational(1, 4),
        24: -1,
        25: -t,
        26: -t**2,
        27: -t**3,
        28: -sp.Rational(13, 9) * t**4 / (t + 1) ** 5,
        29: -sp.Rational(13, 12) * t**4 / (t + 1) ** 4,
        30: -sp.Rational(13, 18) * t**4 / (t + 1) ** 3,
        31: -sp.Rational(13, 36) * t**4 / (t + 1) ** 2,
        32: -sp.Rational(65, 6) * t**4 / (t + 1) ** 6,
        33: -sp.Rational(13, 2) * t**4 / (t + 1) ** 5,
        34: -sp.Rational(13, 4) * t**4 / (t + 1) ** 4,
        35: -sp.Rational(13, 12) * t**4 / (t + 1) ** 3,
        36: -sp.Rational(65, 3) * t**4 / (t + 1) ** 7,
        37: -sp.Rational(65, 6) * t**4 / (t + 1) ** 6,
        38: -sp.Rational(13, 3) * t**4 / (t + 1) ** 5,
        39: -sp.Rational(13, 12) * t**4 / (t + 1) ** 4,
    }
    for column, value in first.items():
        result[0, column] = value
    for column, value in second.items():
        result[1, column] = value
    assert result.extract([0, 1], [2, 4]) == sp.eye(2)
    return result


def induced_covectors(t):
    return sp.Matrix(
        [
            [
                0,
                0,
                -sp.Rational(61, 27),
                0,
                -sp.Rational(4, 9) / t**3,
                -sp.Rational(4, 9) / t**2,
                -sp.Rational(4, 9) / t,
                0,
                0,
                -sp.Rational(4, 9),
            ],
            [
                0,
                0,
                0,
                sp.Rational(14, 9) * t**4,
                sp.Rational(2, 3),
                sp.Rational(2, 3) * t,
                sp.Rational(2, 3) * t**2,
                sp.Rational(2, 3) * t**3,
                -sp.Rational(14, 9) * t**4,
                0,
            ],
        ]
    )


def verify_raw_kernel():
    (
        t,
        _,
        columns,
        tight,
        row_indices,
        column_indices,
        symbolic_rows,
    ) = symbolic_template()
    annihilator = explicit_annihilator(t)
    products = sp.zeros(2, 48)
    for local_column, column_index in enumerate(column_indices):
        for annihilator_row in range(2):
            products[annihilator_row, local_column] = sp.factor(
                sp.cancel(
                    sum(
                        annihilator[annihilator_row, local_row]
                        * raw_entry(symbolic_rows[local_row], columns[column_index])
                        for local_row, row_index in enumerate(row_indices)
                        if tight[row_index][column_index]
                        and annihilator[annihilator_row, local_row]
                    )
                )
            )
    assert products[:, 10:] == sp.zeros(2, 38)
    assert products[:, :10] == induced_covectors(t)
    return t, annihilator, products[:, :10]


def verify_exclusive_rank(t):
    """Prove rank 38 by the first 38 rows of the exclusive block."""
    (
        _,
        _,
        columns,
        tight,
        row_indices,
        column_indices,
        symbolic_rows,
    ) = symbolic_template()
    exclusive_columns = column_indices[10:]
    entries = [
        [
            raw_entry(symbolic_rows[local_row], columns[column_index])
            if tight[row_indices[local_row]][column_index]
            else 0
            for column_index in exclusive_columns
        ]
        for local_row in range(38)
    ]
    determinant = sp.factor(
        DomainMatrix.from_list_sympy(38, 38, entries).det().as_expr()
    )
    expected = (
        sp.Rational(420875, 286654464) * t**36 * (t + 1) ** 28
    )
    assert sp.factor(determinant - expected) == 0
    return determinant


def verify_plucker_content(t, covectors):
    minors = [
        sp.factor(covectors.extract([0, 1], [i, j]).det())
        for i in range(10)
        for j in range(i + 1, 10)
    ]
    nonzero = [value for value in minors if value]
    assert len(nonzero) == 21
    clearing_factor = 243 * t**3
    integer_polynomials = [sp.factor(clearing_factor * value) for value in nonzero]
    polynomial_gcd = reduce(
        sp.gcd,
        (sp.Poly(value, t, domain=sp.ZZ) for value in integer_polynomials),
    )
    assert polynomial_gcd.as_expr() == 2 * t**3

    quotients = [sp.factor(value / (2 * t**3)) for value in integer_polynomials]
    assert -183 in quotients and -36 in quotients and 427 * t**4 in quotients
    # Every quotient is integral at integral t.  Their common divisor divides
    # gcd(183,36)=3.  It is 3 exactly when 3|t: in that case every displayed
    # quotient is divisible by 3; otherwise 427*t^4 is not divisible by 3.
    assert all(sp.Poly(value, t, domain=sp.ZZ) for value in quotients)
    return nonzero, integer_polynomials, quotients


def main():
    t, annihilator, covectors = verify_raw_kernel()
    pivot_determinant = verify_exclusive_rank(t)
    nonzero, integer_polynomials, _ = verify_plucker_content(t, covectors)
    print(
        {
            "all_B_domain": "B>=5, t=B-1",
            "annihilator_shape": annihilator.shape,
            "exclusive_rank": 38,
            "exclusive_pivot_determinant": pivot_determinant,
            "bottom_covectors": covectors,
            "nonzero_plucker_minors": len(nonzero),
            "cleared_minor_polynomial_gcd": 2 * t**3,
            "bottom_plucker_content": (
                "-2/81 if B == 1 mod 3; -2/243 otherwise"
            ),
            "cleared_minor_cluster": integer_polynomials,
        }
    )


if __name__ == "__main__":
    main()
