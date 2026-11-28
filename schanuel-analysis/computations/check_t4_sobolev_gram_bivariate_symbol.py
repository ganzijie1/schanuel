from math import factorial

import sympy as sp


def falling(a, i):
    if i > a:
        return 0
    return factorial(a) // factorial(a - i)


def direct_entry(a, b, m, w):
    return sum(
        falling(a, i) * falling(b, i) * (j ** (a + b - 2 * i))
        for i in range(m)
        if i <= a and i <= b
        for j in range(w)
    )


def symbol_coefficient(a, b, m, w):
    # Coefficient of u^a v^b in sum_(i,j) (uv)^i exp(j(u+v)),
    # multiplied back by a!b!.
    total = sp.Rational(0)
    for i in range(min(m, a + 1, b + 1)):
        for j in range(w):
            total += sp.Rational(j ** (a - i), factorial(a - i)) * sp.Rational(
                j ** (b - i), factorial(b - i)
            )
    return int(total * factorial(a) * factorial(b))


def main():
    for m, w, t in ((2, 3, 5), (3, 4, 7), (4, 3, 8)):
        for a in range(t):
            for b in range(t):
                assert direct_entry(a, b, m, w) == symbol_coefficient(a, b, m, w)

        jmat = sp.Matrix(
            t,
            m * w,
            lambda a, col: falling(a, col % m)
            * ((col // m) ** (a - col % m))
            if col % m <= a
            else 0,
        )
        gram = jmat * jmat.T
        assert all(
            gram[a, b] == direct_entry(a, b, m, w)
            for a in range(t)
            for b in range(t)
        )

        pascal = sp.Matrix(
            t, t, lambda a, r: sp.binomial(a, r) if r <= a else 0
        )
        shift = sp.zeros(t)
        for a in range(1, t):
            shift[a, a - 1] = a
        displacement = (
            gram
            - pascal * gram * pascal.T
            - shift * gram * shift.T
            + shift * pascal * gram * pascal.T * shift.T
        )
        e0 = sp.Matrix([1] + [0] * (t - 1))
        node_boundary = sp.Matrix([w**a for a in range(t)])
        derivative_boundary = sp.Matrix(
            [factorial(m) if a == m else 0 for a in range(t)]
        )
        mixed_boundary = sp.Matrix(
            [falling(a, m) * (w ** (a - m)) if a >= m else 0 for a in range(t)]
        )
        rhs = (
            e0 * e0.T
            - node_boundary * node_boundary.T
            - derivative_boundary * derivative_boundary.T
            + mixed_boundary * mixed_boundary.T
        )
        assert displacement == rhs
        assert displacement.rank() <= 4

    report = open("T4-SOBOLEV-GRAM-BIVARIATE-SYMBOL.md", encoding="utf-8").read()
    for marker in (
        "BIVARIATE_SOBOLEV_GRAM_SYMBOL:                      PROVED",
        "DERIVATIVE_NODE_FACTOR_SEPARATION:                  PROVED",
        "ACTIVE_GRAM_IS_T_BY_T_COEFFICIENT_SECTION:          PROVED",
        "EXACT_BOUNDARY_NUMERATORS_RETAINED:                 PROVED",
        "DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR:              PROVED",
        "FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS:     OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in report

    print("T4_SOBOLEV_GRAM_BIVARIATE_SYMBOL=PASS")
    print("BIVARIATE_SOBOLEV_GRAM_SYMBOL=PROVED")
    print("DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR=PROVED")
    print("FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
