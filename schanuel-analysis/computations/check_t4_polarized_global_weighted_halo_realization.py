#!/usr/bin/env python3
"""Exact low-memory audit for the polarized global halo realization gap."""

from itertools import combinations

import sympy as sp


def wedge2(x: sp.Matrix, y: sp.Matrix) -> sp.Matrix:
    """Coordinates of x wedge y in lexicographic exterior basis."""
    return sp.Matrix([x[i] * y[j] - x[j] * y[i]
                      for i, j in combinations(range(x.rows), 2)])


def compound2(matrix: sp.Matrix) -> sp.Matrix:
    """Matrix of exterior-square functor in lexicographic bases."""
    pairs = list(combinations(range(matrix.rows), 2))
    source_pairs = list(combinations(range(matrix.cols), 2))
    return sp.Matrix([
        [matrix[i, a] * matrix[j, b] - matrix[i, b] * matrix[j, a]
         for a, b in source_pairs]
        for i, j in pairs
    ])


def check_linear_wedge_no_go() -> None:
    # If a linear L agreed with wedge, its values on the four direct-sum basis
    # vectors would all vanish because one argument is zero.
    e1 = sp.Matrix([1, 0])
    e2 = sp.Matrix([0, 1])
    zero = sp.zeros(2, 1)
    basis_images_forced = [wedge2(e1, zero), wedge2(e2, zero),
                           wedge2(zero, e1), wedge2(zero, e2)]
    assert all(image == sp.zeros(1, 1) for image in basis_images_forced)
    linear_prediction = basis_images_forced[0] + basis_images_forced[3]
    actual = wedge2(e1, e2)
    assert linear_prediction == sp.zeros(1, 1)
    assert actual == sp.ones(1, 1)


def check_homogeneity_no_go() -> None:
    x = sp.Matrix([1, 2, -1])
    y = sp.Matrix([2, -1, 3])
    exterior_gram = sp.diag(2, 3, 5)
    w = wedge2(x, y)
    energy = (w.T * exterior_gram * w)[0]
    assert energy > 0
    for t in (sp.Integer(2), sp.Integer(3), sp.Rational(1, 2)):
        scaled_w = wedge2(t * x, t * y)
        scaled_energy = (scaled_w.T * exterior_gram * scaled_w)[0]
        assert sp.simplify(scaled_energy - t ** 4 * energy) == 0
        assert sp.simplify(scaled_energy - t ** 2 * energy) != 0


def check_exterior_functor_repair() -> None:
    frame = sp.Matrix([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
    x = sp.Matrix([2, -1, 3])
    y = sp.Matrix([1, 4, -2])
    exterior_frame = compound2(frame)
    assert exterior_frame * wedge2(x, y) == wedge2(frame * x, frame * y)

    # The weighted exterior Gram is a genuine positive rational polarization.
    gram = exterior_frame.inv().T * exterior_frame.inv()
    assert gram.is_positive_definite
    z = sp.Matrix([3, -2, 1])
    assert sp.simplify((exterior_frame * z).T * gram *
                       (exterior_frame * z))[0] == (z.T * z)[0]


def check_noncanonical_polarization_extensions() -> None:
    # Same algebraic basis and same two marginal norms, different halo quotient.
    schurs = []
    for t in (sp.Rational(0), sp.Rational(3, 5), sp.Rational(99, 100)):
        gram = sp.Matrix([[1, t], [t, 1]])
        assert gram.is_positive_definite
        assert gram[0, 0] == gram[1, 1] == 1
        schur = gram[1, 1] - gram[1, 0] * gram[0, 0] ** -1 * gram[0, 1]
        assert schur == 1 - t * t
        schurs.append(schur)
    assert len(set(schurs)) == len(schurs)
    assert schurs[-1] < sp.Rational(1, 50)


def check_projected_halo_determinant_identity() -> None:
    old = sp.Matrix([[1], [1], [0], [1]])
    halo = sp.Matrix([[1, 0], [0, 1], [1, 1], [2, -1]])
    assembly = old.row_join(halo)
    gram = assembly.T * assembly
    old_gram = gram[:1, :1]
    cross = gram[:1, 1:]
    halo_gram = gram[1:, 1:]
    schur = halo_gram - cross.T * old_gram.inv() * cross

    projector = old * old_gram.inv() * old.T
    projected = halo.T * (sp.eye(old.rows) - projector) * halo
    assert sp.simplify(schur - projected) == sp.zeros(2)
    assert schur.is_positive_definite

    # det(Q) is the squared area of the projected halo columns, equivalently
    # the product of their squared nonzero singular values.
    projected_columns = (sp.eye(old.rows) - projector) * halo
    assert sp.simplify(projected_columns.T * projected_columns - schur) == sp.zeros(2)
    assert schur.det() > 0
    assert sp.simplify(gram.det() - old_gram.det() * schur.det()) == 0


def main() -> None:
    check_linear_wedge_no_go()
    print("linear raw-pair to wedge realization: STRICT NO-GO")
    check_homogeneity_no_go()
    print("quartic exterior energy versus quadratic polarization: STRICT NO-GO")
    check_exterior_functor_repair()
    print("linearized exterior functor and rational polarization: PASS")
    check_noncanonical_polarization_extensions()
    print("algebraic/marginal data do not determine halo Schur metric: PASS")
    check_projected_halo_determinant_identity()
    print("projected-halo frame/Schur determinant identity: PASS")
    print("NEXT_TARGET=PROJECTED_EXTERIOR_HALO_DETERMINANT_BOUND")


if __name__ == "__main__":
    main()
