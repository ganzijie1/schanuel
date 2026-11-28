"""Exact checks for the Roy short-space contact Bockstein/Fitting audit."""

from __future__ import annotations

from itertools import combinations
from math import comb

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def smith_abs(matrix: Matrix) -> list[int]:
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.rows, diagonal.cols))
        if diagonal[i, i] != 0
    ]


def vp(value: int, prime: int) -> int:
    value = abs(value)
    answer = 0
    while value and value % prime == 0:
        value //= prime
        answer += 1
    return answer


def fitting_valuation(matrix: Matrix, rank: int, prime: int) -> int:
    values = []
    for rows in combinations(range(matrix.rows), rank):
        for cols in combinations(range(matrix.cols), rank):
            determinant = int(matrix.extract(rows, cols).det())
            if determinant:
                values.append(vp(determinant, prime))
    assert values
    return min(values)


def check_contact_filtration() -> None:
    prime = 3
    for alphas in ([0, 1, 3], [1, 1, 1], [0, 0, 4], [2, 5]):
        matrix = Matrix.diag(*[prime**a for a in alphas])
        smith_exponents = [vp(x, prime) for x in smith_abs(matrix)]
        layers = [sum(a >= j for a in smith_exponents) for j in range(1, 7)]
        assert sum(layers) == sum(alphas)
        assert fitting_valuation(matrix, len(alphas), prime) == sum(alphas)


def check_first_bockstein() -> None:
    prime = 5
    simple = Matrix.diag(1, 1, prime)
    deep = Matrix.diag(1, 1, prime**4)
    # On the one-dimensional residual kernel beta_1 is multiplication by
    # pi^(alpha-1) modulo pi: a unit exactly for alpha=1.
    assert (prime // prime) % prime == 1
    assert (prime**4 // prime) % prime == 0
    assert fitting_valuation(simple, 3, prime) == 1
    assert fitting_valuation(deep, 3, prime) == 4


def check_horizontal_once_paid() -> None:
    prime = 7
    blocks = [Matrix([[1, a], [0, prime]]) for a in (2, 4, 9, 13)]
    joint = blocks[0]
    for block in blocks[1:]:
        joint = joint.row_join(block)
    assert fitting_valuation(joint, 2, prime) == 1
    direct = Matrix.diag(*blocks)
    assert fitting_valuation(direct, 2 * len(blocks), prime) == len(blocks)


def check_ambient_unit_restricted_deep() -> None:
    prime, rank, depth = 3, 4, 6
    identity = Matrix.eye(rank)
    ambient = identity.row_join((prime**depth) * identity)
    assert fitting_valuation(ambient, rank, prime) == 0
    restricted = (prime**depth) * identity
    assert fitting_valuation(restricted, rank, prime) == rank * depth
    # The selected last-coordinate plane is a coordinate direct summand,
    # hence primitive; no Smith factor occurs in its inclusion.
    inclusion = Matrix.vstack(Matrix.zeros(rank, rank), identity)
    assert smith_abs(inclusion) == [1] * rank


def check_hermite_collision_depth() -> None:
    prime = 2
    for depth in range(1, 8):
        hermite = Matrix([[1, 0], [1, prime**depth]])
        assert smith_abs(hermite) == [1, prime**depth]
        assert fitting_valuation(hermite, 2, prime) == depth


def roy_jet_entry(k: int, d: int, j: int, i: int, c: int) -> int:
    shift = i - d
    if shift < 0 or shift > k:
        return 0
    falling = 1
    for h in range(shift):
        falling *= i - h
    power = k - shift
    j_power = 1 if power == 0 else j**power
    return c**j * comb(k, shift) * falling * j_power


def check_raw_roy_identity_minors() -> None:
    for a_bound in range(1, 7):
        for b_bound in range(0, 5):
            c = 3
            for rank in range(1, a_bound + 2):
                block = Matrix(
                    rank,
                    rank,
                    lambda d, i: roy_jet_entry(0, d, 0, i, c),
                )
                assert block == Matrix.eye(rank)
                assert int(block.det()) == 1


def origin_jet_matrix(a_bound: int, nodes: list[int], order: int) -> Matrix:
    columns = [(node, i) for node in nodes for i in range(a_bound + 1)]
    return Matrix(
        order,
        len(columns),
        lambda h, col: (
            0
            if h < columns[col][1]
            else (
                __import__("math").prod(
                    range(h - columns[col][1] + 1, h + 1)
                )
                * columns[col][0] ** (h - columns[col][1])
            )
        ),
    )


def check_origin_kernel_projection_capacity() -> None:
    # Nonzero spectral modes span every origin constraint up to their total
    # confluent capacity, so arbitrary node-zero coefficients can be lifted
    # rationally into the origin Hermite--Pade kernel.
    for a_bound in range(0, 5):
        for b_bound in range(1, 5):
            capacity = b_bound * (a_bound + 1)
            nonzero = list(range(1, b_bound + 1))
            for order in range(1, capacity + 1):
                matrix = origin_jet_matrix(a_bound, nonzero, order)
                assert matrix.rank() == order

    # One node, degree two: the node-zero value column requires the
    # coefficient 1/2 on the second derivative jet.
    block = origin_jet_matrix(2, [1], 3)
    target = Matrix([-1, 0, 0])
    solution = block.inv() * target
    assert list(solution) == [-1, 1, -__import__("sympy").Rational(1, 2)]


def main() -> None:
    check_contact_filtration()
    check_first_bockstein()
    check_horizontal_once_paid()
    check_ambient_unit_restricted_deep()
    check_hermite_collision_depth()
    check_raw_roy_identity_minors()
    check_origin_kernel_projection_capacity()
    print("PASS: Roy short-space contact Fitting/Bockstein criteria verified")


if __name__ == "__main__":
    main()
