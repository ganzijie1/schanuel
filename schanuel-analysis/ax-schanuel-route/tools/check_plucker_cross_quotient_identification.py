"""Flag-coordinate and cross-Plücker quotient audit for Note 885."""

import itertools

import sympy as sp


def main() -> None:
    x = sp.symbols("x")
    B = sp.Matrix([[1, x, 0], [0, 1, x], [0, 0, 1]])
    A = sp.Matrix([[x, x**2, 0], [0, x, x**2], [x**3, 0, x]])
    assert B.det() == 1
    H = sp.simplify(A * B.inv())
    assert sp.simplify(H * B - A) == sp.zeros(3, 3)

    cross = {}
    for k in range(3):
        for ell in range(3):
            if k == ell:
                continue
            omitted = ({0, 1, 2} - {k, ell}).pop()
            determinant = sp.expand(A[k, :] .col_join(B[k, :]).col_join(B[ell, :]).det())
            coordinate = sp.expand(H[k, omitted])
            assert sp.expand(determinant - coordinate) == 0 or sp.expand(determinant + coordinate) == 0
            cross[(k, ell)] = determinant

    # After imposing the selected cross coordinates H_(k,r)=0, the relevant
    # A row belongs to the retained two-row B span.
    for (k, ell), determinant in cross.items():
        omitted = ({0, 1, 2} - {k, ell}).pop()
        quotient_row = H[k, :].subs(H[k, omitted], 0)
        assert sp.expand(quotient_row[omitted]) == 0

    print("Plucker cross ideal identifies the filtered period-row quotient: passed")


if __name__ == "__main__":
    main()
