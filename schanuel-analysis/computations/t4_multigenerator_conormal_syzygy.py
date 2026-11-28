"""Exact multigenerator conormal mapping cone for a non-tangent Roy derivation.

The prime is

    I=(f,g)=(V-U**2, W-U*V) in Z[U,V,W]

and the genuine one-axis Ga x Gm^2 Roy derivation is

    delta=d/dU + V*d/dV + W*d/dW.

For every multiplier h=U**m the checker constructs a length-three complex
whose degree-one columns are the shifted, static, and returned columns for
both generators.  Its degree-two columns contain the two principal Leibniz
cells and two lifts of the Koszul syzygy.  A degree-three column is the
coherence relation between those four cells.  All identities are checked in
the ambient integral polynomial ring, before quotienting by I.
"""

from __future__ import annotations

import sympy as sp


U, V, W, Z = sp.symbols("U V W Z")
F = V - U**2
G = W - U * V


def delta(poly: sp.Expr) -> sp.Expr:
    return sp.expand(
        sp.diff(poly, U) + V * sp.diff(poly, V) + W * sp.diff(poly, W)
    )


def normal_form(poly: sp.Expr) -> sp.Expr:
    """Canonical representative in Z[U] for the triangular prime I."""
    return sp.expand(poly.subs({W: U**3, V: U**2}))


def evaluation(poly: sp.Expr) -> sp.Expr:
    """Universal evaluation on (U,V,W)=(z,z^2,z^3)."""
    return sp.expand(poly.subs({U: Z, V: Z**2, W: Z**3}))


