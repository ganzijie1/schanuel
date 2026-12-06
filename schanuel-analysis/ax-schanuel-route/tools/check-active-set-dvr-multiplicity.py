"""Exact checks for Note 1707's active-set DVR multiplicity theorem."""

from __future__ import annotations

import sympy as sp


THETA = sp.symbols('Theta')


def valuation_at_zero(expression):
    poly = sp.Poly(sp.expand(expression), THETA, extension=True)
    if poly.is_zero:
        return sp.oo
    return min(monomial[0] for monomial, coefficient in poly.terms()
               if coefficient != 0)


def bordered(base, column, row, corner):
    return base.row_join(column).col_join(
        row.row_join(sp.Matrix([[corner]]))
    ).det()


def check_saturated_row_example():
    # The chosen 2x2 chart has determinant Theta, but the whole old matrix
    # has full row rank modulo Theta.  The augmented row increases rank, and
    # the outside border is a unit, as the theorem predicts.
    C = sp.Matrix([
        [THETA, 0, 1],
        [0, 1, 0],
    ])
    v = sp.Matrix([[1, 0, 0]])
    base = C[:, :2]
    determinant = base.det()
    border = bordered(base, C[:, 2], v[:, :2], v[0, 2])
    assert valuation_at_zero(determinant) == 1
    assert valuation_at_zero(border) == 0
    assert C.subs(THETA, 0).rank() == 2
    assert C.col_join(v).subs(THETA, 0).rank() == 3


def check_casoratian_leading_coefficient():
    z, b = sp.symbols('z b')
    polynomials = [z**2 + 1, 3*z + 2, sp.Integer(5)]
    active = [0, 2, 4]
    matrix = sp.Matrix([
        [b**(k*n) * polynomial.subs(z, z + k)
         for n, polynomial in zip(active, polynomials)]
        for k in range(3)
    ])
    casoratian = sp.Poly(sp.expand(matrix.det()), z)
    predicted = (1 * 3 * 5) * sp.prod(
        b**active[j] - b**active[i]
        for i in range(3) for j in range(i + 1, 3)
    )
    assert sp.factor(casoratian.LC() - predicted) == 0
    assert casoratian.degree() <= sum(sp.degree(p, z) for p in polynomials)


def check_exterior_incidence_sign():
    # Verify the explicit sign convention in (2.3) through rank four.
    import itertools
    import random

    for rank in range(1, 5):
        width = rank + 4
        random.seed(100 + rank)
        old = sp.Matrix([
            [random.randint(-4, 5) for _ in range(width)]
            for _ in range(rank)
        ])
        appended = sp.Matrix([[random.randint(-4, 5)
                               for _ in range(width)]])
        augmented = old.col_join(appended)

        def minor(matrix, indices):
            return matrix[:, list(indices)].det()

        pairs = itertools.product(
            itertools.combinations(range(width), rank),
            itertools.combinations(range(width), rank + 1),
        )
        for number, (base, carrier) in enumerate(pairs):
            if number >= 40:
                break
            lhs = minor(old, base) * minor(augmented, carrier)
            rhs = 0
            for edge in carrier:
                if edge in base:
                    continue
                exponent = (rank
                            + sum(c < edge for c in carrier)
                            + sum(b > edge for b in base))
                augmented_indices = tuple(sorted(base + (edge,)))
                old_indices = tuple(c for c in carrier if c != edge)
                rhs += ((-1) ** exponent
                        * minor(augmented, augmented_indices)
                        * minor(old, old_indices))
            assert sp.expand(lhs - rhs) == 0


def actual_grid_packet(r=3):
    alpha = sp.sqrt(17)  # irrational and larger than r
    b = sp.Integer(2)
    columns = [(i, j) for j in range(r) for i in range(r)]

    def beta(column):
        i, j = column
        return i + j * alpha

    def entry(node, order, column):
        i, j = column
        return sp.expand(beta(column)**order * b**(i * node)
                         * THETA**(j * node))

    # q0=1, q1=r.  Since alpha>r, these are the lowest r+1 frequencies.
    base_columns = [(i, 0) for i in range(r)] + [(0, 1)]
    assert sorted(columns, key=lambda c: float(beta(c)))[:r + 1] == base_columns
    extras = [column for column in columns if column not in base_columns]
    old_rows = [(0, 0)] + [(1, order) for order in range(r)]
    matrix = sp.Matrix([
        [entry(node, order, column) for column in columns]
        for node, order in old_rows
    ])
    indices = [columns.index(column) for column in base_columns]
    base = matrix[:, indices]
    determinant = sp.expand(base.det())
    edge = sp.Matrix([[entry(1, r, column) for column in columns]])
    borders = []
    for column in extras:
        e = columns.index(column)
        borders.append(sp.expand(bordered(
            base, matrix[:, e], edge[:, indices], edge[0, e]
        )))
    return determinant, borders


def check_actual_zero_counterexample():
    determinant, borders = actual_grid_packet()
    assert valuation_at_zero(determinant) == 0
    assert all(valuation_at_zero(value) >= 1 for value in borders)
    assert any(value != 0 for value in borders)


def check_short_submodule_need_not_preserve_unit_ideal():
    # Full fundamental residual row G generates the unit ideal, while a
    # nonsaturated free-coordinate transition U sends it to the ideal (Theta).
    G = sp.Matrix([[1, 0]])
    U = sp.diag(THETA, 1)
    short_residuals = G * U
    assert short_residuals == sp.Matrix([[THETA, 0]])
    assert sp.gcd(sp.Poly(G[0, 0], THETA),
                  sp.Poly(G[0, 1], THETA)).degree() == 0
    short_gcd = sp.gcd(sp.Poly(short_residuals[0, 0], THETA),
                       sp.Poly(short_residuals[0, 1], THETA)).monic()
    assert short_gcd.as_expr() == THETA


if __name__ == '__main__':
    check_saturated_row_example()
    check_casoratian_leading_coefficient()
    check_exterior_incidence_sign()
    check_actual_zero_counterexample()
    check_short_submodule_need_not_preserve_unit_ideal()
    print('Note 1707 checks passed: DVR lift away from zero, sharp zero exception.')
