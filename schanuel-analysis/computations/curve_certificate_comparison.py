"""Compare certificate quotient lattices with and without a model curve."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from structured_curve_bezout_experiment import (
    U, V, W, Z, integer_system, invariant_derivative, jet_family,
)


BASE = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W


def ambient_system(k_values):
    derivatives = [BASE]
    for _ in range(max(k_values)):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    generators = [
        sp.Poly(derivatives[k].subs({Z: m * U + V, W: 3 * 2**m}), U, V)
        for m in (0, 1) for k in k_values
    ]
    columns = []
    monomials = set()
    for generator in generators:
        for multiplier in (1, V):
            product = sp.Poly(generator.as_expr() * multiplier, U, V)
            data = {monomial: int(coefficient) for monomial, coefficient in product.terms()}
            columns.append(data)
            monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    constant_row = ordered.index((0, 0))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    return matrix, constant_row


def independent_row_basis(matrix):
    chosen = []
    rank = 0
    for index in range(matrix.rows):
        candidate = matrix[chosen + [index], :]
        candidate_rank = candidate.rank()
        if candidate_rank > rank:
            chosen.append(index)
            rank = candidate_rank
    return matrix[chosen, :]


def determinantal_divisor(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    divisor = 1
    for index in range(matrix.rows):
        divisor *= abs(int(normal[index, index]))
    return divisor


def quotient_data(matrix, constant_row):
    nonconstant = matrix[[i for i in range(matrix.rows) if i != constant_row], :]
    nonconstant = independent_row_basis(nonconstant)
    full = nonconstant.col_join(matrix[constant_row, :])
    if full.rank() != nonconstant.rows + 1:
        return None
    delta_b = determinantal_divisor(nonconstant)
    delta_a = determinantal_divisor(full)
    gram_b = int((nonconstant * nonconstant.T).det())
    gram_a = int((full * full.T).det())
    covolume_squared = sp.Rational(delta_a**2 * gram_b, delta_b**2 * gram_a)
    return {
        "shape": matrix.shape,
        "ranks": (nonconstant.rows, full.rows),
        "constant_index": delta_a // delta_b,
        "covolume_squared": covolume_squared,
        "covolume": float(sp.sqrt(covolume_squared)),
    }


def main():
    for k_values in ([0, 1], [0, 1, 2], list(range(6))):
        ambient, ambient_constant = ambient_system(k_values)
        curve, curve_constant = integer_system(jet_family(BASE, [0, 1], k_values), 0)
        print(f"k={k_values}")
        print(f"  ambient={quotient_data(ambient, ambient_constant)}")
        print(f"  curve={quotient_data(curve, curve_constant)}")


if __name__ == "__main__":
    main()
