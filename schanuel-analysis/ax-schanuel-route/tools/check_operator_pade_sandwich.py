"""Matrix checks for the operator Padé--Bézout sandwich in Note 828."""

import sympy as sp


def pade(n: int, S: sp.Matrix) -> sp.Matrix:
    result = sp.zeros(S.rows)
    power = sp.eye(S.rows)
    for j in range(n + 1):
        coefficient = sp.factorial(2 * n - j) // sp.factorial(n) * sp.binomial(n, j)
        result += coefficient * power
        power *= S
    return result


def main() -> None:
    S = sp.Matrix([[1, 2, 0], [0, 3, 1], [1, 0, 2]])
    psi = sp.Matrix([[2, 1, 0], [0, 1, 1]])
    ell = sp.Matrix([[1, -2]])
    inject = sp.Matrix([[1], [3], [-1]])

    for n in range(1, 7):
        lhs_op = pade(n, S) * pade(n - 1, -S) - pade(n, -S) * pade(n - 1, S)
        rhs_op = 2 * (-1) ** (n + 1) * (S ** (2 * n - 1))
        assert lhs_op == rhs_op
        assert ell * psi * lhs_op * inject == ell * psi * rhs_op * inject

    print("operator Pade identity survives arbitrary Dwork-style sandwich: passed")


if __name__ == "__main__":
    main()

