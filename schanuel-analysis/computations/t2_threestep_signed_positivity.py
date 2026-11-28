"""Exact certificate for the corrected three-step T2 transfer.

The actual regular chain uses

    F(j,e) = D((j+1)/j) M(e),
    (j,e) -> (j+1,e-2),

where e is the right mode of the triple (e-2,e-1,e).  This script clears
only *positive* common denominators and studies

    Q(j,e) = F(j+2,e-4) F(j+1,e-2) F(j,e).

The symbolic path uses polynomial DomainMatrix arithmetic.  It never forms
a symbolic rational 10 by 10 inverse and never forms a growing global T2
minor.  ``--symbolic`` attempts the still-open entry-sign certificate by
checking all coefficients after translating j=2+x and e=10+y.  The default
path is a short exact regression and two exterior-power obstruction
witnesses.  ``--full-compounds`` reproduces the complete C2/C4 sign counts.
"""

import argparse
from itertools import combinations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_color_gauge_structure import mode_core
from t2_local_graph_gauge import (
    UPPER_COL_J,
    UPPER_COL_M,
    UPPER_ROW_M,
    diagonal_powers,
)
from t2_twostep_signed_positivity import (
    constant_data,
    normalized_step,
    raw_regular_transfer,
)


LEFT_SIGNS = (-1, 1, 1, -1, 1, -1, 1, -1, -1, -1)
RIGHT_SIGNS = (1, 1, 1, 1, -1, -1, -1, -1, -1, 1)


def three_step(upper, graph, color, right_mode):
    return (
        normalized_step(upper, graph, color + 2, right_mode - 4)
        * normalized_step(upper, graph, color + 1, right_mode - 2)
        * normalized_step(upper, graph, color, right_mode)
    )


def is_regular_color(B, color):
    """Whether a color is represented by the ordinary 10 by 10 transfer."""
    defect = (B + 1) // 2
    if color == defect:
        return False
    # For even B the defect leaves an 8-space.  The following color is the
    # special 8 -> 10 recovery, not an ordinary transfer.
    if B % 2 == 0 and color == defect + 1:
        return False
    return 2 <= color <= B - 2


def legal_three_step(B, color):
    return all(is_regular_color(B, color + shift) for shift in range(3))


def chain_right_mode(B, color):
    return 2 * (B - color) + 2


def sign_outer_product(matrix):
    signs = [[int(sp.sign(matrix[i, k])) for k in range(10)] for i in range(10)]
    if any(value == 0 for row in signs for value in row):
        return None
    return all(
        signs[i][k] == LEFT_SIGNS[i] * RIGHT_SIGNS[k]
        for i in range(10)
        for k in range(10)
    )


def calibrated_data():
    upper, graph = constant_data()
    for color, right_mode in ((2, 6), (3, 8), (5, 12)):
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        expected = (
            gauge.inv()
            * normalized_step(upper, graph, color, right_mode)
            * gauge
        )
        # normalized_step has the extra positive color dilation on the left.
        expected = diagonal_powers(
            sp.Rational(color + 1, color), UPPER_COL_J
        ).inv() * expected
        assert raw_regular_transfer(color, right_mode) == expected
    return upper, graph


def polynomial_step_numerator(upper, graph):
    """Return P(e), q(e) with M(e)=P(e)/q(e), q(e)>0 for e>=6."""
    e = sp.symbols("e")
    upper_inverse = upper.inv(method="DM")
    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    adjugate, determinant = DomainMatrix.from_Matrix(delta_left).inv_den(
        method="charpoly"
    )

    # Multiplication by e*(e-2)^2 clears exactly the monomial denominators
    # from the two mode frames.  No sign-changing factor is introduced.
    left_scaled = DomainMatrix.from_Matrix(
        sp.Matrix(
            10,
            10,
            lambda i, k: upper_inverse[i, k]
            * (e - 2) ** (2 - UPPER_COL_M[i] - UPPER_ROW_M[k]),
        )
    )
    numerator = (
        left_scaled
        * adjugate
        * DomainMatrix.from_Matrix(delta_right)
        * DomainMatrix.from_Matrix(diagonal_powers(e, UPPER_ROW_M))
        * DomainMatrix.from_Matrix(upper)
        * DomainMatrix.from_Matrix(
            diagonal_powers(e, [weight + 1 for weight in UPPER_COL_M])
        )
    )
    assert numerator.domain == sp.QQ.poly_ring(e)
    denominator = sp.factor(e * (e - 2) ** 2 * determinant.as_expr())
    expected = (
        e
        * (e - 2) ** 2
        * (2 * e - 3) ** 2
        * (e**2 - 3 * e + 3)
        * (2 * e**2 - 6 * e + 5)
        * (3 * e**2 - 9 * e + 8)
        * (6 * e**2 - 18 * e + 13)
        / sp.Integer(746496)
    )
    assert sp.factor(denominator - expected) == 0
    return numerator, denominator


def scaled_color_dilation(variable):
    """Positive scalar multiple of D((j+1)/j), polynomial for j>0."""
    return DomainMatrix.from_Matrix(
        sp.diag(
            *[
                sp.expand(variable ** (3 - weight) * (variable + 1) ** (weight + 1))
                for weight in UPPER_COL_J
            ]
        )
    )


