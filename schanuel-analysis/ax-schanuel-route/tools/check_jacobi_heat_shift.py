"""Finite formal checks for the heat and factorial shifts in Note 790."""

import sympy as sp


def main() -> None:
    q, zeta, z = sp.symbols("q zeta z")
    cutoff = 7
    theta = sum(q ** (m * m) * zeta**m for m in range(-cutoff, cutoff + 1))
    d_q = sp.expand(q * sp.diff(theta, q))
    d_zeta_twice = sp.expand(zeta * sp.diff(zeta * sp.diff(theta, zeta), zeta))
    assert sp.simplify(d_q - d_zeta_twice) == 0

    additive = sp.expand(theta.subs(zeta, sp.exp(z)))
    for order in range(0, 8):
        a_order = sp.diff(additive, z, order).subs(z, 0) / sp.factorial(order)
        a_shift = sp.diff(additive, z, order + 2).subs(z, 0) / sp.factorial(order + 2)
        assert sp.simplify(
            q * sp.diff(a_order, q)
            - (order + 2) * (order + 1) * a_shift
        ) == 0

    print("checked integral multiplicative heat equation and additive Hasse factorial shift")


if __name__ == "__main__":
    main()

