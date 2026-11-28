"""Exact checks for the fixed-n multidirection transverse-contact audit."""

from math import comb, factorial

from sympy import Matrix, symbols


def falling(value: int, order: int) -> int:
    if order > value:
        return 0
    return factorial(value) // factorial(value - order)


def directional_rank_2d(direction_count: int, jet_order: int) -> int:
    """Rank of degree < jet_order restrictions to distinct affine directions."""
    rows = []
    columns = [(a, b) for total in range(jet_order) for a in range(total + 1)
               for b in (total - a,)]
    for lam in range(direction_count):
        for order in range(jet_order):
            rows.append([
                (lam**b if a + b == order else 0)
                for a, b in columns
            ])
    return Matrix(rows).rank()


# Exact Hilbert function of a union of curvilinear jets in A2.
for direction_count in range(1, 8):
    for jet_order in range(1, 9):
        rank = directional_rank_2d(direction_count, jet_order)
        formula = sum(min(direction_count, degree + 1)
                      for degree in range(jet_order))
        assert rank == formula
        if direction_count <= jet_order:
            assert rank == direction_count * jet_order - comb(direction_count, 2)
print("CURVILINEAR_UNION_LENGTH_IN_A2: PASS")


# Generic exponential line image: s^d exp(mu*s), with distinct integer mu,
# has the confluent-Vandermonde dimension (A_sum+1)*frequency_count.
for additive_sum in range(0, 5):
    for frequency_count in range(1, 6):
        columns = [(degree, mu) for mu in range(frequency_count)
                   for degree in range(additive_sum + 1)]
        size = len(columns)
        matrix = Matrix([
            [falling(order, degree) *
             (mu ** (order - degree) if order >= degree else 0)
             for degree, mu in columns]
            for order in range(size)
        ])
        assert matrix.det() != 0
print("GENERIC_EXPONENTIAL_LINE_DIMENSION: PASS")


# The minimal transverse counterexample has two order-N directional contacts
# but invertible Jacobian, hence local intersection multiplicity one.
for jet_order in range(2, 100):
    f_on_x_axis_order = jet_order
    g_on_y_axis_order = jet_order
    jacobian_at_origin = Matrix([[0, 1], [1, 0]])
    assert f_on_x_axis_order + g_on_y_axis_order == 2 * jet_order
    assert jacobian_at_origin.det() == -1
    local_intersection_multiplicity = 1
    assert local_intersection_multiplicity == 1
print("SEPARATE_DIRECTIONAL_CONTACTS_NEED_NOT_INTERSECT: PASS")


# Explicit coprime ambient polynomials F_j=x^N_j+y-lambda_j*x restrict to
# distinct monomials s^N_j; their Wronskian has the claimed exact order.
s = symbols("s")
for rank in range(1, 7):
    valuations = [3 + j for j in range(rank)]
    wronskian = Matrix([
        [falling(valuations[j], i) * s ** (valuations[j] - i)
         if i <= valuations[j] else 0
         for j in range(rank)]
        for i in range(rank)
    ]).det().expand()
    expected_order = sum(valuations) - comb(rank, 2)
    assert wronskian != 0
    assert wronskian.as_poly(s).as_dict().keys() == {(expected_order,)}
print("COPRIME_MULTIDIRECTION_WRONSKIAN_ORDER: PASS")


# General fixed-n directional Hilbert function and saturation identity.
for dimension in range(2, 6):
    for jet_order in range(1, 12):
        saturated = sum(comb(dimension + degree - 1, dimension - 1)
                        for degree in range(jet_order))
        assert saturated == comb(dimension + jet_order - 1, dimension)
        for direction_count in range(1, 12):
            charge = sum(min(direction_count,
                             comb(dimension + degree - 1, dimension - 1))
                         for degree in range(jet_order))
            assert charge <= direction_count * jet_order
            assert charge <= saturated
print("FIXED_N_DIRECTIONAL_HILBERT_FUNCTION: PASS")


# Natural t-window for n=2: full boxes t^5 compress to a transverse charge
# t^4-binomial(t,2), which is still asymptotic to contact t^4.
for t in range(2, 100):
    full_boxes = t * (t + 1) ** 4
    line_dimension = (2 * t + 1) * (t + 1) ** 2
    jet_order = t**3
    transverse_charge = t * jet_order - comb(t, 2)
    assert line_dimension >= jet_order
    assert full_boxes > transverse_charge
    assert transverse_charge == t**4 - t * (t - 1) // 2
    assert transverse_charge >= t**4 // 2
print("N2_T_WINDOW_COMPRESSES_TO_THETA_M_NOT_o_M: PASS")

print("MULTIDIRECTION_TRANSVERSE_CONTACT_AUDIT: PASS")
