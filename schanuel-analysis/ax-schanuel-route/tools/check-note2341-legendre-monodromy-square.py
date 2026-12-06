"""Exact symbolic check of the two-direction Legendre monodromy square."""

import sympy as sp


def main():
    x, y, c = sp.symbols("eta_3 eta_2 c")
    # Basis in one factor is (A,H), with columns equal to images.
    m3 = sp.Matrix([[-1, -2 * x], [0, 1]])
    m2 = sp.Matrix([[-1, -2 * y], [0, 1]])
    assert m3 * m3 == sp.eye(2)
    assert m2 * m2 == sp.eye(2)

    left = sp.kronecker_product(m3, sp.eye(2))
    right = sp.kronecker_product(sp.eye(2), m2)
    assert left * right == right * left

    # Tensor basis: AA, AH, HA, HH.
    hh = sp.Matrix([0, 0, 0, 1])
    v00 = hh
    v10 = left * hh
    v01 = right * hh
    v11 = left * right * hh
    mixed = sp.simplify(v11 - v10 - v01 + v00)
    assert mixed == sp.Matrix([4 * x * y, 0, 0, 0])
    assert mixed.subs(4 * x * y, c) == sp.Matrix([c, 0, 0, 0])

    # The individual edges retain one period each.
    assert v10 - v00 == sp.Matrix([0, -2 * x, 0, 0])
    assert v01 - v00 == sp.Matrix([0, 0, -2 * y, 0])

    print("M3 =", m3.tolist())
    print("M2 =", m2.tolist())
    print("four corners:")
    for name, value in (("00", v00), ("10", v10), ("01", v01), ("11", v11)):
        print(name, list(value))
    print("mixed boundary =", list(mixed), "= (log(2)log(3))*AA")
    print("PASS: two irrational edge amplitudes close to one rational mixed square")


if __name__ == "__main__":
    main()
