"""Exact checks for the translation/Forney description of the jet kernel."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TRANSLATION-FORNEY-KERNEL-CODE-AUDIT.md"


def jet_matrix(m: int, width: int, rows: int) -> sp.Matrix:
    return sp.Matrix(
        rows,
        m * width,
        lambda h, column: (
            0
            if h < column % m
            else factorial(h)
            // factorial(h - column % m)
            * (column // m) ** (h - column % m)
        ),
    )


def primitive(vector: sp.Matrix) -> sp.Matrix:
    denominator = sp.ilcm(*[sp.denom(entry) for entry in vector])
    values = [int(entry * denominator) for entry in vector]
    content = reduce(gcd, (abs(value) for value in values))
    values = [value // content for value in values]
    for value in values:
        if value:
            if value < 0:
                values = [-entry for entry in values]
            break
    return sp.Matrix(values)


def canonical_forney_generators(m: int, rows: int) -> list[sp.Matrix]:
    """Fundamental Krylov circuits in predictable-leading-position order."""
    quotient, remainder = divmod(rows, m)
    degrees = [quotient] * (m - remainder) + [quotient + 1] * remainder

    # The first rows columns in time/channel order are a confluent-Hermite
    # basis.  Express the designated next Krylov columns in that basis.
    base_width = quotient + (1 if remainder else 0)
    full = jet_matrix(m, quotient + 2, rows)
    base_indices = list(range(quotient * m)) + list(
        range(quotient * m, quotient * m + remainder)
    )
    base = full[:, base_indices]
    assert base.det() != 0

    leading_channels = list(range(remainder, m)) + list(range(remainder))
    generators: list[sp.Matrix] = []
    for degree, channel in zip(degrees, leading_channels):
        leading_index = degree * m + channel
        coefficients = base.inv() * full[:, leading_index]
        vector = sp.zeros(m * (degree + 1), 1)
        for index, value in zip(base_indices, coefficients):
            if index < vector.rows:
                vector[index] = -value
        vector[leading_index] = 1
        generators.append(primitive(vector))
    return generators


def shift(vector: sp.Matrix, m: int, width: int, amount: int) -> sp.Matrix:
    result = sp.zeros(m * width, 1)
    local_width = vector.rows // m
    for node in range(local_width):
        for channel in range(m):
            result[(node + amount) * m + channel] = vector[node * m + channel]
    return result


def polynomial_generator_matrix(generators: list[sp.Matrix], m: int) -> sp.Matrix:
    x = sp.symbols("x")
    matrix = sp.zeros(m, m)
    for column, vector in enumerate(generators):
        for node in range(vector.rows // m):
            for channel in range(m):
                matrix[channel, column] += vector[node * m + channel] * x**node
    return matrix


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    divisor = 0
    for columns in combinations(range(matrix.cols), matrix.rows):
        divisor = gcd(divisor, abs(int(matrix[:, columns].det(method="domain-ge"))))
    return divisor


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "JET_KERNEL_IS_A_TRANSLATION_CONVOLUTIONAL_CODE:      PROVED",
        "TRUNCATED_CONTROL_RANK:                              min(T,mR)",
        "FORNEY_INDICES:                                      floor(T/m),ceil(T/m)",
        "NUMBER_OF_MODULE_GENERATORS:                         m",
        "MAXIMUM_GENERATOR_NODE_LENGTH:                       ceil(T/m)+1",
        "SHIFTS_OF_FORNEY_GENERATORS_FORM_Q_BASIS:            PROVED",
        "SHORT_FORNEY_HEIGHT_IMPLIES_RANK_ONE_GATE:           PROVED",
        "CANONICAL_EXTRAPOLATION_GENERATOR_LOG_HEIGHT:        Omega(T)",
        "CANONICAL_FORNEY_BASIS_CLOSES_ACTIVE_GATE:           FALSE",
        "KNOWN_CANONICAL_INTEGRAL_HEIGHT_IS_SUBCRITICAL:      FALSE",
        "ACTIVE_PRIMITIVE_FORNEY_HEIGHT_O_N:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_rank_growth_and_forney_dimensions() -> None:
    for m, rows in ((2, 5), (3, 7), (3, 8), (4, 9), (4, 11)):
        quotient, remainder = divmod(rows, m)
        indices = [quotient] * (m - remainder) + [quotient + 1] * remainder
        assert sum(indices) == rows
        for width in range(1, quotient + 4):
            matrix = jet_matrix(m, width, rows)
            assert matrix.rank() == min(rows, m * width)
            predicted_kernel = sum(max(0, width - index) for index in indices)
            assert matrix.cols - matrix.rank() == predicted_kernel


def check_shifted_generators_are_full_kernel_basis() -> None:
    x = sp.symbols("x")
    for m, rows, width in ((2, 5, 7), (3, 7, 7), (3, 8, 7), (4, 9, 7)):
        generators = canonical_forney_generators(m, rows)
        assert len(generators) == m
        matrix = jet_matrix(m, width, rows)
        shifted = []
        for generator in generators:
            local_width = generator.rows // m
            for amount in range(width - local_width + 1):
                vector = shift(generator, m, width, amount)
                assert matrix * vector == sp.zeros(rows, 1)
                shifted.append(vector)
        basis = sp.Matrix.hstack(*shifted)
        assert basis.cols == m * width - rows
        assert basis.rank() == m * width - rows

        polynomial_matrix = polynomial_generator_matrix(generators, m)
        determinant = sp.Poly(sp.expand(polynomial_matrix.det()), x)
        quotient = sp.div(determinant, sp.Poly((x - 1) ** rows, x))
        assert quotient[1].is_zero
        assert quotient[0].degree() == 0


def check_local_covolume_product_constraint() -> None:
    # In the minimal window the shifted primitive Forney generators form a
    # full-rank sublattice of the saturated kernel.  Hadamard therefore puts
    # the saturated covolume below the product of their Euclidean norms.
    m, rows = 2, 5
    generators = canonical_forney_generators(m, rows)
    width = 4
    matrix = jet_matrix(m, width, rows)
    shifted = []
    for generator in generators:
        local_width = generator.rows // m
        shifted.extend(
            shift(generator, m, width, amount)
            for amount in range(width - local_width + 1)
        )
    basis = sp.Matrix.hstack(*shifted)
    assert basis.cols == matrix.cols - rows
    sublattice_covol_squared = int((basis.T * basis).det())
    divisor = gcd_maximal_minors(matrix)
    saturated_covol_squared = sp.factor((matrix * matrix.T).det() / divisor**2)
    assert sublattice_covol_squared % int(saturated_covol_squared) == 0
    product_norm_squared = sp.prod((vector.T * vector)[0] for vector in shifted)
    assert product_norm_squared >= sublattice_covol_squared


def check_canonical_extrapolation_height() -> None:
    # For T=mq, the value-at-q generator is Hermite extrapolation from the
    # q preceding full m-jet blocks.  Its highest-derivative coefficient at
    # node j divided by its target coefficient has the exact cardinal-basis
    # magnitude below.
    for m, quotient in ((2, 3), (3, 3), (3, 4), (4, 3)):
        rows = m * quotient
        generator = canonical_forney_generators(m, rows)[0]
        target = generator[quotient * m]
        node = quotient // 2
        coefficient = generator[node * m + m - 1]
        cardinal_value = sp.Rational(
            (quotient - node) ** (m - 1)
            * sp.binomial(quotient, node) ** m,
            factorial(m - 1),
        )
        assert abs(sp.Rational(coefficient, target)) == cardinal_value
        reduced_numerator = int(sp.numer(cardinal_value))
        assert abs(int(coefficient)) >= reduced_numerator
        assert reduced_numerator >= (
            (quotient - node) ** (m - 1)
            * sp.binomial(quotient, node) ** m
            // factorial(m - 1)
        )


def check_active_exponents() -> None:
    m_power = sp.Rational(6, 5)
    width_power = sp.Rational(11, 20)
    rows_power = sp.Rational(27, 20)
    forney_degree_power = rows_power - m_power
    dimension_power = m_power + width_power
    sigma_power = 2 * rows_power - dimension_power
    assert forney_degree_power == sp.Rational(3, 20)
    assert dimension_power == sp.Rational(7, 4)
    assert sigma_power == sp.Rational(19, 20)
    assert rows_power > 1
    assert sigma_power < 1


def main() -> None:
    require_markers()
    check_rank_growth_and_forney_dimensions()
    check_shifted_generators_are_full_kernel_basis()
    check_local_covolume_product_constraint()
    check_canonical_extrapolation_height()
    check_active_exponents()
    print("PASS: balanced Forney generators and all finite shifts give the full rational kernel")


if __name__ == "__main__":
    main()
