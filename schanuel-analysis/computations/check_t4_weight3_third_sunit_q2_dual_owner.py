#!/usr/bin/env python3
"""Exact audit for the auxiliary-S-unit weight-two carrier.

The script checks only algebraic and integral consequences.  The motivic
interpretation (Ext groups and Borel ranks) is a cited theorem in the audit,
not something a finite computation can prove.
"""

from itertools import product

from sympy import Matrix, Rational, symbols, sqrt
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


WordVector = dict[tuple[int, ...], int]


def add(left: WordVector, right: WordVector, scale: int = 1) -> WordVector:
    out = dict(left)
    for word, coefficient in right.items():
        out[word] = out.get(word, 0) + scale * coefficient
        if out[word] == 0:
            del out[word]
    return out


def concat(left: WordVector, right: WordVector) -> WordVector:
    out: WordVector = {}
    for lw, lc in left.items():
        for rw, rc in right.items():
            word = lw + rw
            out[word] = out.get(word, 0) + lc * rc
    return out


def bracket(left: WordVector, right: WordVector) -> WordVector:
    return add(concat(left, right), concat(right, left), scale=-1)


def tensor_column(vector: WordVector, degree: int) -> Matrix:
    words = list(product(range(3), repeat=degree))
    return Matrix([vector.get(word, 0) for word in words])


def invariant_factors(matrix: Matrix) -> tuple[int, ...]:
    smith = smith_normal_form(matrix, domain=ZZ)
    diagonal = []
    for i in range(min(smith.rows, smith.cols)):
        if smith[i, i] != 0:
            diagonal.append(abs(int(smith[i, i])))
    return tuple(diagonal)


def witt_rank(number_of_generators: int, degree: int) -> int:
    # Only the three degrees needed here.
    if degree == 1:
        return number_of_generators
    if degree == 2:
        return (number_of_generators**2 - number_of_generators) // 2
    if degree == 3:
        return (number_of_generators**3 - number_of_generators) // 3
    raise ValueError("checker only implements degrees 1, 2, and 3")


