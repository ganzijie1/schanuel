"""Check that power-map propagation only gives weighted Euler stability."""

import sympy as sp


def deriv(poly, weights, variables):
    return sp.expand(
        sum(w * v * sp.diff(poly, v) for w, v in zip(weights, variables))
    )


def main() -> None:
    x, y, q = sp.symbols("X Y Q")
    relation = x * y - q

    # Scale the first logarithm and its algebraic product value.
    e1 = deriv(relation, (1, 0, 1), (x, y, q))
    assert sp.expand(e1 - relation) == 0

    # Scale both logarithms and give the product value weight two.
    e12 = deriv(relation, (1, 1, 2), (x, y, q))
    assert sp.expand(e12 - 2 * relation) == 0

    # Translation is different: it lowers degree and would be decisive.
    z = sp.symbols("Z")
    translation = sp.expand(z * sp.diff(relation, x))
    assert translation == z * y

    print("E_(1,0,1)(XY-Q) = XY-Q")
    print("E_(1,1,2)(XY-Q) = 2(XY-Q)")
    print("Z*d/dX(XY-Q) = ZY")


if __name__ == "__main__":
    main()
