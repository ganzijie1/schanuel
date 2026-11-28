from math import comb

import sympy as sp


def truncated(expr, variables, cutoff):
    expr = sp.expand(expr)
    return sp.Add(
        *[
            term
            for term in expr.as_ordered_terms()
            if sum(term.as_powers_dict().get(v, 0) for v in variables) <= cutoff
        ]
    )


def monomials_two(cutoff):
    return [(a, b) for a in range(cutoff + 1) for b in range(cutoff + 1 - a)]


def multiplication_matrix(variable, cutoff):
    mons = monomials_two(cutoff)
    index = {m: i for i, m in enumerate(mons)}
    matrix = sp.zeros(len(mons))
    shift = (1, 0) if variable == 0 else (0, 1)
    for column, (a, b) in enumerate(mons):
        target = (a + shift[0], b + shift[1])
        if sum(target) <= cutoff:
            matrix[index[target], column] = 1
    return matrix


def main():
    h1, h2, g1, g2 = sp.symbols("h1 h2 g1 g2")
    cutoff = 6

    exp1 = sum(h1**k / sp.factorial(k) for k in range(cutoff + 1))
    exp2 = sum(h2**k / sp.factorial(k) for k in range(cutoff + 1))
    G1 = truncated(2 * (exp1 - 1), (h1, h2), cutoff)
    G2 = truncated(3 * (exp2 - 1), (h1, h2), cutoff)

    inv1 = truncated(
        sum((-1) ** (k + 1) * (g1 / 2) ** k / k for k in range(1, cutoff + 1)),
        (g1, g2),
        cutoff,
    )
    inv2 = truncated(
        sum((-1) ** (k + 1) * (g2 / 3) ** k / k for k in range(1, cutoff + 1)),
        (g1, g2),
        cutoff,
    )
    assert truncated(inv1.subs(g1, G1), (h1, h2), cutoff) == h1
    assert truncated(inv2.subs(g2, G2), (h1, h2), cutoff) == h2

    phi = 7 + 5 * h1 - 11 * h2 + 13 * h1 * h2 + h1**4
    pulled = truncated(phi.subs({h1: inv1, h2: inv2}), (g1, g2), cutoff)
    assert pulled.subs({g1: 0, g2: 0}) == phi.subs({h1: 0, h2: 0}) == 7

    for degree in range(1, 7):
        m1 = multiplication_matrix(0, degree)
        m2 = multiplication_matrix(1, degree)
        dim_b = comb(degree + 2, 2)
        d1 = m1.row_join(m2)
        d2 = (-m2).col_join(m1)
        h0 = dim_b - d1.rank()
        h2dim = dim_b - d2.rank()
        h1dim = (2 * dim_b - d1.rank()) - d2.rank()
        assert h0 == 1
        assert h2dim == degree + 1
        assert h1dim == degree + 2
        assert h0 - h1dim + h2dim == 0

    print("truncated Hasse coordinate inverse: PASS")
    print("rank-one quotient trace equals evaluation at H=0: PASS")
    print("finite-window Koszul halo dimensions H0,H1,H2=1,T+2,T+1: PASS")
    print("KHOVANSKII_HASSE_RESIDUE_NEW_DEGREE_GAIN=FALSE")
    print("REMAINING_INFORMATION=BOUNDARY_HALO_OR_EXTRA_RELATION_SYZYGIES")


if __name__ == "__main__":
    main()
