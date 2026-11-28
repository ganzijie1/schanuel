"""Exact Smith/saturation audit for the central T2--T4 evaluation lattice."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def translation_jet(A, color):
    return sp.Matrix(
        A + 1,
        A + 1,
        lambda r, k: sp.binomial(k, r) * color ** (k - r) if r <= k else 0,
    )


def central_evaluation(A, B):
    return sp.Matrix(
        (A + 1) * (B + 1),
        (A + 1) * (B + 1),
        lambda row, column: (
            sp.binomial(column % (A + 1), row % (A + 1))
            * (row // (A + 1))
            ** ((column % (A + 1)) - (row % (A + 1)))
            * 2
            ** (
                (row // (A + 1))
                * (column // (A + 1))
            )
            if row % (A + 1) <= column % (A + 1)
            else 0
        ),
    )


def geometric_vandermonde(B):
    return sp.Matrix([[2 ** (j * m) for m in range(B + 1)] for j in range(B + 1)])


def newton_change(B):
    variable = sp.symbols("X")
    columns = []
    polynomial = sp.Poly(1, variable)
    for k in range(B + 1):
        columns.append(
            [polynomial.nth(degree) for degree in range(B + 1)]
        )
        polynomial *= sp.Poly(variable - 2**k, variable)
    return sp.Matrix.hstack(*[sp.Matrix(column) for column in columns])


def invariant(B, k):
    return 2 ** (k * (k - 1) // 2) * sp.prod(2**h - 1 for h in range(1, k + 1))


def exact_factorization(A, B):
    evaluation = central_evaluation(A, B)
    vandermonde = geometric_vandermonde(B)
    translations = sp.diag(*[translation_jet(A, j) for j in range(B + 1)])
    identity = sp.eye(A + 1)
    assert translations.inv() * evaluation == sp.kronecker_product(vandermonde, identity)

    newton = newton_change(B)
    diagonal = sp.diag(*[invariant(B, k) for k in range(B + 1)])
    gaussian_pascal = vandermonde * newton * diagonal.inv()
    assert all(value.q == 1 for value in gaussian_pascal)
    assert gaussian_pascal.det() == 1
    assert all(value.q == 1 for value in gaussian_pascal.inv())
    assert gaussian_pascal * diagonal == vandermonde * newton

    left = sp.kronecker_product(gaussian_pascal.inv(), identity) * translations.inv()
    right = sp.kronecker_product(newton, identity)
    smith_diagonal = sp.kronecker_product(diagonal, identity)
    assert left.det() in (1, -1)
    assert right.det() in (1, -1)
    assert left * evaluation * right == smith_diagonal
    return evaluation, smith_diagonal


def main():
    for A in range(4):
        for B in range(6):
            _, diagonal = exact_factorization(A, B)
            expected = sorted(
                invariant(B, k)
                for k in range(B + 1)
                for _ in range(A + 1)
            )
            assert [diagonal[i, i] for i in range(diagonal.rows)] == expected

    for B in range(9):
        vandermonde = geometric_vandermonde(B)
        smith = smith_normal_form(vandermonde, domain=ZZ)
        assert [abs(smith[i, i]) for i in range(B + 1)] == [
            invariant(B, k) for k in range(B + 1)
        ]

    A, B = 3, 7
    evaluation, diagonal = exact_factorization(A, B)
    exponent = invariant(B, B)
    assert all(exponent % diagonal[i, i] == 0 for i in range(diagonal.rows))
    assert 2 ** (B * (B - 1)) <= exponent < 2 ** (B * B)

    # Exact finite examples of the inverse geometric interpolation norm.
    inverse_infinity = []
    for bound in range(1, 10):
        inverse = geometric_vandermonde(bound).inv()
        inverse_infinity.append(
            max(sum(abs(value) for value in inverse.row(i)) for i in range(bound + 1))
        )
    assert all(value < sp.E**7 for value in inverse_infinity)

    print(
        {
            "smith_formula": "d_k repeated A+1 times",
            "d_k": "2^(k(k-1)/2) prod_(h=1)^k (2^h-1)",
            "saturation_exponent_B7": exponent,
            "log2_exponent_interval": (B * (B - 1), B * B),
            "minimal_target_saturation": "full ordinary-jet lattice",
            "intrinsic_minimum_source_norm_change": 0,
            "bounded_factorization_checks": {"A_max": 3, "B_max": 5},
            "independent_snf_checks_B_max": 8,
        }
    )


if __name__ == "__main__":
    main()
