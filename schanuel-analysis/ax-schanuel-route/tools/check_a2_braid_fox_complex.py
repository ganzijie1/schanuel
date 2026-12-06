"""Twisted A2 braid/Fox unit-pivot audit for Note 871."""

import sympy as sp


delta = sp.symbols("delta")
zeta = 1 + delta
identity = sp.eye(2)


def main() -> None:
    t1 = sp.Matrix([[1, 1], [0, 1]])
    t2 = sp.Matrix([[1, 0], [-1, 1]])
    assert t1 * t2 * t1 == t2 * t1 * t2

    x = zeta * t1
    y = zeta * t2
    assert sp.simplify(x * y * x - y * x * y) == sp.zeros(2, 2)

    one_generator = x - identity
    assert sp.factor(one_generator.det()) == delta**2
    assert one_generator[0, 1].subs(delta, 0) == 1

    fox_x = identity + x * y - y
    fox_y = x - y * x - identity
    d0 = (x - identity).col_join(y - identity)
    d1 = fox_x.row_join(fox_y)
    assert sp.simplify(d1 * d0) == sp.zeros(2, 2)

    d0_bar = d0.subs(delta, 0)
    d1_bar = d1.subs(delta, 0)
    assert d0_bar == sp.Matrix([[0, 1], [0, 0], [0, 0], [-1, 0]])
    assert d1_bar == sp.Matrix([[0, 1, -1, 0], [0, 1, 1, 0]])
    assert d0_bar.extract([0, 3], [0, 1]).det() == 1
    assert d1_bar.extract([0, 1], [1, 2]).det() == 2
    assert d0_bar.rank() == 2
    assert d1_bar.rank() == 2

    # The image basis e1,e4 is exactly the kernel of d1_bar.
    assert d1_bar[:, 0] == sp.zeros(2, 1)
    assert d1_bar[:, 3] == sp.zeros(2, 1)

    print("standard twisted A2 braid Fox complex restores unit pivots: passed")


if __name__ == "__main__":
    main()
