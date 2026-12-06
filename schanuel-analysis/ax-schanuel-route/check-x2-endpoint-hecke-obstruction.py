"""Check the exact X(2) endpoints and their j-invariants."""

import sympy as sp


def j_invariant(lam):
    return sp.factor(256 * (1 - lam + lam**2) ** 3 / (lam**2 * (1 - lam) ** 2))


def main() -> None:
    l1, l2 = sp.symbols("lambda_1 lambda_2")
    solutions = sp.solve(
        [sp.Eq(l2 / l1, sp.Rational(1, 2)),
         sp.Eq((1 - l2) / (1 - l1), sp.Rational(3, 4))],
        [l1, l2],
        dict=True,
    )
    assert solutions == [{l1: -1, l2: sp.Rational(-1, 2)}]

    j1 = j_invariant(sp.Integer(-1))
    j2 = j_invariant(sp.Rational(-1, 2))
    assert j1 == 1728
    assert j2 == sp.Rational(21952, 9)
    assert not bool(j2.is_integer)

    print("unique endpoints: lambda_1=-1, lambda_2=-1/2")
    print("j(lambda_1)=", j1)
    print("j(lambda_2)=", j2, "(rational but nonintegral, hence non-CM)")


if __name__ == "__main__":
    main()
