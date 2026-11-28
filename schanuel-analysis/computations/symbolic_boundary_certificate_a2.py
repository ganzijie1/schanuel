"""Global coefficient-linear boundary syzygies for A=2, B=1."""

from __future__ import annotations

import sys
from collections import Counter
from functools import reduce
from itertools import product
from math import gcd

import sympy as sp
from flint import fmpz_mat
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

from structured_curve_bezout_experiment import (
    U,
    V,
    W,
    Z,
    invariant_derivative,
    reduce_curve,
)


def run(additive_degree: int = 2, analyze_base_locus: bool = True) -> None:
    width = additive_degree + 1
    coefficients = sp.symbols(f"a0:{2 * width}")
    polynomial = sum(
        coefficients[j * width + i] * Z**i * W**j
        for j in range(2)
        for i in range(width)
    )
    derivatives = [polynomial]
    for _ in range(additive_degree):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    generators = [
        reduce_curve(
            derivatives[order].subs({Z: node * U + V, W: 3 * 2**node})
        )
        for node in range(3)
        for order in range(width)
    ]
    columns = []
    monomials = set()
    for generator in generators:
        for multiplier in (1, V):
            data = dict(reduce_curve(generator.as_expr() * multiplier).terms())
            columns.append(data)
            monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    constant_row = ordered.index((0, 0))
    nonconstant = matrix[
        [row for row in range(matrix.rows) if row != constant_row], :
    ]

    unknowns = sp.symbols(f"x0:{matrix.cols * len(coefficients)}")
    vector = sp.Matrix(
        [
            sum(
                unknowns[column * len(coefficients) + slot] * coefficient
                for slot, coefficient in enumerate(coefficients)
            )
            for column in range(matrix.cols)
        ]
    )
    equations = []
    for expression in nonconstant * vector:
        equations.extend(
            value for _, value in sp.Poly(expression, *coefficients).terms()
        )
    equation_matrix, _ = sp.linear_eq_to_matrix(equations, unknowns)
    modular_prime = 1000003
    modular_rank = DomainMatrix.from_Matrix(equation_matrix).convert_to(
        GF(modular_prime)
    ).rank()
    if modular_rank == equation_matrix.cols:
        print(
            f"A={additive_degree} shape={matrix.shape} "
            f"linear-syzygy-equations={equation_matrix.shape} "
            f"full-column-rank-mod-{modular_prime}=true"
        )
        print("linear-syzygies=0 active=0")
        return
    integer_equations = fmpz_mat(
        [[int(equation_matrix[row, column])
          for column in range(equation_matrix.cols)]
         for row in range(equation_matrix.rows)]
    )
    integer_kernel, nullity = integer_equations.nullspace()
    syzygies = [
        sp.Matrix(
            [int(integer_kernel[row, column])
             for row in range(integer_kernel.nrows())]
        )
        for column in range(nullity)
    ]

    constants = []
    active_syzygies = []
    for syzygy in syzygies:
        specialized = vector.subs(dict(zip(unknowns, syzygy)))
        value = sp.factor((matrix[constant_row, :] * specialized)[0])
        if value != 0:
            constants.append(value)
            active_syzygies.append(specialized)

    quadratic_monomials = [
        coefficients[left] * coefficients[right]
        for left in range(len(coefficients))
        for right in range(left, len(coefficients))
    ]
    quadratic_matrix = sp.Matrix(
        [
            [sp.Poly(value, *coefficients).coeff_monomial(monomial)
             for monomial in quadratic_monomials]
            for value in constants
        ]
    )
    denominators = [
        int(sp.denom(entry)) for syzygy in active_syzygies for entry in syzygy
    ]
    common_denominator = sp.ilcm(*denominators) if len(denominators) >= 2 else 1
    cleared_coefficients = [
        abs(int(value))
        for syzygy in active_syzygies
        for entry in syzygy
        for value in sp.Poly(
            sp.expand(common_denominator * entry), *coefficients
        ).coeffs()
    ]
    max_coefficient = max(cleared_coefficients, default=0)
    print(
        f"A={additive_degree} shape={matrix.shape} "
        f"nonconstant-rank={nonconstant.rank()} "
        f"linear-syzygies={len(syzygies)} active={len(constants)}"
    )
    print(
        f"quadratic-dimension={len(quadratic_monomials)} "
        f"quadratic-span-rank={quadratic_matrix.rank()}"
    )
    print(
        f"fixed-denominator={common_denominator} "
        f"max-cleared-linear-coefficient={max_coefficient}"
    )
    if quadratic_matrix.rank() < len(quadratic_monomials) and analyze_base_locus:
        constant_ideal = sp.groebner(
            constants, *coefficients, order="grevlex"
        )
        print(
            "linear-constant-ideal-zero-dimensional="
            f"{constant_ideal.is_zero_dimensional} "
            f"basis-size={len(constant_ideal.polys)}"
        )
        if additive_degree == 3:
            positive_degree_slots = tuple(range(1, width)) + tuple(
                range(width + 1, 2 * width)
            )
            radical_power_bounds = {}
            for slot in positive_degree_slots:
                for power in range(1, 13):
                    if constant_ideal.reduce(coefficients[slot] ** power)[1] == 0:
                        radical_power_bounds[slot] = power
                        break
            print(f"positive-degree-radical-power-bounds={radical_power_bounds}")
            assert len(radical_power_bounds) == len(positive_degree_slots)
            witnesses = []
            gcd_degrees = Counter()
            for values in product((-1, 0, 1), repeat=len(coefficients)):
                if not any(values):
                    continue
                if reduce(gcd, (abs(value) for value in values), 0) != 1:
                    continue
                if next(value for value in values if value) < 0:
                    continue
                substitution = dict(zip(coefficients, values))
                if any(value.subs(substitution) != 0 for value in constants):
                    continue
                p0 = sp.Poly(
                    sum(values[i] * Z**i for i in range(width)), Z
                )
                p1 = sp.Poly(
                    sum(values[width + i] * Z**i for i in range(width)), Z
                )
                common = sp.gcd(p0, p1)
                gcd_degrees[common.degree()] += 1
                if len(witnesses) < 12:
                    witnesses.append((values, sp.factor(common.as_expr())))
            print(
                f"small-base-locus-count={sum(gcd_degrees.values())} "
                f"gcd-degree-distribution={dict(gcd_degrees)}"
            )
            for values, common in witnesses:
                print(f"base-locus witness={values} gcd={common}")
    elif quadratic_matrix.rank() == len(quadratic_monomials):
        assert quadratic_matrix.rank() == len(quadratic_monomials)
    else:
        print("base-locus-analysis=skipped")


if __name__ == "__main__":
    run(
        int(sys.argv[1]) if len(sys.argv) > 1 else 2,
        analyze_base_locus=len(sys.argv) < 3 or sys.argv[2] != "linear-only",
    )
