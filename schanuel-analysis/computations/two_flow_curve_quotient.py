"""Exact quotient-lattice diagnostics for Roy's full two-flow jet family.

For a fixed polynomial P(Z,W), this compares the same multiplier space in
Z[U,V] and in Z[U,V]/(G).  The invariant is the rank-one certificate quotient
covolume, equivalently the adjacent primitive-Plucker norm ratio.
"""

from functools import reduce
from math import exp, gcd, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix


U, V, Z, W = sp.symbols("U V Z W")

BASE = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W


def invariant_derivatives(poly, max_order):
    derivatives = [sp.expand(poly)]
    for _ in range(max_order):
        previous = derivatives[-1]
        derivatives.append(sp.expand(sp.diff(previous, Z) + W * sp.diff(previous, W)))
    return derivatives


def two_flow_family(poly, m_values, n_values, k_values):
    derivatives = invariant_derivatives(poly, max(k_values))
    return [
        (
            (m, n, k),
            sp.Poly(
                derivatives[k].subs(
                    {Z: m * U + n * V, W: (2**m) * (3**n)}
                ),
                U,
                V,
            ),
        )
        for m in m_values
        for n in n_values
        for k in k_values
    ]


def multiplier_basis(max_u_degree, max_v_degree):
    return [
        U**u_degree * V**v_degree
        for v_degree in range(max_v_degree + 1)
        for u_degree in range(max_u_degree + 1)
    ]


def reduce_mod_curve(expression, curve):
    reduced = sp.rem(sp.Poly(sp.expand(expression), V), sp.Poly(curve, V))
    return sp.Poly(reduced, U, V)


def macaulay_matrix(family, multipliers, curve=None):
    columns = []
    monomials = set()
    for _, generator in family:
        for multiplier in multipliers:
            expression = generator.as_expr() * multiplier
            product = (
                sp.Poly(sp.expand(expression), U, V)
                if curve is None
                else reduce_mod_curve(expression, curve)
            )
            data = {
                monomial: int(coefficient)
                for monomial, coefficient in product.terms()
            }
            columns.append(data)
            monomials.update(data)

    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    if (0, 0) not in ordered:
        raise ValueError("The target space does not contain the constant monomial")
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    return matrix, ordered.index((0, 0))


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
        diagonal = int(normal[index, index])
        if diagonal == 0:
            raise ValueError("Expected a full-row-rank matrix")
        divisor *= abs(diagonal)
    return divisor


def quotient_data(matrix, constant_row):
    row_indices = [index for index in range(matrix.rows) if index != constant_row]
    nonconstant = independent_row_basis(matrix[row_indices, :])
    full = nonconstant.col_join(matrix[constant_row, :])
    if full.rank() != nonconstant.rows + 1:
        return None

    delta_b = determinantal_divisor(nonconstant)
    delta_a = determinantal_divisor(full)
    gram_b = int((nonconstant * nonconstant.T).det())
    gram_a = int((full * full.T).det())
    covolume_squared = sp.Rational(delta_a**2 * gram_b, delta_b**2 * gram_a)
    log_smith_ratio = log(delta_a) - log(delta_b)
    log_gram_ratio = 0.5 * (log(gram_b) - log(gram_a))
    log_covolume = 0.5 * (
        log(int(sp.numer(covolume_squared)))
        - log(int(sp.denom(covolume_squared)))
    )
    return {
        "shape": matrix.shape,
        "ranks": (nonconstant.rows, full.rows),
        "constant_index": delta_a // delta_b,
        "log_smith_ratio": log_smith_ratio,
        "log_gram_ratio": log_gram_ratio,
        "log_covolume": log_covolume,
        "covolume": exp(log_covolume),
    }


def run_case(curve_name, curve, m_values, n_values, k_values, u_degree, v_degree):
    family = two_flow_family(BASE, m_values, n_values, k_values)
    multipliers = multiplier_basis(u_degree, v_degree)
    ambient_matrix, ambient_constant = macaulay_matrix(family, multipliers)
    curve_matrix, curve_constant = macaulay_matrix(family, multipliers, curve)
    ambient = quotient_data(ambient_matrix, ambient_constant)
    quotient = quotient_data(curve_matrix, curve_constant)
    print(
        f"G={curve_name} m={list(m_values)} n={list(n_values)} "
        f"k={list(k_values)} mult=U^0..{u_degree}V^0..{v_degree}"
    )
    print(f"  ambient={ambient}")
    print(f"  curve={quotient}")
    if ambient is not None and quotient is not None:
        log_advantage = quotient["log_covolume"] - ambient["log_covolume"]
        print(
            "  log(curve/ambient)="
            f"{log_advantage:.12g} curve/ambient={exp(log_advantage):.12g}"
        )


def model_polynomial(additive_degree, multiplicative_degree):
    return sp.expand(
        sum(
            W**j
            * sum(
                (-1) ** (i + j) * (i + 2 * j + 1) * Z**i
                for i in range(additive_degree + 1)
            )
            for j in range(multiplicative_degree + 1)
        )
    )


def integer_lcm(values):
    def pair(left, right):
        return abs(left * right) // gcd(left, right) if left and right else 0

    return reduce(pair, values, 1)