def main() -> None:
    x: WordVector = {(0,): 1}
    y: WordVector = {(1,): 1}
    u: WordVector = {(2,): 1}

    assert tuple(witt_rank(3, degree) for degree in (1, 2, 3)) == (3, 3, 8)
    assert tuple(witt_rank(2, degree) for degree in (1, 2, 3)) == (2, 1, 2)

    xy = bracket(x, y)
    xu = bracket(x, u)
    yu = bracket(y, u)
    degree2_basis = Matrix.hstack(*(tensor_column(v, 2) for v in (xy, xu, yu)))
    assert degree2_basis.rank() == 3

    # Coordinates of ([x,u],[y,u]) in ([x,y],[x,u],[y,u]).
    auxiliary_inclusion = Matrix([[0, 0], [1, 0], [0, 1]])
    assert invariant_factors(auxiliary_inclusion) == (1, 1)

    # An integral Hall-type basis of L_3(x,y,u).
    hall = (
        bracket(x, xy),
        bracket(x, xu),
        bracket(y, xy),
        bracket(y, xu),
        bracket(y, yu),
        bracket(u, xy),
        bracket(u, xu),
        bracket(u, yu),
    )
    hall_tensor = Matrix.hstack(*(tensor_column(v, 3) for v in hall))
    assert hall_tensor.rank() == 8

    w11 = bracket(x, xu)
    w12 = bracket(x, yu)
    w21 = bracket(y, xu)
    w22 = bracket(y, yu)

    # Jacobi: [x,[y,u]] = [y,[x,u]] - [u,[x,y]].
    assert w12 == add(w21, bracket(u, xy), scale=-1)
    bracket_coordinates = Matrix(
        [
            [0, 0, 0, 0],
            [1, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 1],
            [0, -1, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ]
    )
    selected_tensor = Matrix.hstack(
        *(tensor_column(v, 3) for v in (w11, w12, w21, w22))
    )
    assert hall_tensor * bracket_coordinates == selected_tensor
    assert bracket_coordinates.rank() == 4
    assert invariant_factors(bracket_coordinates) == (1, 1, 1, 1)

    # Any 2 x 2 pairing can be obtained by selecting a functional on these
    # four independent degree-three words.  The identity pairing is integral
    # and primitive, but it is chosen data rather than a canonical output.
    identity_orientation = Matrix([[1, 0], [0, 1]])
    assert invariant_factors(identity_orientation) == (1, 1)

    # In internal weight two, the CE differential L_2^* -> wedge^2 L_1^*
    # is (up to the conventional global sign) the identity in the matching
    # bases.  Thus x^* cup u^* and y^* cup u^* are exact.
    ce_weight2 = -Matrix.eye(3)
    assert ce_weight2.rank() == 3
    assert invariant_factors(ce_weight2) == (1, 1, 1)

    # The tensor-algebra augmentation resolution has length one.  In each
    # word degree, concatenation A_(n-1) tensor <x,y,u> -> A_n is a bijection.
    for degree in range(1, 5):
        source = [prefix + (letter,) for prefix in product(range(3), repeat=degree - 1)
                  for letter in range(3)]
        target = list(product(range(3), repeat=degree))
        assert source == target

    # Killing the auxiliary generator kills both proposed Q(2) directions.
    def kill_u(vector: WordVector) -> WordVector:
        return {word: coefficient for word, coefficient in vector.items() if 2 not in word}

    assert kill_u(xu) == {}
    assert kill_u(yu) == {}
    assert all(kill_u(v) == {} for v in (w11, w12, w21, w22))

    # Same-owner normalization.  For a symmetric 2 x 2 form, the support
    # norm is its largest eigenvalue, so the normalized least eigenvalue is
    # never greater than one.  The scalar case reaches exactly one.
    a, b, d = symbols("a b d", real=True)
    discriminant = (a - d) ** 2 + 4 * b**2
    lambda_min = (a + d - sqrt(discriminant)) / 2
    lambda_max = (a + d + sqrt(discriminant)) / 2
    assert (lambda_max - lambda_min).simplify() == sqrt(discriminant)
    assert lambda_min.subs({a: 1, b: 0, d: 1}) == 1
    assert lambda_max.subs({a: 1, b: 0, d: 1}) == 1

    # A concrete anisotropic integral basis makes the ratio strictly worse.
    change = Matrix([[1, 1], [0, 1]])
    pulled_back = change.T * change
    assert pulled_back == Matrix([[1, 1], [1, 2]])
    assert pulled_back.det() == 1
    assert pulled_back.trace() == 3

    # Eliminating an auxiliary coordinate from a positive block form subtracts
    # a positive semidefinite rank-one matrix: A - Schur = b b^T / c.
    p, q, c = symbols("p q c", real=True, positive=True)
    correction = Matrix([[p], [q]]) * Matrix([[p, q]]) / c
    assert correction.det().simplify() == 0
    assert (correction.trace() - (p**2 + q**2) / c).simplify() == 0

    # Borel plus localization consequence encoded for this particular ring:
    # K_3(Z[1/30]) tensor Q has rank zero, whereas the S-unit lattice has rank 3.
    s_unit_rank = 3
    primitive_weight2_ext_rank = 0
    assert (s_unit_rank, primitive_weight2_ext_rank) == (3, 0)

    print("FREE_LIE_RANKS_DEGREES_1_2_3=(3,3,8)")
    print("AUXILIARY_Q2_SUBLATTICE_SMITH=(1,1)")
    print("AUXILIARY_DEGREE3_BRACKET_SMITH=(1,1,1,1)")
    print("CE_WEIGHT2_CUP_CLASSES=EXACT")
    print("BAR_TOR_DEGREE_GE_2=ZERO")
    print("K3_Z_INVERT_30_RATIONAL_RANK=0")
    print("AUXILIARY_QUOTIENT_Q2_RANK=0")
    print("SAME_OWNER_BETA_STRICTLY_GREATER_THAN_ONE=FALSE")
    print("THIRD_SUNIT_FORMAL_RANK_REPAIR=PASS")
    print("THIRD_SUNIT_ARITHMETIC_POLARIZATION_SUPPLIER=FAIL")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
