"""Matrix-factorization and unit-pivot dichotomy for Note 866."""

import sympy as sp


a, mu, s = sp.symbols("a mu s")


def main() -> None:
    defining_equation = s**2 - a * mu
    matrix = sp.Matrix([[s, a], [mu, s]])
    partner = sp.Matrix([[s, -a], [-mu, s]])
    assert matrix * partner == defining_equation * sp.eye(2)
    assert partner * matrix == defining_equation * sp.eye(2)

    restricted = matrix.subs(s, 0)
    column_swap = sp.Matrix([[0, 1], [1, 0]])
    assert restricted * column_swap == sp.diag(a, mu)

    unit_matrix = sp.Matrix([[a, 1], [s**2, mu]])
    assert sp.factor(unit_matrix.det()) == a * mu - s**2

    # Explicit elimination of the unit pivot: swap columns, then clear.
    swapped = unit_matrix * column_swap
    clear_left = sp.Matrix([[1, 0], [-mu, 1]])
    cleared = clear_left * swapped
    clear_right = sp.Matrix([[1, -a], [0, 1]])
    diagonal = sp.simplify(cleared * clear_right)
    assert diagonal == sp.diag(1, s**2 - a * mu)

    print("mixed A1 node separates MCM and primitive Yoneda data: passed")


if __name__ == "__main__":
    main()
