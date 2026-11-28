"""Exact low-memory checks for the Bost/HN and Stepanov boundary audit."""

from __future__ import annotations

from fractions import Fraction
from math import ceil, factorial, gcd
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-BOST-HN-EXTERIOR-STEPANOV-SEMISTABILITY-AUDIT.md"


def jet_matrix(a_degree: int, b_degree: int, order: int) -> sp.Matrix:
    columns = [
        (i, j)
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]
    return sp.Matrix(
        [
            [
                0
                if h < i
                else factorial(h) // factorial(h - i) * j ** (h - i)
                for i, j in columns
            ]
            for h in range(order)
        ]
    )


def residue_kernel_map(a_degree: int, b_degree: int, order: int) -> sp.Matrix:
    """Matrix of the residue/Serre-dual parametrization of the jet kernel."""
    x = sp.symbols("x")
    multiplicity = a_degree + 1
    blocks = b_degree + 1
    dimension = multiplicity * blocks
    kernel_rank = dimension - order
    denominator = sp.prod((x - node) ** multiplicity for node in range(blocks))
    columns: list[sp.Matrix] = []
    for power in range(kernel_rank):
        numerator = x**power
        coefficients: list[sp.Expr] = []
        for node in range(blocks):
            regular_part = sp.cancel(
                numerator / (denominator / (x - node) ** multiplicity)
            )
            for additive_degree in range(multiplicity):
                derivative_order = multiplicity - additive_degree - 1
                principal_part = (
                    sp.diff(regular_part, x, derivative_order).subs(x, node)
                    / factorial(derivative_order)
                )
                coefficients.append(principal_part / factorial(additive_degree))
        columns.append(sp.Matrix(coefficients))
    return sp.Matrix.hstack(*columns)


def primitive_projective_height(matrix: sp.Matrix) -> int:
    entries = [Fraction(value) for value in matrix if value]
    denominator = 1
    for value in entries:
        denominator = sp.ilcm(denominator, value.denominator)
    integral = [int(value * denominator) for value in entries]
    content = 0
    for value in integral:
        content = gcd(content, abs(value))
    primitive = [value // content for value in integral]
    return max(abs(value) for value in primitive)


def smith_nonzero_factors(matrix: sp.Matrix) -> list[int]:
    normal = fmpz_mat(
        [[int(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]
    ).snf()
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.nrows(), normal.ncols()))
        if normal[i, i]
    ]


