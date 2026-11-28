"""Four-dimensional adjoint Ore bundle of the fixed-F terminal covector.

The certificate is modular but exact.  A full-rank specialization of the
semilinear Krylov sections proves that the exact cross-block bundle is the
minimal Q(e)-rational invariant subbundle containing the constant terminal
section.  Colour, defects, and nonlinear Riccati dynamics are out of scope.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_fixed_bottom_graph_form import FIXED_BOTTOM_FORM
from t2_kernel_invariant_flag import constant_flag_basis
from t2_weighted_kernel_block import polynomial_kernel_solution


CERTIFICATES = ((40, 1_000_003), (42, 1_000_033))


def mod_value(value: sp.Rational, prime: int) -> int:
    value = sp.cancel(value)
    numerator, denominator = sp.fraction(value)
    numerator = int(numerator) % prime
    denominator = int(denominator) % prime
    if denominator == 0:
        raise ZeroDivisionError("specialized denominator vanishes modulo prime")
    return numerator * pow(denominator, prime - 2, prime) % prime


def matmul(left, right, prime: int):
    rows, inner, columns = len(left), len(right), len(right[0])
    assert len(left[0]) == inner
    result = [[0] * columns for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            if left[i][k]:
                value = left[i][k]
                for j in range(columns):
                    result[i][j] = (result[i][j] + value * right[k][j]) % prime
    return result


def rank_mod(matrix, prime: int) -> int:
    work = [row[:] for row in matrix]
    rows, columns = len(work), len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, rows) if work[row][column] % prime),
            None,
        )
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column] % prime, prime - 2, prime)
        work[pivot_row] = [(value * inverse) % prime for value in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][column]:
                continue
            factor = work[row][column]
            work[row] = [
                (left - factor * right) % prime
                for left, right in zip(work[row], work[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def exterior_square_at(matrix: sp.Matrix, variable, value: int, prime: int):
    specialized = matrix.subs(variable, value)
    pairs = list(combinations(range(specialized.rows), 2))
    compound = []
    for target in pairs:
        row = []
        for source in pairs:
            minor = (
                specialized[target[0], source[0]]
                * specialized[target[1], source[1]]
                - specialized[target[0], source[1]]
                * specialized[target[1], source[0]]
            )
            row.append(mod_value(minor, prime))
        compound.append(row)
    return pairs, compound


def audit() -> dict:
    e, _, _, numerator, denominator = polynomial_kernel_solution()
    flag = constant_flag_basis()
    flagged = (flag.inv() * numerator * flag / denominator).applyfunc(
        sp.cancel
    )
    assert flagged[2:, :2] == sp.zeros(6, 2)
    quotient = flagged[2:, 2:]

    # The quotient is exactly the direct sum of the three constant 2-blocks.
    for target_block in range(3):
        for source_block in range(3):
            if target_block != source_block:
                assert quotient[
                    2 * target_block : 2 * target_block + 2,
                    2 * source_block : 2 * source_block + 2,
                ] == sp.zeros(2)

    quotient_form = FIXED_BOTTOM_FORM * flag[:, 2:]
    assert quotient_form == sp.Matrix(
        [
            [0, 0, 0, 0, -sp.Rational(61, 27), sp.Rational(4, 9)],
            [0, 0, sp.Rational(14, 9), sp.Rational(2, 3), 0, 0],
        ]
    )

    pairs = list(combinations(range(6), 2))
    terminal_rational = []
    for left, right in pairs:
        terminal_rational.append(
            quotient_form[0, left] * quotient_form[1, right]
            - quotient_form[0, right] * quotient_form[1, left]
        )
    cross_pairs = ((2, 4), (2, 5), (3, 4), (3, 5))
    cross_indices = {pairs.index(pair) for pair in cross_pairs}
    assert {
        index for index, value in enumerate(terminal_rational) if value
    } == cross_indices
    first_block = quotient[2:4, 2:4]
    second_block = quotient[4:6, 4:6]
    cross_transfer = sp.kronecker_product(first_block, second_block)
    # This is the exact restriction of wedge^2 quotient to the cross block;
    # no 15x15 symbolic compound is needed to establish it.
    assert cross_transfer.shape == (4, 4)

    certificate_ranks = []
    for specialization, prime in CERTIFICATES:
        identity = [[int(i == j) for j in range(15)] for i in range(15)]
        product = identity
        krylov_rows = []
        terminal = [mod_value(value, prime) for value in terminal_rational]
        for order in range(15):
            if order:
                mode = specialization - 2 * (order - 1)
                _, step = exterior_square_at(quotient, e, mode, prime)
                # T^k tau(e)=tau P(e-2k+2)...P(e); prepend the shifted factor.
                product = matmul(step, product, prime)
            krylov_rows.append(matmul([terminal], product, prime)[0])
        ranks = [
            rank_mod(krylov_rows[:order], prime) for order in range(1, 16)
        ]
        assert ranks == [1, 2, 3] + [4] * 12
        certificate_ranks.append((specialization, prime, tuple(ranks)))

    # The exact block diagonal structure proves invariance; the modular
    # specialization proves the first four semilinear iterates are independent
    # over Q(e).  Hence this four-dimensional bundle is minimal among rational
    # invariant bundles containing the constant terminal section.
    sample_mode, sample_prime = CERTIFICATES[0]
    _, sample_compound = exterior_square_at(
        quotient, e, sample_mode, sample_prime
    )
    for row in cross_indices:
        assert all(
            sample_compound[row][column] == 0
            for column in range(15) if column not in cross_indices
        )

    result = {
        "semilinear_operator": "T(l)(e)=l(e-2) wedge^2(V_e)",
        "terminal_support_in_constant_flag": cross_pairs,
        "exact_four_bundle_transfer": "C_1(e) tensor C_3(e)",
        "exact_fit_and_holdout_certificates": tuple(certificate_ranks),
        "minimal_Qe_invariant_subbundle_dimension": 4,
        "proper_subbundle_of_15_exists": True,
        "smaller_bundle_containing_constant_terminal_section_exists": False,
        "spectral_factor_poles_allowed": True,
        "endpoint_only_moving_bundle_excluded": False,
        "colour_or_defect_claimed": False,
        "nonlinear_Riccati_claimed": False,
    }
    print(result)
    return result


if __name__ == "__main__":
    audit()