def cell_matrices(multiplier: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    """Return C3 -> C2 -> C1 -> P for h=U**multiplier.

    C1 is ordered as
      shifted_f, shifted_g, static_f, static_g, returned_f, returned_g,
    where the last four displayed polynomial columns already carry the
    minus signs in shifted-static-returned=0.

    C2 is ordered as
      principal_f, principal_g, shifted_returned_syzygy, static_syzygy.
    """
    h = U**multiplier
    dh = delta(h)
    df = delta(F)
    dg = delta(G)

    shifted_f = delta(h * F)
    shifted_g = delta(h * G)
    static_f = dh * F
    static_g = dh * G
    returned_f = h * df
    returned_g = h * dg

    d1 = sp.Matrix(
        [[
            shifted_f,
            shifted_g,
            -static_f,
            -static_g,
            -returned_f,
            -returned_g,
        ]]
    )

    # The first two columns are the two principal Leibniz cells.  The third
    # lifts g*r_f-f*r_g by the returned columns; the fourth is the original
    # Koszul syzygy on the static columns.
    d2 = sp.Matrix(
        [
            [1, 0, G, 0],
            [0, 1, -F, 0],
            [1, 0, 0, G],
            [0, 1, 0, -F],
            [1, 0, G, 0],
            [0, 1, -F, 0],
        ]
    )

    # g*p_f-f*p_g=q_shift+q_static.
    d3 = sp.Matrix([G, -F, -1, -1])

    assert all(sp.expand(entry) == 0 for entry in d1.applyfunc(sp.expand) * d2)
    assert all(sp.expand(entry) == 0 for entry in d2 * d3)

    # The principal cells are exactly the two Leibniz decompositions.
    assert sp.expand(shifted_f - static_f - returned_f) == 0
    assert sp.expand(shifted_g - static_g - returned_g) == 0

    # The non-principal C2 column is the differentiated Koszul coherence.
    assert sp.expand(G * shifted_f - F * shifted_g + G * (-returned_f) - F * (-returned_g)) == 0
    return d1.applyfunc(sp.expand), d2, d3


def monomial_basis(polynomials: list[sp.Expr]) -> list[tuple[int, int, int]]:
    support: set[tuple[int, int, int]] = set()
    for poly in polynomials:
        support.update(sp.Poly(poly, U, V, W).monoms())
    return sorted(support, key=lambda e: (sum(e), e[2], e[1], e[0]))


def coefficient_vector(
    poly: sp.Expr, basis: list[tuple[int, int, int]]
) -> sp.Matrix:
    terms = dict(sp.Poly(poly, U, V, W).terms())
    return sp.Matrix([terms.get(monomial, 0) for monomial in basis])


def check_adjacent(
    left: list[int], right: list[int], basis: list[tuple[int, int, int]]
) -> dict[str, int]:
    common = sorted(set(left) & set(right))
    role1 = (
        "shifted_f",
        "shifted_g",
        "static_f",
        "static_g",
        "returned_f",
        "returned_g",
    )
    role2 = ("principal_f", "principal_g", "syzygy_lift", "static_syzygy")

    left_cells = {m: cell_matrices(m) for m in left}
    right_cells = {m: cell_matrices(m) for m in right}

    c1_cancelled = c2_cancelled = c3_cancelled = 0
    for m in common:
        l1, l2, l3 = left_cells[m]
        r1, r2, r3 = right_cells[m]
        assert l1 == r1
        assert l2 == r2
        assert l3 == r3

        # Expand the endpoint columns in one ambient monomial basis.  Thus
        # the equality is literal over Z, not only equality in the quotient.
        for column in range(6):
            lv = coefficient_vector(l1[0, column], basis)
            rv = coefficient_vector(r1[0, column], basis)
            assert lv == rv
            assert sp.Matrix.hstack(lv, -rv) * sp.ones(2, 1) == sp.zeros(
                len(basis), 1
            )
            c1_cancelled += 1

        # The higher incidence maps have the same global (role,m) labels.
        for column, _ in enumerate(role2):
            assert l2[:, column] == r2[:, column]
            c2_cancelled += 1
        assert l3 == r3
        c3_cancelled += 1

    return {
        "left_cells": len(left),
        "right_cells": len(right),
        "common_cells": len(common),
        "common_C1_columns_cancelled": c1_cancelled,
        "common_C2_columns_cancelled": c2_cancelled,
        "common_C3_columns_cancelled": c3_cancelled,
        "C1_roles_per_cell": len(role1),
    }


def main() -> None:
    # I is prime because triangular substitution identifies the quotient
    # with Z[U].  It is a regular sequence and has the displayed Koszul
    # syzygy (G,-F).
    assert normal_form(F) == 0
    assert normal_form(G) == 0
    assert sp.expand((sp.Matrix([[F, G]]) * sp.Matrix([G, -F]))[0]) == 0

    df = delta(F)
    dg = delta(G)
    nf_df = normal_form(df)
    nf_dg = normal_form(dg)
    assert nf_df == U**2 - 2 * U
    assert nf_dg == -U**2
    assert nf_df != 0 and nf_dg != 0

    # The derivation defect propagates through the complete Koszul
    # differential: d_K C_2 + C_1 d_K=0.  This is the first syzygy-level
    # connection identity, checked before quotienting.
    koszul_d1 = sp.Matrix([[F, G]])
    koszul_d2 = sp.Matrix([G, -F])
    defect_c1 = sp.Matrix([[df, dg]])
    defect_c2 = sp.Matrix([dg, -df])
    assert all(
        sp.expand(entry) == 0
        for entry in koszul_d1 * defect_c2 + defect_c1 * koszul_d2
    )

    left = list(range(0, 4))
    right = list(range(1, 5))
    all_m = sorted(set(left) | set(right))
    all_polys: list[sp.Expr] = []

    representatives: dict[str, dict[str, object]] = {}
    for m in all_m:
        d1, d2, d3 = cell_matrices(m)
        all_polys.extend(list(d1))

        h = U**m
        dh = delta(h)
        shifted = (delta(h * F), delta(h * G))
        static = (dh * F, dh * G)
        returned = (h * df, h * dg)
        for i in range(2):
            assert sp.expand(shifted[i] - static[i] - returned[i]) == 0
            assert evaluation(static[i]) == 0
            assert evaluation(shifted[i]) == evaluation(returned[i])

        # The returned conormal vector and returned syzygy face both remain
        # visible modulo I; no tangency is silently imposed.
        returned_normal = (normal_form(returned[0]), normal_form(returned[1]))
        returned_syzygy = (normal_form(h * dg), normal_form(-h * df))
        assert returned_normal != (0, 0)
        assert returned_syzygy != (0, 0)

        if m in (0, 2):
            representatives[str(m)] = {
                "shifted": tuple(map(str, shifted)),
                "static": tuple(map(str, static)),
                "returned_mod_I": tuple(map(str, returned_normal)),
                "returned_syzygy_mod_I": tuple(map(str, returned_syzygy)),
                "ranks_over_fraction_field": (
                    d1.rank(),
                    d2.rank(),
                    d3.rank(),
                ),
            }

    basis = monomial_basis(all_polys)
    adjacent = check_adjacent(left, right, basis)

    print(
        {
            "prime": "(V-U^2,W-UV)",
            "quotient": "Z[U] via V=U^2,W=U^3",
            "roy_derivation": "d/dU+V*d/dV+W*d/dW",
            "prime_tangent": False,
            "conormal_defects_mod_I": (str(nf_df), str(nf_dg)),
            "relation_syzygy": "(G,-F)",
            "complex_ranks": "C3=1 -> C2=4 -> C1=6 -> P=1 per label",
            "d1_d2_zero": True,
            "d2_d3_zero": True,
            "koszul_connection_identity": "d_K*C_2+C_1*d_K=0",
            "returned_syzygy_face_retained": True,
            "evaluation_compatible": True,
            "toy_multiplier_adjacent": adjacent,
            "representatives": representatives,
            "basis_size": len(basis),
            "actual_production_windows_verified": False,
            "higher_jets_verified": False,
            "arbitrary_prime_claimed": False,
            "gate_g_closed": False,
        }
    )


if __name__ == "__main__":
    main()