def origin_vanishing_polynomial(
    additive_degree, multiplicative_degree, order, method="lll"
):
    """Build a primitive integer P with D^k P(0,1)=0 for 0<=k<order."""
    monomials = [
        Z**i * W**j
        for j in range(multiplicative_degree + 1)
        for i in range(additive_degree + 1)
    ]
    rows = []
    derivatives = monomials
    for _ in range(order):
        rows.append([int(item.subs({Z: 0, W: 1})) for item in derivatives])
        derivatives = [
            sp.expand(sp.diff(item, Z) + W * sp.diff(item, W))
            for item in derivatives
        ]
    constraint_matrix = sp.Matrix(rows)
    if method == "lll":
        kernel_matrix = (
            DomainMatrix.from_Matrix(constraint_matrix)
            .convert_to(ZZ)
            .nullspace()
            .to_Matrix()
        )
        if kernel_matrix.rows == 0:
            raise ValueError(
                "The requested origin multiplicity exhausts the coefficient space"
            )
        reduced_kernel = kernel_matrix.lll()
        vector = reduced_kernel[0, :].T
    else:
        kernel = constraint_matrix.nullspace()
        if not kernel:
            raise ValueError(
                "The requested origin multiplicity exhausts the coefficient space"
            )
        vector = sum(
            ((index + 1) * basis for index, basis in enumerate(kernel)),
            sp.zeros(len(monomials), 1),
        )
    if vector.rows == 0:
        raise ValueError("The requested origin multiplicity exhausts the coefficient space")
    denominator = integer_lcm([int(sp.denom(value)) for value in vector])
    coefficients = [int(value * denominator) for value in vector]
    content = reduce(gcd, (abs(value) for value in coefficients if value), 0)
    coefficients = [value // content for value in coefficients]
    polynomial = sp.expand(sum(c * monomial for c, monomial in zip(coefficients, monomials)))
    checks = invariant_derivatives(polynomial, order - 1)
    assert all(item.subs({Z: 0, W: 1}) == 0 for item in checks)
    return polynomial


def degree_scan():
    curve = V**2 - U - 1
    multipliers = multiplier_basis(0, 1)
    print("DEGREE SCAN G=V^2-U-1, m=n=[0,1], full low-order jets")
    for additive_degree in range(1, 6):
        for multiplicative_degree in range(0, 3):
            poly = model_polynomial(additive_degree, multiplicative_degree)
            k_values = list(
                range(min(8, (additive_degree + 1) * (multiplicative_degree + 1)))
            )
            family = two_flow_family(poly, [0, 1], [0, 1], k_values)
            ambient_matrix, ambient_constant = macaulay_matrix(family, multipliers)
            curve_matrix, curve_constant = macaulay_matrix(
                family, multipliers, curve
            )
            ambient = quotient_data(ambient_matrix, ambient_constant)
            quotient = quotient_data(curve_matrix, curve_constant)
            if ambient is None or quotient is None:
                result = "no rank-one quotient"
            else:
                difference = quotient["log_covolume"] - ambient["log_covolume"]
                result = (
                    f"logC-logA={difference:.9g} ratio={exp(difference):.9g} "
                    f"shapes={ambient['shape']}/{quotient['shape']}"
                )
            print(
                f"  degZ={additive_degree} degW={multiplicative_degree} "
                f"jets={len(k_values)} {result}"
            )


def roy_origin_vanishing_scan():
    curve = V**2 - U - 1
    multipliers = multiplier_basis(0, 1)
    print("ROY ORIGIN-VANISHING SCAN G=V^2-U-1")
    cases = [
        (2, 2, 5),
        (3, 2, 7),
        (3, 3, 10),
        (4, 3, 12),
    ]
    for additive_degree, multiplicative_degree, order in cases:
        poly = origin_vanishing_polynomial(
            additive_degree, multiplicative_degree, order, method="lll"
        )
        coefficient_height = max(
            abs(int(coefficient))
            for _, coefficient in sp.Poly(poly, Z, W).terms()
        )
        for grid_end in (1, 2):
            grid = list(range(grid_end + 1))
            k_values = list(range(order))
            family = two_flow_family(poly, grid, grid, k_values)
            ambient_matrix, ambient_constant = macaulay_matrix(family, multipliers)
            curve_matrix, curve_constant = macaulay_matrix(
                family, multipliers, curve
            )
            ambient = quotient_data(ambient_matrix, ambient_constant)
            quotient = quotient_data(curve_matrix, curve_constant)
            if ambient is None or quotient is None:
                result = "no rank-one quotient"
            else:
                difference = quotient["log_covolume"] - ambient["log_covolume"]
                result = (
                    f"logA={ambient['log_covolume']:.9g} "
                    f"logC={quotient['log_covolume']:.9g} "
                    f"logC-logA={difference:.9g} ratio={exp(difference):.9g}"
                )
            print(
                f"  degZ={additive_degree} degW={multiplicative_degree} "
                f"ord0={order} H={coefficient_height} grid=0..{grid_end} {result}"
            )


def main():
    curves = [
        ("V^2-U-1", V**2 - U - 1, 1),
        ("V-U^2-1", V - U**2 - 1, 0),
    ]
    grids = [
        ([0, 1], [1], [0, 1]),
        ([0, 1], [0, 1], [0, 1]),
        ([0, 1, 2], [0, 1], [0, 1]),
        ([0, 1, 2], [0, 1, 2], [0, 1]),
        ([0, 1], [0, 1], [0, 1, 2]),
        ([0, 1], [0, 1], list(range(6))),
    ]
    for curve_name, curve, max_v_degree in curves:
        for m_values, n_values, k_values in grids:
            run_case(
                curve_name,
                curve,
                m_values,
                n_values,
                k_values,
                u_degree=0,
                v_degree=max_v_degree,
            )
    degree_scan()
    roy_origin_vanishing_scan()


if __name__ == "__main__":
    main()
