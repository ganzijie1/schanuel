"""Minimal exact checker for the coordinate Koszul theorem at r=3.

The finite cube has 0 <= v_i <= 1.  It verifies integral exactness, unit
Smith factors, signs, saturated H0, evaluation at the origin, and the strict
separation between Koszul relation index and certificate image index.
"""

from itertools import combinations, product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


RANK = 3
TOP_EXPONENTS = (1, 1, 1)


def chain_basis(degree):
    basis = []
    for wedge in combinations(range(RANK), degree):
        wedge_set = set(wedge)
        ranges = [
            range(TOP_EXPONENTS[index])
            if index in wedge_set
            else range(TOP_EXPONENTS[index] + 1)
            for index in range(RANK)
        ]
        for exponents in product(*ranges):
            basis.append((wedge, exponents))
    return basis


def differential(degree, signed=True):
    source = chain_basis(degree)
    target = chain_basis(degree - 1)
    target_index = {cell: index for index, cell in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for column, (wedge, exponents) in enumerate(source):
        for position, variable in enumerate(wedge):
            next_wedge = wedge[:position] + wedge[position + 1 :]
            next_exponents = list(exponents)
            next_exponents[variable] += 1
            row = target_index[(next_wedge, tuple(next_exponents))]
            matrix[row, column] += (-1) ** position if signed else 1
    return matrix


def nonzero_smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[index, index]))
        for index in range(min(normal.rows, normal.cols))
        if normal[index, index] != 0
    ]


def main():
    bases = [chain_basis(degree) for degree in range(RANK + 1)]
    differentials = {degree: differential(degree) for degree in range(1, RANK + 1)}
    wrong_differentials = {
        degree: differential(degree, signed=False)
        for degree in range(1, RANK + 1)
    }

    assert [len(basis) for basis in bases] == [8, 12, 6, 1]
    for degree in range(2, RANK + 1):
        assert (
            differentials[degree - 1] * differentials[degree]
            == sp.zeros(len(bases[degree - 2]), len(bases[degree]))
        )
    assert wrong_differentials[1] * wrong_differentials[2] != sp.zeros(8, 6)
    assert wrong_differentials[2] * wrong_differentials[3] != sp.zeros(12, 1)

    expected_ranks = {1: 7, 2: 5, 3: 1}
    for degree, matrix in differentials.items():
        factors = nonzero_smith_factors(matrix)
        assert matrix.rank() == expected_ranks[degree]
        assert len(factors) == expected_ranks[degree]
        assert set(factors) == {1}

    for degree in range(1, RANK):
        kernel_rank = len(bases[degree]) - differentials[degree].rank()
        assert kernel_rank == differentials[degree + 1].rank()
    assert differentials[RANK].cols - differentials[RANK].rank() == 0
    assert len(bases[0]) - differentials[1].rank() == 1

    # Evaluation at V_1=V_2=V_3=0 is the augmentation to saturated H0=Z.
    origin = bases[0].index(((), (0, 0, 0)))
    augmentation = sp.zeros(1, len(bases[0]))
    augmentation[0, origin] = 1
    assert augmentation * differentials[1] == sp.zeros(1, len(bases[1]))

    # A small relation-decorated CRC map.  Columns are 2, 3, V1, V2, V3.
    phi_free = sp.zeros(len(bases[0]), 5)
    phi_free[origin, 0] = 2
    phi_free[origin, 1] = 3
    for column, variable in enumerate(range(RANK), start=2):
        row = bases[0].index(((), tuple(1 if i == variable else 0 for i in range(RANK))))
        phi_free[row, column] = 1
    phi_relation = augmentation * phi_free
    assert phi_relation == sp.Matrix([[2, 3, 0, 0, 0]])
    assert phi_relation.rank() == 1
    assert len(phi_relation.nullspace()) == 4
    certificate = sp.Matrix([-1, 1, 0, 0, 0])
    assert phi_relation * certificate == sp.Matrix([1])
    certificate_generator = sp.gcd_list([int(entry) for entry in phi_relation])
    assert certificate_generator == 1
    covolume_squared = sp.Rational(certificate_generator**2, int((phi_relation * phi_relation.T)[0]))
    assert covolume_squared == sp.Rational(1, 13)

    # Unit Koszul Smith factors do not force the certificate image to be
    # primitive: changing 3 to 4 leaves the relation complex unchanged.
    phi_even = sp.Matrix([[2, 4, 0, 0, 0]])
    even_generator = sp.gcd_list([int(entry) for entry in phi_even])
    assert even_generator == 2

    print(
        {
            "regular_sequence": "(V1,V2,V3)",
            "chain_ranks_C0_C1_C2_C3": [len(basis) for basis in bases],
            "differential_ranks_d1_d2_d3": [
                differentials[degree].rank() for degree in range(1, RANK + 1)
            ],
            "all_nonzero_smith_factors": [1],
            "higher_homology_zero_over_Z": True,
            "H0_saturated": True,
            "correct_face_signs_square_to_zero": True,
            "unsigned_faces_fail": True,
            "evaluation_augmentation": True,
            "coordinate_koszul_finite_index": 1,
            "crc_quotient_rank": 1,
            "crc_positive_generator": certificate_generator,
            "crc_covolume_squared": covolume_squared,
            "separate_even_certificate_generator": even_generator,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
