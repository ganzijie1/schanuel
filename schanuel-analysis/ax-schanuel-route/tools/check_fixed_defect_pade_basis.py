"""Exact checks for the adjacent Padé basis and determinant in Note 837."""

from math import factorial

import sympy as sp


x = sp.symbols("x")


def falling(n: int, k: int) -> sp.Integer:
    return sp.factorial(n) / sp.factorial(n - k)


def pade_pair(u: int, v: int):
    N = u + v
    P = sp.expand(sum(
        falling(u, k) / falling(N, k) * x**k / factorial(k)
        for k in range(u + 1)
    ))
    Q = sp.expand(sum(
        falling(v, k) / falling(N, k) * (-x)**k / factorial(k)
        for k in range(v + 1)
    ))
    return P, Q


def divided_coefficient(u: int, N: int, k: int):
    if k > u:
        return sp.Integer(0)
    return sp.cancel(falling(u, k) / falling(N, k))


def row_functions(u: int, N: int, m: int):
    values = [divided_coefficient(u, N, 1), divided_coefficient(u, N, 2)]
    for r in range(m):
        values.append(sp.cancel(
            -divided_coefficient(u, N, r + 3)
            - 2 * divided_coefficient(u, N, r + 2)
            - divided_coefficient(u, N, r + 1)
            + r * divided_coefficient(u, N, r)
        ))
    return values


def determinant_formula(L: int, m: int):
    N = 2 * L - m - 1
    us = [L - j for j in range(m + 2)]
    leading = [1 / falling(N, 1), 1 / falling(N, 2)]
    leading += [-1 / falling(N, d) for d in range(3, m + 3)]
    vandermonde = sp.prod(
        us[j] - us[i]
        for i in range(m + 2)
        for j in range(i + 1, m + 2)
    )
    return sp.cancel(sp.prod(us) * sp.prod(leading) * vandermonde)


def main() -> None:
    for L in range(3, 10):
        for m in range(min(L - 1, 4)):
            N = 2 * L - m - 1
            us = [L - j for j in range(m + 2)]
            vs = [N - u for u in us]

            basis = [pade_pair(u, v) for u, v in zip(us, vs)]
            for (P, Q), u, v in zip(basis, us, vs):
                # Check the exponential divided-power coefficients directly;
                # this is much faster than expanding exp(x) symbolically.
                p_coefficients = [divided_coefficient(u, N, r) for r in range(N + 2)]
                q_coefficients = [
                    (-1) ** r * divided_coefficient(v, N, r)
                    for r in range(N + 2)
                ]
                remainder_coefficients = [
                    sp.cancel(
                        p_coefficients[r]
                        - sum(
                            sp.binomial(r, k) * q_coefficients[k]
                            for k in range(r + 1)
                        )
                    )
                    for r in range(N + 2)
                ]
                assert all(value == 0 for value in remainder_coefficients[:N + 1])
                expected_divided = (
                    (-1) ** (v + 1)
                    * sp.factorial(u) * sp.factorial(v)
                    / sp.factorial(N)
                )
                assert sp.cancel(remainder_coefficients[N + 1] - expected_divided) == 0

            M = sp.Matrix([
                [row_functions(u, N, m)[row] for u in us]
                for row in range(m + 2)
            ])
            assert sp.cancel(M.det() - determinant_formula(L, m)) == 0

            targets = [
                sp.Matrix([1, 0] + [0] * m),
                sp.Matrix([0, 1] + [0] * m),
            ]
            inputs = []
            D = falling(N, L)
            R = falling(N, m + 2)
            integral_matrix = sp.simplify(R * M)
            assert all(value.is_Integer for value in integral_matrix)
            E = abs(integral_matrix.det())

            for target in targets:
                coefficients = M.inv() * target
                assert all(sp.cancel(E * value).is_Integer for value in coefficients)
                P = sp.expand(sum(c * pair[0] for c, pair in zip(coefficients, basis)))
                Q = sp.expand(sum(c * pair[1] for c, pair in zip(coefficients, basis)))

                defect = sp.expand(
                    -sp.diff(P, x, 3)
                    - 2 * sp.diff(P, x, 2)
                    + (x - 1) * sp.diff(P, x)
                )
                for r in range(m):
                    assert sp.diff(defect, x, r).subs(x, 0) == 0

                a1 = sp.diff(P, x).subs(x, 0)
                a2 = sp.diff(P, x, 2).subs(x, 0)
                inputs.append(sp.Matrix([-(a2 + a1), -a1]))

                for polynomial in (P, Q):
                    divided = [
                        sp.diff(polynomial, x, k).subs(x, 0)
                        for k in range(L + 1)
                    ]
                    assert all(sp.cancel(D * E * value).is_Integer for value in divided)

            assert sp.det(sp.Matrix.hstack(*inputs)) == -1

    print("fixed-defect Pade basis, Vandermonde determinant, and height clearing: passed")


if __name__ == "__main__":
    main()
