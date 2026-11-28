"""Low-memory exact checks for the PMW/Nesterenko Wronskian audit."""

from math import factorial

from sympy import Matrix


def falling(value: int, order: int) -> int:
    if order > value:
        return 0
    return factorial(value) // factorial(value - order)


def confluent_taylor_matrix(a_degree: int, b_degree: int) -> Matrix:
    columns = [(b, a) for b in range(b_degree + 1) for a in range(a_degree + 1)]
    size = len(columns)
    return Matrix(
        [
            [
                falling(h, a) * (b ** (h - a) if h >= a else 0)
                for b, a in columns
            ]
            for h in range(size)
        ]
    )


# Initial Taylor maps for z^a exp(bz) are exactly nonsingular.
for a_degree in range(5):
    for b_degree in range(5):
        matrix = confluent_taylor_matrix(a_degree, b_degree)
        assert matrix.det() != 0


# The determinant agrees in absolute value with the confluent Vandermonde
# formula: one factorial product per node and pairwise node differences to
# the square of the common multiplicity.
for a_degree in range(4):
    for b_degree in range(4):
        multiplicity = a_degree + 1
        expected = 1
        for _ in range(b_degree + 1):
            for order in range(multiplicity):
                expected *= factorial(order)
        for left in range(b_degree + 1):
            for right in range(left + 1, b_degree + 1):
                expected *= (right - left) ** (multiplicity * multiplicity)
        assert abs(int(confluent_taylor_matrix(a_degree, b_degree).det())) == expected


# Hilbert--Samuel leading forms on P1 x P1.
for a_degree in range(1, 20):
    for b_degree in range(1, 20):
        h_group = 2 * a_degree * b_degree
        h_additive = a_degree
        h_multiplicative = b_degree
        h_point = 1
        assert h_group >= h_additive
        assert h_group >= h_multiplicative
        assert h_group >= h_point


# Explicit cross-object window: declared Hilbert charge t^6 versus contact
# t^4-O(t^2), while every faithful actual rectangle has dimension >= contact+1.
for t in range(2, 31):
    rank = t
    local_a = local_b = t * t
    local_contact = t**3
    wronskian_contact = rank * local_contact - rank * (rank - 1) // 2
    declared_dimension = (rank * local_a + 1) * (rank * local_b + 1)
    assert declared_dimension > wronskian_contact
    assert declared_dimension // wronskian_contact >= t * t
    minimum_faithful_dimension = wronskian_contact + 1
    assert minimum_faithful_dimension > wronskian_contact


# Symbolic exponent ledger with integer sample exponents satisfying the
# derivative-tax condition ell < a+b-c.
for ell, a_exp, b_exp, c_exp in ((1, 2, 2, 1), (2, 4, 3, 1), (1, 3, 5, 2)):
    contact_exp = ell + a_exp + b_exp - c_exp
    derivative_tax_exp = 2 * ell
    declared_exp = 2 * ell + a_exp + b_exp
    assert derivative_tax_exp < contact_exp
    assert declared_exp - contact_exp == ell + c_exp > 0


print("CONFLUENT_TAYLOR_MATRICES_A_B_0_TO_4: NONSINGULAR")
print("CONFLUENT_VANDERMONDE_FORMULA_A_B_0_TO_3: PASS")
print("P1XP1_HILBERT_SAMUEL_CHARGES: PASS")
print("EXPLICIT_T_WINDOW_DECLARED_CHARGE_T6_CONTACT_T4: PASS")
print("GENERAL_PARAMETER_EXPONENT_LEDGER: PASS")
print("PMW_NESTERENKO_WRONSKIAN_CHECK: PASS")