def polynomial_three_step(numerator):
    """Positive scalar multiple of Q(j,e), over QQ[j,e]."""
    j, e = sp.symbols("j e")
    matrix = numerator.to_Matrix()
    return (
        scaled_color_dilation(j + 2)
        * DomainMatrix.from_Matrix(matrix.subs(e, e - 4))
        * scaled_color_dilation(j + 1)
        * DomainMatrix.from_Matrix(matrix.subs(e, e - 2))
        * scaled_color_dilation(j)
        * numerator
    )


def shifted_positive_coefficients(matrix):
    """Check sign-corrected entries in QQ[x,y] after j=2+x,e=10+y."""
    j, e = sp.symbols("j e")
    concrete = matrix.to_Matrix()
    total_terms = 0
    maximum_terms = 0
    minimum_coefficient = None
    failures = []
    for i in range(10):
        for k in range(10):
            signed = LEFT_SIGNS[i] * RIGHT_SIGNS[k] * concrete[i, k]
            # Poly.shift is exact Taylor translation and is much less memory
            # intensive than expanding a simultaneous substitution.
            shifted_e = sp.Poly(
                signed, e, domain=sp.QQ.poly_ring(j)
            ).shift(10)
            shifted_j = sp.Poly(
                shifted_e.as_expr(), j, domain=sp.QQ.poly_ring(e)
            ).shift(2)
            coefficients = sp.Poly(shifted_j.as_expr(), j, e).coeffs()
            nonpositive = [value for value in coefficients if value <= 0]
            if nonpositive:
                failures.append((i, k, min(nonpositive)))
            total_terms += len(coefficients)
            maximum_terms = max(maximum_terms, len(coefficients))
            local_minimum = min(coefficients)
            minimum_coefficient = (
                local_minimum
                if minimum_coefficient is None
                else min(minimum_coefficient, local_minimum)
            )
    assert not failures, failures
    return {
        "entries": 100,
        "total_nonzero_shifted_coefficients": total_terms,
        "maximum_terms_in_one_entry": maximum_terms,
        "minimum_shifted_coefficient": minimum_coefficient,
    }


def compound_counts(matrix, order):
    counts = {-1: 0, 0: 0, 1: 0}
    witness = None
    for rows in combinations(range(10), order):
        for columns in combinations(range(10), order):
            determinant = matrix.extract(rows, columns).det()
            value = int(sp.sign(determinant))
            counts[value] += 1
            if value < 0 and witness is None:
                witness = (rows, columns, sp.factor(determinant))
    return counts, witness


def default_regression(full_compounds=False):
    upper, graph = calibrated_data()
    samples = []
    for B in range(4, 16):
        for color in range(2, max(2, B - 3)):
            if legal_three_step(B, color):
                right_mode = chain_right_mode(B, color)
                matrix = three_step(upper, graph, color, right_mode)
                assert sign_outer_product(matrix)
                samples.append((B, color, right_mode))
    assert samples and samples[0] == (9, 2, 16)

    sample = three_step(upper, graph, 2, 16)
    gauged = sp.diag(*LEFT_SIGNS) * sample * sp.diag(*RIGHT_SIGNS)
    assert all(value > 0 for value in gauged)
    second_rows, second_columns = (0, 1), (0, 2)
    fourth_rows = fourth_columns = (0, 1, 2, 3)
    second_value = sp.factor(
        gauged.extract(second_rows, second_columns).det()
    )
    fourth_value = sp.factor(
        gauged.extract(fourth_rows, fourth_columns).det()
    )
    assert second_value < 0 and fourth_value < 0
    result = {
        "legal_samples_through_B15": len(samples),
        "first_legal_sample": samples[0],
        "entry_sign_outer_product": (LEFT_SIGNS, RIGHT_SIGNS),
        "second_compound_negative_witness": (
            second_rows,
            second_columns,
            second_value,
        ),
        "fourth_compound_negative_witness": (
            fourth_rows,
            fourth_columns,
            fourth_value,
        ),
        "left_equals_right_signs": LEFT_SIGNS == RIGHT_SIGNS,
    }
    if full_compounds:
        second_counts, _ = compound_counts(gauged, 2)
        fourth_counts, _ = compound_counts(gauged, 4)
        assert second_counts == {-1: 815, 0: 0, 1: 1210}
        assert fourth_counts == {-1: 22229, 0: 0, 1: 21871}
        result["second_compound_counts"] = second_counts
        result["fourth_compound_counts"] = fourth_counts
    return result


def symbolic_certificate():
    upper, graph = calibrated_data()
    numerator, denominator = polynomial_step_numerator(upper, graph)
    certificate = shifted_positive_coefficients(
        polynomial_three_step(numerator)
    )
    certificate["single_step_positive_denominator"] = denominator
    certificate["domain"] = "j>=2, e>=10"
    return certificate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--symbolic",
        action="store_true",
        help="attempt the open 100-entry shifted-coefficient certificate",
    )
    parser.add_argument(
        "--full-compounds",
        action="store_true",
        help="recompute all 2025 C2 and 44100 C4 signs",
    )
    args = parser.parse_args()
    print(default_regression(args.full_compounds), flush=True)
    if args.symbolic:
        print(symbolic_certificate(), flush=True)


if __name__ == "__main__":
    main()
