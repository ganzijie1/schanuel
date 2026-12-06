#!/usr/bin/env python3
"""Symbolic checks for the primitive Yoneda transmitter in Note 508."""

import sympy as sp


def main():
    p, mu = sp.symbols("p mu")

    # Directed extension presentation: mu*n=0 and p*e=n.
    directed = sp.Matrix([[mu, -1], [0, p]])
    swap_columns = sp.Matrix([[0, 1], [1, 0]])
    sign_first_row = sp.diag(-1, 1)
    clear_lower = sp.Matrix([[1, 0], [-p, 1]])
    clear_upper = sp.Matrix([[1, mu], [0, 1]])
    assert (
        clear_lower * sign_first_row * directed * swap_columns * clear_upper
        == sp.diag(1, p * mu)
    )

    # The convenient upper-triangular presentation has the same cyclic form.
    transmitter = sp.Matrix([[p, 1], [0, mu]])
    left = sp.Matrix([[1, 0], [mu, -1]])
    right = sp.Matrix([[0, 1], [1, -p]])
    assert left * transmitter * right == sp.diag(1, p * mu)

    split = sp.diag(p, mu)
    assert directed.det() == split.det() == p * mu
    assert set(split) - {0} == {p, mu}  # Fitt_1(split)=(p,mu).
    assert -1 in set(directed)  # Fitt_1(directed)=A for the primitive class.

    prime = 59
    specialized = transmitter.subs({p: prime, mu: prime})
    assert int(specialized.det()) == prime**2
    assert left.subs(mu, prime) * specialized * right.subs(p, prime) == sp.diag(
        1, prime**2
    )

    print("directed Ext presentation and triangular transmitter both reduce to diag(1,p*mu)")
    print("split and primitive extensions have equal Fitt_0 but distinct Fitt_1")
    print("mu=p=59 specializes to the nonsplit 59^2 elementary divisor")


if __name__ == "__main__":
    main()
