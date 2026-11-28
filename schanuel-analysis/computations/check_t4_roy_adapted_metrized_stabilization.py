"""Exact metric spectrum for the Roy-adapted rank-one ambient shear."""

import sympy as sp


def main() -> None:
    dimension = 6
    e0 = sp.zeros(dimension, 1)
    e0[0, 0] = 1
    v = sp.Matrix([0, 2, -3, 0, -2, 2])
    p = sp.eye(dimension) + e0 * v.T
    assert p.det() == 1
    assert p.inv() == sp.eye(dimension) - e0 * v.T
    assert p * e0 == e0

    # Standard metric: exact two nontrivial generalized eigenvalues.
    standard_pullback = p.T * p
    standard_polynomial = sp.factor((standard_pullback - sp.Symbol("t") * sp.eye(dimension)).det())
    expected_standard = (1 - sp.Symbol("t")) ** 4 * (
        sp.Symbol("t") ** 2 - 23 * sp.Symbol("t") + 1
    )
    assert sp.expand(standard_polynomial - expected_standard) == 0
    lambda_plus = (sp.Integer(23) + 5 * sp.sqrt(21)) / 2
    lambda_minus = (sp.Integer(23) - 5 * sp.sqrt(21)) / 2
    assert sp.simplify(lambda_plus * lambda_minus) == 1

    # A non-diagonal rational SPD metric verifies the general tau formula.
    a = sp.Matrix(
        [
            [2, 1, 0, 0, 0, 0],
            [0, 3, 1, 0, 0, 0],
            [0, 0, 2, 1, 0, 0],
            [0, 0, 0, 5, 1, 0],
            [0, 0, 0, 0, 3, 1],
            [1, 0, 0, 0, 0, 4],
        ]
    )
    gram = a.T * a
    pullback = p.T * gram * p
    tau_squared = sp.factor((e0.T * gram * e0)[0] * (v.T * gram.inv() * v)[0])
    t = sp.Symbol("t")
    generalized = sp.factor((pullback - t * gram).det() / gram.det())
    expected = sp.factor((1 - t) ** (dimension - 2) * (t**2 - (tau_squared + 2) * t + 1))
    assert sp.simplify(generalized - expected) == 0
    assert pullback.det() == gram.det()
    assert pullback != gram

    # Functional and owner transport are exact; no second factor three occurs.
    lowest = sp.Matrix([[1, 0, 0, 0, 0, 0]])
    desired = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    assert lowest * p == desired
    assert p * e0 == e0
    owner = 3 * e0
    assert p * owner == owner

    # A target shear fixing E does not change the source minimization problem.
    endpoint = sp.Matrix([[1, 2], [0, 3]])
    target_shear = sp.Matrix([[1, 4], [0, 1]])
    target_owner = sp.Matrix([1, 0])
    assert target_shear * target_owner == target_owner
    source_gram = sp.diag(2, 5)
    old_solution = endpoint.inv() * target_owner
    new_solution = (target_shear * endpoint).inv() * target_owner
    assert old_solution == new_solution
    assert (old_solution.T * source_gram * old_solution)[0] == (
        new_solution.T * source_gram * new_solution
    )[0]

    print("T4_ROY_ADAPTED_METRIZED_STABILIZATION=PASS")
    print("STANDARD_TAU_SQUARED=21")
    print("STANDARD_LAMBDA_PLUS=(23+5*sqrt(21))/2")
    print("GENERAL_NONTRIVIAL_SPECTRUM=lambda_+,lambda_-_reciprocal")
    print("DETERMINANT_DISTORTION=1")
    print("ROY_FUNCTIONAL_TRANSPORT_EXACT=True")
    print("OWNER_3_CHARGED_AGAIN=False")
    print("LITERAL_WEIGHTED_GRAM_INVARIANCE=False")
    print("GLOBAL_T2_WEIGHTED_GRAM_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
