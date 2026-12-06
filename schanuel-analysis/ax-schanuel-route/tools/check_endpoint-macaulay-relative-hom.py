#!/usr/bin/env python3
"""Exact checks for Note 1000: relative Hom and Macaulay closure."""

from itertools import product

from sympy import Matrix, eye, kronecker_product, zeros


def monomials_2(max_degree):
    return [(a, b) for degree in range(max_degree + 1)
            for a in range(degree + 1)
            for b in [degree - a]]


def unit_row(basis, monomial):
    row = [0] * len(basis)
    row[basis.index(monomial)] = 1
    return row


def consistent(left, right):
    """Whether left*x=right is consistent over Q."""
    left = Matrix(left)
    right = Matrix(right)
    return left.rank() == left.row_join(right).rank()


def check_small_two_term_obstruction():
    # d_D X_1 = X_0 d_E.  With X_0=I, this asks whether d_E lies in im d_D.
    d_D = Matrix([[1], [0]])
    good_d_E = Matrix([[1], [0]])
    bad_d_E = Matrix([[0], [1]])
    X_0 = eye(2)

    assert consistent(d_D, X_0 * good_d_E)
    assert not consistent(d_D, X_0 * bad_d_E)

    # The vectorized operator for d_D X_1-X_0 d_E is the advertised
    # Kronecker chain-map equation.  Here X_0 is also allowed to vary.
    # Unknown order is vec(X_1), vec(X_0), with column-major vectorization.
    operator = kronecker_product(eye(1), d_D).row_join(
        -kronecker_product(good_d_E.T, eye(2)))
    good_unknown = Matrix([1, 1, 0, 0, 1])  # X_1=1, X_0=I
    assert operator * good_unknown == zeros(2, 1)


def check_cone_null_homotopy_is_the_right_condition():
    # K_0 --kappa--> E_0, with kappa(1)=first basis vector.
    kappa = Matrix([[1], [0]])
    # D_1 --d_D--> D_0 has image span(first basis vector).
    d_D = Matrix([[1], [0]])

    # Psi=I does not literally kill kappa, but Psi*kappa=d_D*1, so it
    # extends over Cone(kappa) using the homotopy h=1.
    psi = eye(2)
    h = Matrix([[1]])
    assert psi * kappa != zeros(2, 1)
    assert d_D * h == psi * kappa

    # Sending kappa to the second basis vector gives a genuine obstruction.
    obstructed_psi = Matrix([[0, 0], [1, 0]])
    assert not consistent(d_D, obstructed_psi * kappa)


def multiply_monomials(left, right, cutoff):
    out = (left[0] + right[0], left[1] + right[1])
    return out if sum(out) <= cutoff else None


def module_closure(seed_monomials, cutoff):
    multipliers = monomials_2(cutoff)
    closure = set()
    for seed, multiplier in product(seed_monomials, multipliers):
        value = multiply_monomials(seed, multiplier, cutoff)
        if value is not None:
            closure.add(value)
    return closure


def check_four_conditions_do_not_imply_macaulay_annihilation():
    cutoff = 4
    basis = monomials_2(cutoff)
    boundary = [(0, 1), (0, 2), (0, 3), (0, 4)]
    macaulay = [monomial for monomial in basis if monomial[1] >= 1]

    B = Matrix([unit_row(basis, monomial) for monomial in boundary])
    M = Matrix([unit_row(basis, monomial) for monomial in macaulay])
    lam = Matrix(unit_row(basis, (1, 1)))

    assert B * lam == zeros(4, 1)
    assert M * lam != zeros(len(macaulay), 1)
    assert B.rank() == 4
    assert M.rank() > B.rank()

    # Multiplicative closure repairs the failure: y alone generates exactly
    # all truncated monomial rows of I=(y).
    closed = module_closure({(0, 1)}, cutoff)
    assert closed == set(macaulay)
    R = Matrix([unit_row(basis, monomial) for monomial in sorted(closed)])
    assert R.rank() == M.rank()
    assert R.col_join(M).rank() == M.rank()


def check_next_small_shape_has_six_scalar_equations():
    # E_1,D_1 have dimension 2; E_0,D_0 have dimension 3.
    d_E = Matrix([[1, 0], [0, 1], [1, 1]])
    d_D = Matrix([[1, 0], [0, 1], [1, 1]])
    # vec(d_D X_1-X_0 d_E)=0: 3*2 scalar equations.
    operator = kronecker_product(eye(2), d_D).row_join(
        -kronecker_product(d_E.T, eye(3)))
    assert operator.rows == 6
    assert operator.cols == 4 + 9

    X_1 = eye(2)
    X_0 = eye(3)
    unknown = Matrix(list(X_1)).col_join(Matrix(list(X_0)))
    # SymPy's list(Matrix) ordering is column-major, matching vec here.
    assert operator * unknown == zeros(6, 1)


if __name__ == "__main__":
    check_small_two_term_obstruction()
    check_cone_null_homotopy_is_the_right_condition()
    check_four_conditions_do_not_imply_macaulay_annihilation()
    check_next_small_shape_has_six_scalar_equations()
    print("endpoint--Macaulay relative Hom: all checks passed")
