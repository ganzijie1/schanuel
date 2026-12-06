"""Symbolically check gauge invariance for a Kummer filtered-phi extension."""

import sympy as sp


def main() -> None:
    lam, x, y, a = sp.symbols("lambda x y a")

    # e0' = e0 + a*d, with phi(e0)=e0+y*d and phi(d)=lambda*d.
    x_prime = x - a
    y_prime = y - (1 - lam) * a
    regulator = y - (1 - lam) * x
    regulator_prime = sp.expand(y_prime - (1 - lam) * x_prime)
    assert sp.simplify(regulator_prime - regulator) == 0

    # Since 1-lambda is invertible, this gauge kills the Frobenius offset.
    kill_y = sp.simplify(y_prime.subs(a, y / (1 - lam)))
    assert kill_y == 0

    # The opposite gauge puts the whole class into the Frobenius offset.
    kill_x = sp.simplify(x_prime.subs(a, x))
    assert kill_x == 0
    assert sp.simplify(y_prime.subs(a, x) - regulator) == 0

    # The full Frobenius determinants for two extensions and their tensor
    # product depend only on the Tate eigenvalue, not on extension offsets.
    y2, y3 = sp.symbols("y2 y3")
    m2 = sp.Matrix([[1, 0], [y2, lam]])
    m3 = sp.Matrix([[1, 0], [y3, lam]])
    assert sp.factor(m2.det()) == lam
    assert sp.factor(m3.det()) == lam
    assert sp.factor(sp.kronecker_product(m2, m3).det()) == lam**4

    print("Gauge invariant:", regulator)
    print("Gauge a=y/(1-lambda) kills the Frobenius offset.")
    print("det(phi_E2 tensor phi_E3) = lambda^4 (extension-independent).")


if __name__ == "__main__":
    main()
