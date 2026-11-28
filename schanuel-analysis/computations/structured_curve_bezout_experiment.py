"""Small exact models for curve Bezout certificates from Roy jet families.

The experiment works in Q[U,V]/(V^2-U-1), forms specialized invariant jets
of a deterministic P(Z,W), and solves for low-degree coefficients a_i with
sum a_i q_i = 1 in the quotient.  It is diagnostic only; no asymptotic claim
is inferred from the samples.
"""

from math import gcd
from functools import reduce

import sympy as sp
import numpy as np
from sympy.matrices.normalforms import hermite_normal_form
from scipy.optimize import Bounds, LinearConstraint, milp


U, V, Z, W = sp.symbols("U V Z W")
G = V**2 - U - 1


def invariant_derivative(poly):
    return sp.diff(poly, Z) + W * sp.diff(poly, W)


def reduce_curve(poly):
    return sp.Poly(sp.rem(sp.Poly(sp.expand(poly), V), sp.Poly(G, V)), U, V)


def jet_family(poly, m_values, k_values):
    derivatives = [poly]
    for _ in range(max(k_values)):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    result = []
    for m in m_values:
        for k in k_values:
            q = derivatives[k].subs({Z: m * U + V, W: 3 * 2**m})
            result.append(((m, k), reduce_curve(q)))
    return result


def lcm(values):
    def pair(a, b):
        return abs(a * b) // gcd(a, b) if a and b else 0

    return reduce(pair, values, 1)


def bezout_certificate(family, max_u_degree):
    unknowns = []
    multipliers = []
    for index in range(len(family)):
        coeffs = sp.symbols(f"a{index}_0:{2 * (max_u_degree + 1)}")
        unknowns.extend(coeffs)
        multiplier = 0
        for v_degree in range(2):
            for u_degree in range(max_u_degree + 1):
                slot = v_degree * (max_u_degree + 1) + u_degree
                multiplier += coeffs[slot] * U**u_degree * V**v_degree
        multipliers.append(multiplier)

    expression = reduce_curve(
        sum(multiplier * item[1].as_expr() for multiplier, item in zip(multipliers, family)) - 1
    ).as_expr()
    polynomial = sp.Poly(expression, U, V)
    equations = [coefficient for _, coefficient in polynomial.terms()]
    matrix, rhs = sp.linear_eq_to_matrix(equations, unknowns)
    solution_set = sp.linsolve((matrix, rhs), unknowns)
    if solution_set is sp.EmptySet:
        return None

    solution = next(iter(solution_set))
    free = set().union(*(entry.free_symbols for entry in solution)) - set(unknowns)
    substitutions = {symbol: 0 for symbol in free}
    # linsolve may leave original unknowns free.
    substitutions.update({symbol: 0 for symbol in unknowns if symbol in set().union(*(entry.free_symbols for entry in solution))})
    values = [sp.cancel(entry.subs(substitutions)) for entry in solution]
    if any(value.free_symbols for value in values):
        return None

    denominators = [int(sp.denom(value)) for value in values]
    common_denominator = lcm(denominators)
    numerators = [abs(int(value * common_denominator)) for value in values]
    return {
        "degree": max_u_degree,
        "denominator": common_denominator,
        "max_numerator": max(numerators, default=0),
        "nonzero_coefficients": sum(value != 0 for value in values),
    }


def integer_system(family, max_u_degree):
    columns = []
    monomials = set()
    for _, q in family:
        for v_degree in range(2):
            for u_degree in range(max_u_degree + 1):
                product = reduce_curve(q.as_expr() * U**u_degree * V**v_degree)
                data = {monomial: int(coefficient) for monomial, coefficient in product.terms()}
                columns.append(data)
                monomials.update(data)

    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    if (0, 0) not in ordered:
        return None
    constant_row = ordered.index((0, 0))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    return matrix, constant_row


def minimal_integer_constant(family, max_u_degree):
    """Return the positive generator of the constants in the bounded ideal slice."""
    matrix, constant_row = integer_system(family, max_u_degree)
    hnf = hermite_normal_form(matrix)
    target = sp.zeros(matrix.rows, 1)
    target[constant_row, 0] = 1
    try:
        solution = hnf.gauss_jordan_solve(target)[0]
    except ValueError:
        return None
    denominators = [int(sp.denom(sp.cancel(value))) for value in solution]
    return lcm(denominators)


