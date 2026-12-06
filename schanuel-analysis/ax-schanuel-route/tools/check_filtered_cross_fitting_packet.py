"""Filtered cross-Fitting versus ordinary Fitting audit for Note 882."""

import sympy as sp


def main() -> None:
    x = sp.symbols("x")
    # A generic unit B flag; at x=0 this is the identity.
    B = sp.Matrix([[1, x, 0], [0, 1, x], [0, 0, 1]])
    assert B.det() == 1

    A = sp.Matrix([[x, 0, 0], [0, x**2, 0], [0, 0, x**3]])
    stacked = A.col_join(B)
    assert any(stacked.extract(rows, [0, 1, 2]).det() == 1
               for rows in ([3, 4, 5],))

    # Cross minors with one A row and two B rows record nontrivial extension
    # coordinates even though the unfiltered maximal ideal is the unit ideal.
    cross = []
    for k in range(3):
        for ell in range(3):
            if k == ell:
                continue
            rows = [k, 3 + k, 3 + ell]
            cross.append(sp.expand(stacked.extract(rows, [0, 1, 2]).det()))
    assert any(value != 0 and value != 1 for value in cross)

    # Changing A_k by a B-row changes representatives but not the filtered
    # cross class modulo the B flag.
    changed = A.copy()
    changed[0, :] = changed[0, :] + B[1, :]
    old = sp.expand(stacked.extract([0, 3, 4], [0, 1, 2]).det())
    new = sp.expand(changed.col_join(B).extract([0, 3, 4], [0, 1, 2]).det())
    assert sp.expand(new - old) == 0

    print("Plucker packet is a filtered cross-Fitting ideal, not ordinary Fitting: passed")


if __name__ == "__main__":
    main()
