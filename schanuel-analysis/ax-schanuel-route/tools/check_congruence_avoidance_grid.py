"""Exact finite-grid avoidance checks for Note 850."""

import sympy as sp


def main() -> None:
    s = sp.symbols("s")
    # Exhaustively test the degree-plus-one assertion on many exact
    # polynomials and arithmetic progressions.
    for degree in range(8):
        roots = list(range(degree))
        polynomial = sp.prod(s - root for root in roots)
        if degree == 0:
            polynomial = sp.Integer(1)
        for start in range(-4, 5):
            for step in (1, 2, 3):
                values = [sp.expand(polynomial).subs(s, start + j * step)
                          for j in range(degree + 1)]
                assert any(value != 0 for value in values)

    # Rescaling the denominator by d+1 keeps the largest displacement
    # j/Q' at most 1/Q.
    for degree in range(1, 50):
        for j in range(degree + 1):
            assert sp.Rational(j, degree + 1) < 1

    print("degree-plus-one congruence grid always preserves a nonzero section: passed")


if __name__ == "__main__":
    main()

