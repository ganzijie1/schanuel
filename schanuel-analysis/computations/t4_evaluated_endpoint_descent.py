"""Exact regression test for evaluated descent on a relation endpoint."""

import sympy as sp


def coefficient_vector(poly, variables, monomials):
    expanded = sp.Poly(sp.expand(poly), *variables, domain=sp.ZZ)
    return sp.Matrix([expanded.coeff_monomial(m) for m in monomials])


def main():
    u, v, z, w = sp.symbols("u v z w")
    relation = v - u**2
    point = {u: 2, v: 4}

    c0_monomials = [u**i * v**j for j in range(3) for i in range(5)]
    boundary_multipliers = [1, u, u**2, v, u * v]
    d1 = sp.Matrix.hstack(
        *[
            coefficient_vector(m * relation, (u, v), c0_monomials)
            for m in boundary_multipliers
        ]
    )
    evaluation_c0 = sp.Matrix([[m.subs(point) for m in c0_monomials]])
    assert evaluation_c0 * d1 == sp.zeros(1, d1.cols)

    normal_powers = list(range(9))
    rho = sp.zeros(len(normal_powers), len(c0_monomials))
    for column, monomial in enumerate(c0_monomials):
        normal = sp.Poly(monomial.subs(v, u**2), u, domain=sp.ZZ)
        for row, power in enumerate(normal_powers):
            rho[row, column] = normal.coeff_monomial(u**power)
    evaluation_normal = sp.Matrix([[2**power for power in normal_powers]])
    assert rho * d1 == sp.zeros(rho.rows, d1.cols)
    assert evaluation_c0 == evaluation_normal * rho

    polynomial = 1 + 2 * z + 3 * w + z * w + w**2

    def derivation(poly):
        return sp.diff(poly, z) + w * sp.diff(poly, w)

    jets = []
    current = polynomial
    for k in range(3):
        for m in (0, 1):
            q_mk = sp.expand(current.subs({z: m * u, w: v**m}))
            for multiplier in (sp.Integer(1), u, v):
                column = sp.expand(multiplier * q_mk)
                lhs = column.subs(point)
                rhs = multiplier.subs(point) * current.subs(
                    {z: m * point[u], w: point[v] ** m}
                )
                assert lhs == rhs
                jets.append((m, k, multiplier, column, lhs))
        current = sp.expand(derivation(current))

    assert any(value != 0 for _, _, _, _, value in jets)

    chosen = jets[4][3]
    target_monomials = [u**i for i in range(9)]
    chosen_nf = sp.expand(chosen.subs(v, u**2))
    chosen_vector = coefficient_vector(chosen_nf, (u,), target_monomials)
    phi = sp.Matrix.hstack(chosen_vector, chosen_vector)
    source_syzygy = sp.Matrix([1, -1])
    assert phi * source_syzygy == sp.zeros(phi.rows, 1)
    assert evaluation_normal * phi * source_syzygy == sp.zeros(1, 1)

    print(
        {
            "relation": "V-U^2",
            "relation_boundaries_checked": d1.cols,
            "saturated_normal_rank": rho.rank(),
            "evaluation_factors_through_normal_form": True,
            "orbit_jet_columns_checked": len(jets),
            "retained_endpoint_column_need_not_vanish": True,
            "source_syzygy_killed": True,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
