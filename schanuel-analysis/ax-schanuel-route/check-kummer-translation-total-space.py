"""Check tangency of Kummer translation to the universal product family."""

import sympy as sp


def main() -> None:
    x, y, q, z, qdot = sp.symbols("X Y Q Z Qdot")
    p = x * y - q

    # V(X)=Z, V(Y)=0, V(Q)=Qdot.
    vp = sp.expand(z * sp.diff(p, x) + qdot * sp.diff(p, q))
    assert vp == z * y - qdot
    assert sp.expand(vp.subs(qdot, z * y)) == 0
    assert sp.expand(vp.subs(qdot, 0)) == z * y

    print("V(XY-Q) = ZY-Qdot")
    print("Tangency forces Qdot=ZY; fixing Q leaves the decisive boundary ZY.")


if __name__ == "__main__":
    main()
