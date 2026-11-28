"""Symbolic boundary certificates for the A=B=1 quadratic-curve model."""

from __future__ import annotations

import sympy as sp

from structured_curve_bezout_experiment import (
    U,
    V,
    W,
    Z,
    invariant_derivative,
    reduce_curve,
)


def symbolic_matrix():
    a, b, c, d = sp.symbols("a b c d")
    polynomial = a + b * Z + c * W + d * Z * W
    derivatives = (polynomial, sp.expand(invariant_derivative(polynomial)))
    generators = [
        reduce_curve(
            derivatives[order].subs({Z: node * U + V, W: 3 * 2**node})
        )
        for node in range(3)
        for order in range(2)
    ]
    columns = []
    monomials = set()
    for generator in generators:
        for multiplier in (1, V):
            product = reduce_curve(generator.as_expr() * multiplier)
            data = dict(product.terms())
            columns.append(data)
            monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    return (a, b, c, d), ordered, matrix


def run() -> None:
    coefficients, monomials, matrix = symbolic_matrix()
    constant_row = monomials.index((0, 0))
    nonconstant_rows = [row for row in range(matrix.rows) if row != constant_row]
    nonconstant = matrix[nonconstant_rows, :]
    kernel = nonconstant.nullspace()
    print(
        f"shape={matrix.shape} nonconstant-rank={nonconstant.rank()} "
        f"kernel-dimension={len(kernel)}"
    )
    candidates = []
    for vector in kernel:
        value = sp.factor((matrix[constant_row, :] * vector)[0])
        if value == 0:
            continue
        denominator = sp.lcm([sp.denom(sp.cancel(entry)) for entry in vector])
        integral_vector = [sp.factor(sp.cancel(denominator * entry)) for entry in vector]
        constant = sp.factor(denominator * value)
        degree = max(
            sp.Poly(entry, *coefficients).total_degree()
            for entry in integral_vector + [constant]
            if entry != 0
        )
        candidates.append((degree, constant, integral_vector))
    candidates.sort(key=lambda item: (item[0], len(str(item[1]))))
    for index, (candidate_degree, candidate_constant, _) in enumerate(candidates):
        print(
            f"candidate[{index}] degree={candidate_degree} "
            f"constant={candidate_constant}"
        )
    constant_ideal = sp.groebner(
        [candidate[1] for candidate in candidates],
        *coefficients,
        order="grevlex",
    )
    print(f"constant-ideal-zero-dimensional={constant_ideal.is_zero_dimensional}")
    print(f"constant-ideal-basis-size={len(constant_ideal.polys)}")

    unknowns = sp.symbols(f"x0:{matrix.cols * len(coefficients)}")
    linear_vector = sp.Matrix(
        [
            sum(
                unknowns[column * len(coefficients) + slot] * coefficient
                for slot, coefficient in enumerate(coefficients)
            )
            for column in range(matrix.cols)
        ]
    )
    equations = []
    for expression in nonconstant * linear_vector:
        equations.extend(
            coefficient
            for _, coefficient in sp.Poly(expression, *coefficients).terms()
        )
    equation_matrix, _ = sp.linear_eq_to_matrix(equations, unknowns)
    linear_syzygies = equation_matrix.nullspace()
    linear_constants = []
    nonzero_linear_syzygies = []
    for syzygy in linear_syzygies:
        substitutions = dict(zip(unknowns, syzygy))
        vector_on_coefficients = linear_vector.subs(substitutions)
        value = sp.factor(
            (matrix[constant_row, :] * vector_on_coefficients)[0]
        )
        if value != 0:
            linear_constants.append(value)
            nonzero_linear_syzygies.append(vector_on_coefficients)
    linear_ideal = sp.groebner(
        linear_constants, *coefficients, order="grevlex"
    )
    print(
        f"global-linear-syzygies={len(linear_syzygies)} "
        f"nonzero-constants={len(linear_constants)}"
    )
    print(f"linear-constant-ideal-zero-dimensional={linear_ideal.is_zero_dimensional}")
    print(f"linear-constant-ideal-basis={linear_ideal}")
    quadratic_monomials = [
        coefficients[left] * coefficients[right]
        for left in range(len(coefficients))
        for right in range(left, len(coefficients))
    ]
    quadratic_matrix = sp.Matrix(
        [
            [sp.Poly(value, *coefficients).coeff_monomial(monomial)
             for monomial in quadratic_monomials]
            for value in linear_constants
        ]
    )
    denominator = sp.ilcm(
        *[
            int(sp.denom(entry))
            for vector in nonzero_linear_syzygies
            for entry in vector
        ]
    )
    cleared_entries = [
        abs(int(coefficient))
        for vector in nonzero_linear_syzygies
        for entry in vector
        for coefficient in sp.Poly(
            sp.expand(denominator * entry), *coefficients
        ).coeffs()
    ]
    print(f"quadratic-span-rank={quadratic_matrix.rank()}")
    print(
        f"fixed-syzygy-denominator={denominator} "
        f"max-cleared-linear-coefficient={max(cleared_entries)}"
    )
    degree, constant, vector = candidates[0]
    assert nonconstant * sp.Matrix(vector) == sp.zeros(nonconstant.rows, 1)
    assert sp.factor((matrix[constant_row, :] * sp.Matrix(vector))[0] - constant) == 0
    print(f"minimal displayed coefficient-degree={degree}")
    print(f"constant={constant}")
    print("vector=")
    print(sp.Matrix(vector).T)


if __name__ == "__main__":
    run()