def modular_column_dependency(matrix: sp.Matrix, prime: int) -> list[int]:
    rows = [[int(matrix[i, j]) % prime for j in range(matrix.cols)] for i in range(matrix.rows)]
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(matrix.cols):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inverse = pow(rows[pivot_row][column], -1, prime)
        rows[pivot_row] = [(value * inverse) % prime for value in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [(x - scale * y) % prime for x, y in zip(rows[i], rows[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
    free = next(column for column in range(matrix.cols) if column not in pivot_columns)
    vector = [0] * matrix.cols
    vector[free] = 1
    for i in range(len(pivot_columns) - 1, -1, -1):
        column = pivot_columns[i]
        vector[column] = -sum(
            rows[i][j] * vector[j] for j in range(column + 1, matrix.cols)
        ) % prime
    return vector


def saturated_integer_kernel(matrix: sp.Matrix) -> sp.Matrix:
    columns: list[sp.Matrix] = []
    for vector in matrix.nullspace():
        denominator = sp.ilcm(*[value.q for value in vector])
        integral = [int(value * denominator) for value in vector]
        content = 0
        for value in integral:
            content = gcd(content, abs(value))
        columns.append(sp.Matrix([value // content for value in integral]))
    basis = sp.Matrix.hstack(*columns)
    while True:
        factors = smith_nonzero_factors(basis)
        index = int(sp.prod(factors))
        if index == 1:
            return basis
        prime = next(iter(sp.factorint(index)))
        relation = modular_column_dependency(basis, prime)
        replaced = next(i for i, value in enumerate(relation) if value)
        inverse = pow(relation[replaced], -1, prime)
        relation = [(value * inverse) % prime for value in relation]
        divided = basis * sp.Matrix(relation)
        assert all(int(value) % prime == 0 for value in divided)
        basis[:, replaced] = divided / prime


def check_tail_jet_isomorphism_and_scalar_invariance() -> None:
    # The full confluent jet matrix is invertible.  Therefore, after imposing
    # the first T jets, the remaining D-T jets separate the rational kernel.
    for a_degree, b_degree, order in ((1, 2, 3), (2, 2, 5), (1, 3, 5)):
        dimension = (a_degree + 1) * (b_degree + 1)
        full = jet_matrix(a_degree, b_degree, dimension)
        assert full.det() != 0
        head = full[:order, :]
        kernel_vectors = head.nullspace()
        kernel = sp.Matrix.hstack(*kernel_vectors)
        assert kernel.cols == dimension - order
        tail = full[order:, :] * kernel
        assert tail.det() != 0

    sample = sp.Matrix([[6, 10], [14, 22]])
    base_height = primitive_projective_height(sample)
    assert base_height == 11
    for scalar in (Fraction(7, 11), Fraction(16, 81), Fraction(-5, 2)):
        assert primitive_projective_height(sample * sp.Rational(scalar.numerator, scalar.denominator)) == base_height


def check_total_positive_perfect_system_counterexample() -> None:
    # Four increasing nodes give a strictly totally positive rank-two moment
    # configuration.  Its saturated kernel nevertheless has unbounded HN
    # spread.  This isolates what total positivity does not control.
    for parameter in (3, 7, 19, 61):
        matrix = sp.Matrix(
            [
                [1, 1, 1, 1],
                [1, 2, parameter + 1, parameter + 2],
            ]
        )
        assert all(value > 0 for value in matrix)
        for left in range(4):
            for right in range(left + 1, 4):
                assert matrix[:, [left, right]].det() > 0

        short = sp.Matrix([1, -1, -1, 1])
        long = sp.Matrix([parameter - 1, -parameter, 1, 0])
        basis = sp.Matrix.hstack(short, long)
        assert matrix * basis == sp.zeros(2, 2)
        # The last two coordinates of the standard (c,d) solution basis are
        # the identity; (short,long) differs from it unimodularly.
        assert gcd(*[abs(int(basis.extract(rows, cols).det()))
                     for rows in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
                     for cols in ((0, 1),)]) == 1
        gram_det = int((basis.T * basis).det())
        assert gram_det == 4 * (parameter * parameter + 1)

        # If a*short+b*long is independent of short then b != 0.  Its fourth
        # coordinate is a and its second has absolute value |a+bM|, so its
        # sup norm is at least M/2.
        for b in (-3, -2, -1, 1, 2, 3):
            for a in range(-2 * parameter, 2 * parameter + 1):
                vector = a * short + b * long
                sup_norm = max(abs(int(value)) for value in vector)
                assert sup_norm * 2 >= parameter


def check_consecutive_local_kernel_generation() -> None:
    # Kernels on r+1 consecutive node blocks generate the global kernel over Q.
    for a_degree, b_degree, order in ((1, 5, 5), (2, 5, 7), (1, 6, 6), (3, 5, 10)):
        block = a_degree + 1
        radius = ceil(order / block)
        matrix = jet_matrix(a_degree, b_degree, order)
        assert radius <= b_degree
        local_columns: list[sp.Matrix] = []
        for start in range(b_degree - radius + 1):
            first = start * block
            last = (start + radius + 1) * block
            window = matrix[:, first:last]
            assert window[:, : radius * block].rank() == order
            for vector in window.nullspace():
                embedded = sp.zeros(matrix.cols, 1)
                embedded[first:last, 0] = vector
                local_columns.append(embedded)
        local_sum = sp.Matrix.hstack(*local_columns)
        assert matrix * local_sum == sp.zeros(order, local_sum.cols)
        assert local_sum.rank() == matrix.cols - order


def check_integral_local_packet_cokernel() -> None:
    def local_sum(a_degree: int, b_degree: int, order: int) -> tuple[sp.Matrix, sp.Matrix]:
        block = a_degree + 1
        radius = ceil(order / block)
        matrix = jet_matrix(a_degree, b_degree, order)
        packets: list[sp.Matrix] = []
        for start in range(b_degree - radius + 1):
            first = start * block
            last = (start + radius + 1) * block
            local = saturated_integer_kernel(matrix[:, first:last])
            embedded = sp.zeros(matrix.cols, local.cols)
            embedded[first:last, :] = local
            packets.append(embedded)
        return matrix, sp.Matrix.hstack(*packets)

    # In this first nontrivial gluing model, the local transfer group is
    # Z/36 and repeats once for every added block.  Its 2-exponent stays two.
    a_degree, order = 1, 10
    block = a_degree + 1
    radius = ceil(order / block)
    first_window = jet_matrix(a_degree, radius, order)
    first_kernel = saturated_integer_kernel(first_window)
    projection = first_kernel[-block:, :]
    assert smith_nonzero_factors(projection) == [1, 36]
    overlap = jet_matrix(a_degree, radius - 1, order)
    overlap_index = int(sp.prod(smith_nonzero_factors(overlap)))
    enlarged_index = int(sp.prod(smith_nonzero_factors(first_window)))
    assert overlap_index // enlarged_index == 36

    # Translating all spectral nodes is an integral unitriangular target
    # operation, so the transfer group is stationary.
    shift = 3
    translated = jet_matrix(a_degree, radius + shift, order)[
        :, shift * block : (shift + radius + 1) * block
    ]
    unitriangular = sp.Matrix(
        order,
        order,
        lambda h, k: sp.binomial(h, k) * shift ** (h - k) if k <= h else 0,
    )
    assert unitriangular.det() == 1
    assert translated == unitriangular * first_window

    for b_degree in (6, 7, 8):
        matrix, generators = local_sum(a_degree, b_degree, order)
        assert matrix * generators == sp.zeros(order, generators.cols)
        factors = smith_nonzero_factors(generators)
        nontrivial = [factor for factor in factors if factor != 1]
        assert nontrivial == [36] * (b_degree - radius)
        assert max(sp.factorint(factor).get(2, 0) for factor in factors) == 2

    # A second confluent profile has trivial integral gluing obstruction.
    matrix, generators = local_sum(2, 5, 7)
    assert matrix * generators == sp.zeros(7, generators.cols)
    assert all(factor == 1 for factor in smith_nonzero_factors(generators))


def check_sliding_window_sum_operator() -> None:
    # The sum of coordinate-window inclusions has SS^t diagonal, with each
    # diagonal entry equal to the number of windows containing that block.
    blocks = 11
    width = 6
    windows = blocks - width + 1
    summation = sp.zeros(blocks, windows * width)
    for start in range(windows):
        for offset in range(width):
            summation[start + offset, start * width + offset] = 1
    gram = summation * summation.T
    assert gram.is_diagonal()
    counts = [int(gram[i, i]) for i in range(blocks)]
    assert max(counts) == width
    assert all(1 <= count <= width for count in counts)


def check_residue_serre_dual_kernel_model() -> None:
    for a_degree, b_degree, order in ((1, 3, 5), (2, 3, 7), (1, 4, 6)):
        dimension = (a_degree + 1) * (b_degree + 1)
        kernel_rank = dimension - order
        residue_map = residue_kernel_map(a_degree, b_degree, order)
        assert residue_map.shape == (dimension, kernel_rank)
        assert residue_map.rank() == kernel_rank
        assert jet_matrix(a_degree, b_degree, order) * residue_map == sp.zeros(
            order, kernel_rank
        )
        # The top numerator degree has exactly the first not-forced jet
        # nonzero, matching the residue at infinity calculation.
        next_jet = jet_matrix(a_degree, b_degree, order + 1)[order, :]
        assert (next_jet * residue_map[:, kernel_rank - 1])[0] != 0

        # For S=1, the coefficient of the highest pole at a node is the
        # reciprocal confluent factorial product.  This is the exact boundary
        # profile that a finite-interval Toeplitz argument must absorb.
        multiplicity = a_degree + 1
        blocks = b_degree + 1
        for node in range(blocks):
            row = node * multiplicity + multiplicity - 1
            expected = sp.Rational(
                (-1) ** (multiplicity * (blocks - 1 - node)),
                factorial(node) ** multiplicity
                * factorial(blocks - 1 - node) ** multiplicity
                * factorial(multiplicity - 1),
            )
            assert residue_map[row, 0] == expected


def check_dual_projection_quotient_model() -> None:
    for a_degree, b_degree, order in ((1, 3, 5), (2, 3, 7), (1, 4, 6)):
        jets = jet_matrix(a_degree, b_degree, order)
        kernel = saturated_integer_kernel(jets)
        gram = kernel.T * kernel
        projection = kernel * gram.inv() * kernel.T
        assert projection.T == projection
        assert projection * projection == projection
        assert jets * projection == sp.zeros(order, projection.cols)
        assert projection == sp.eye(jets.cols) - jets.T * (jets * jets.T).inv() * jets
        # Saturation of the kernel is equivalent to surjectivity of the
        # ambient coordinate restrictions onto the abstract dual lattice.
        assert all(factor == 1 for factor in smith_nonzero_factors(kernel.T))
        # The squared dual norm of a coordinate restriction is both the
        # diagonal Christoffel/projection value and its Gram-dual expression.
        for coordinate in range(kernel.rows):
            restriction = kernel[coordinate, :]
            assert projection[coordinate, coordinate] == (
                restriction * gram.inv() * restriction.T
            )[0]


def check_rank_one_slope_counterexample() -> None:
    # A genuine primitive rank-one quotient below the average slope.  This is
    # a finite mesoscopic window (minimal width is 3, while the width is 6),
    # not an asymptotic active-parameter counterexample.
    multiplicity, blocks, order = 2, 6, 4
    jets = jet_matrix(multiplicity - 1, blocks - 1, order)
    kernel = saturated_integer_kernel(jets)
    gram = kernel.T * kernel
    ambient_class = sp.Matrix(
        [44, -30, 20, -18, 7, -9, 1, -3, 0, 0, 0, 0]
    )
    abstract_class = kernel.T * ambient_class
    assert gcd(*[abs(int(value)) for value in abstract_class]) == 1
    dual_norm_squared = (abstract_class.T * gram.inv() * abstract_class)[0]
    assert dual_norm_squared == sp.Rational(416, 4825)
    assert gram.det() == 6991425
    rank = kernel.cols
    # -log ||phi|| > log(covol(L))/rank, equivalently the associated
    # rank-one quotient slope is strictly below the average slope.
    assert dual_norm_squared**rank * gram.det() < 1


def check_stepanov_characteristic_boundary() -> None:
    x = sp.symbols("x")
    # Zero counting itself is characteristic-free: multiplicity consumes
    # degree.  The finite-field compression comes from Frobenius.
    degree = 18
    multiplicity = 3
    points = (1, 2, 4, 7, 9, 12)
    polynomial = sp.prod((x - point) ** multiplicity for point in points)
    assert sp.degree(polynomial, x) == degree == multiplicity * len(points)

    for prime in (2, 3, 5, 7):
        frobenius = sp.Poly(x**prime - x, x, modulus=prime)
        assert all(frobenius.eval(value) == 0 for value in range(prime))
        # In characteristic p the derivative of x^p vanishes; over Q it does
        # not.  This is the inseparable feature unavailable to the exp graph.
        assert sp.Poly(sp.diff(x**prime, x), x, modulus=prime).is_zero
        assert sp.diff(x**prime, x) != 0


def check_active_exponent_ledger() -> None:
    average_height_power = sp.Rational(9, 10)
    admissible_last_height_power = sp.Integer(1)
    dimension_power = sp.Rational(9, 5)
    assert average_height_power < admissible_last_height_power
    assert dimension_power > admissible_last_height_power
    # Thus an o(N) HN defect is sufficient, whereas the naive square tail-jet
    # observation, whose row range reaches D, is supercritical.
    assert admissible_last_height_power - average_height_power == sp.Rational(1, 10)
    # A polynomial-height recurrence propagated through the spectral interval
    # or through T/(A+1) confluent blocks would have sublinear total defect.
    spectral_path_power = sp.Rational(3, 5)
    confluent_profile_path_power = sp.Rational(27, 20) - sp.Rational(6, 5)
    assert confluent_profile_path_power == sp.Rational(3, 20)
    assert spectral_path_power < 1
    assert confluent_profile_path_power < 1
    # Minimal windows have kernel rank A and a supercritical BV average.
    additive_degree_power = sp.Rational(6, 5)
    jet_order_power = sp.Rational(27, 20)
    minimal_window_bv_power = 2 * jet_order_power - additive_degree_power
    assert minimal_window_bv_power == sp.Rational(3, 2)
    # A mesoscopic W=N^beta window has rank exponent a+beta and BV power
    # 2u-a-beta.  beta=11/20 lies inside (1/2, B-power=3/5).
    beta = sp.Rational(11, 20)
    mesoscopic_bv_power = 2 * jet_order_power - additive_degree_power - beta
    assert sp.Rational(1, 2) < beta < spectral_path_power
    assert mesoscopic_bv_power == sp.Rational(19, 20) < 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "TAIL_JET_MAP_DETECTS_ALL_RATIONAL_DIRECTIONS: PROVED",
        "TAIL_JET_MAP_SUBCRITICAL_ADELIC_HEIGHT_PROVED: FALSE",
        "RATIONAL_SCALAR_NORMALIZATION_LOWERS_BOST_HEIGHT: FALSE",
        "TOTAL_POSITIVITY_IMPLIES_NEAR_SEMISTABILITY: FALSE",
        "CONSECUTIVE_LOCAL_KERNELS_GENERATE_F_OVER_Q: PROVED",
        "INTEGRAL_LOCAL_COKERNEL_IS_SMITH_TORSION: PROVED",
        "STEPANOV_FINITE_FIELD_FROBENIUS_TRANSFER_TO_EXP_GRAPH: FALSE",
        "STEPANOV_PROVIDES_ALL_HN_QUOTIENT_DETECTION: FALSE",
        "ACTIVE_NEAR_SEMISTABILITY_DEFECT_O_N: OPEN",
        "LOCAL_PACKET_HN_TRANSPORT: DEFINED",
        "MINIMAL_LOCAL_WINDOW_BV_HEIGHT_POWER: 3/2",
        "MESOSCOPIC_WINDOW_BV_HEIGHT_POWER_AT_BETA_11_20: 19/20",
        "SLIDING_WINDOW_MIN_SLOPE_TRANSFER: PROVED",
        "RESIDUE_SERRE_DUAL_KERNEL_MODEL: PROVED",
        "HN_DUAL_PROJECTION_REFORMULATION: PROVED",
        "SOBOLEV_CHRISTOFFEL_PROJECTOR_MODEL: PROVED",
        "RANK_ONE_EXACT_SEMISTABILITY: FALSE",
        "CAUCHY_BINET_RANK_ONE_DEFECT_POWER: 27/10",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_tail_jet_isomorphism_and_scalar_invariance()
    check_total_positive_perfect_system_counterexample()
    check_consecutive_local_kernel_generation()
    check_integral_local_packet_cokernel()
    check_sliding_window_sum_operator()
    check_residue_serre_dual_kernel_model()
    check_dual_projection_quotient_model()
    check_rank_one_slope_counterexample()
    check_stepanov_characteristic_boundary()
    check_active_exponent_ledger()
    check_report_contract()
    print("T4_BOST_HN_EXTERIOR_STEPANOV_SEMISTABILITY=PASS")
    print("TAIL_JET_ALL_DIRECTION_DETECTION=TRUE; AVAILABLE_HEIGHT_BOUND=SUPERCRITICAL")
    print("TOTAL_POSITIVITY_TO_NEAR_SEMISTABILITY=FALSE")
    print("STEPANOV_FROBENIUS_TRANSFER_TO_EXP_GRAPH=FALSE")
    print("ACTIVE_NEAR_SEMISTABILITY_DEFECT_O_N=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