def shortest_unit_certificate(family, max_u_degree):
    """Minimize the largest integer multiplier coefficient using MILP."""
    matrix, constant_row = integer_system(family, max_u_degree)
    rows, columns = matrix.shape
    target = np.zeros(rows)
    target[constant_row] = 1
    a_eq = np.array(matrix.tolist(), dtype=float)

    # Variables are the multiplier coefficients followed by their max norm t.
    equality = np.hstack([a_eq, np.zeros((rows, 1))])
    inequalities = np.zeros((2 * columns, columns + 1))
    for index in range(columns):
        inequalities[2 * index, index] = 1
        inequalities[2 * index, -1] = -1
        inequalities[2 * index + 1, index] = -1
        inequalities[2 * index + 1, -1] = -1

    constraints = [
        LinearConstraint(equality, target, target),
        LinearConstraint(inequalities, -np.inf, np.zeros(2 * columns)),
    ]
    objective = np.zeros(columns + 1)
    objective[-1] = 1
    lower = np.full(columns + 1, -np.inf)
    upper = np.full(columns + 1, np.inf)
    lower[-1] = 0
    result = milp(
        objective,
        integrality=np.ones(columns + 1),
        bounds=Bounds(lower, upper),
        constraints=constraints,
        options={"time_limit": 10.0},
    )
    if not result.success:
        return None
    vector = [int(round(value)) for value in result.x[:-1]]
    exact = matrix * sp.Matrix(vector)
    expected = sp.zeros(rows, 1)
    expected[constant_row, 0] = 1
    if exact != expected:
        return None
    return max(abs(value) for value in vector)


def run_case(name, poly, m_values, k_values, degree_limit=5):
    family = jet_family(poly, m_values, k_values)
    print(f"CASE {name}")
    print(f"P={sp.expand(poly)}")
    print(f"generators={len(family)}")
    for label, q in family:
        print(f"q{label}={q.as_expr()}")
    for degree in range(degree_limit + 1):
        certificate = bezout_certificate(family, degree)
        minimal_constant = minimal_integer_constant(family, degree)
        if certificate is not None:
            print(f"certificate={certificate}")
            print(f"minimal_integer_constant_at_degree={minimal_constant}")
            if minimal_constant == 1 and len(family) <= 12:
                print(
                    "shortest_unit_certificate_max_coefficient="
                    f"{shortest_unit_certificate(family, degree)}"
                )
            break
    else:
        print(f"certificate=none through U-degree {degree_limit}")
    print()


def main():
    base = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W
    run_case("base-m01-k01", base, [0, 1], [0, 1])
    run_case("base-m012-k01", base, [0, 1, 2], [0, 1])
    run_case("base-m01-k012", base, [0, 1], [0, 1, 2])
    run_case("base-m01-k0through5", base, [0, 1], list(range(6)))
    run_case("scaled-by-5", 5 * base, [0, 1], [0, 1])

    for additive_degree in range(1, 5):
        p0 = sum((i + 1) * Z**i for i in range(additive_degree + 1))
        p1 = sum((-1) ** i * (i + 2) * Z**i for i in range(additive_degree + 1))
        poly = p0 + W * p1
        run_case(
            f"degree-Z-{additive_degree}-degree-W-1",
            poly,
            [0, 1],
            list(range(2 * additive_degree + 2)),
            degree_limit=additive_degree + 2,
        )

    for additive_degree in range(1, 4):
        poly = 0
        for w_degree in range(3):
            poly += W**w_degree * sum(
                (-1) ** (i + w_degree) * (i + 2 * w_degree + 1) * Z**i
                for i in range(additive_degree + 1)
            )
        run_case(
            f"degree-Z-{additive_degree}-degree-W-2",
            poly,
            [0, 1],
            list(range(3 * (additive_degree + 1))),
            degree_limit=additive_degree + 2,
        )


if __name__ == "__main__":
    main()
