from fractions import Fraction
from math import comb, factorial, gcd, log

import sympy as sp


def scaled_pade(m, base):
    coefficients = [factorial(2*m-k) // (factorial(m-k)*factorial(k))
                    for k in range(m+1)]
    numerator = sum(coefficients[k] * base**(m-k) for k in range(m+1))
    denominator = sum((-1)**k * coefficients[k] * base**(m-k)
                      for k in range(m+1))
    common = gcd(numerator, denominator)
    return numerator // common, denominator // common, common


u = sp.symbols("u")

# A reduced shared Pade denominator is still paid to the determinant degree.
full_denominator_cases = []
for m in range(1, 7):
    A, B, removed_gcd = scaled_pade(m, 11)
    assert gcd(A, B) == 1 and B > 1
    for size in range(1, 6):
        constants = list(range(1, size+1))
        polynomial = sp.prod(u+c for c in constants)
        value = Fraction(1, 1)
        for c in constants:
            value *= Fraction(A+c*B, B)
        assert value.denominator == B**size
        assert sp.Poly(polynomial, u).LC() == 1
        full_denominator_cases.append((m, size, B.bit_length()))


# Exact matrix homogenization and the rank-rho degree bound.
rank_cases = []
for size in range(2, 7):
    A, B, _ = scaled_pade(size, 13)
    for rho in range(size+1):
        diagonal = [u+i+1 if i < rho else sp.Integer(1)
                    for i in range(size)]
        matrix = sp.diag(*diagonal)
        moving = matrix.diff(u)
        determinant = sp.expand(matrix.det())
        degree = sp.Poly(determinant, u).degree()
        if rho == 0:
            assert degree == 0
        else:
            assert degree == rho
        assert moving.rank() == rho
        rational_matrix = matrix.subs(u, sp.Rational(A, B))
        homogeneous = (B*matrix.subs(u, 0) + A*moving).det()
        assert sp.expand(B**size * rational_matrix.det() - homogeneous) == 0
        value = Fraction(1, 1)
        for i in range(rho):
            value *= Fraction(A+(i+1)*B, B)
        assert value.denominator == B**rho
        rank_cases.append((size, rho, degree))


# Interpolation/evaluation matrices do not help: det(V+uI) is monic.
interpolation_cases = []
for size in range(2, 7):
    nodes = list(range(1, size+1))
    vandermonde = sp.Matrix([[x**j for j in range(size)] for x in nodes])
    interpolation = vandermonde + u*sp.eye(size)
    determinant = sp.Poly(sp.expand(interpolation.det()), u)
    assert determinant.degree() == size and determinant.LC() == 1
    A, B, _ = scaled_pade(size, 17)
    value = Fraction(int(determinant.eval(sp.Rational(A, B)).p),
                     int(determinant.eval(sp.Rational(A, B)).q))
    assert value.denominator == B**size
    interpolation_cases.append(size)


# Primitive normalization of a whole exterior packet cannot remove B when
# one top-degree coordinate is monic.
packet_cases = []
for m in range(1, 7):
    A, B, _ = scaled_pade(m, 29)
    degree = m + 2
    polynomials = [u**degree + j*u + (j+1) for j in range(1, 5)]
    values = []
    for polynomial in polynomials:
        homogeneous = sp.expand(
            B**degree * polynomial.subs(u, sp.Rational(A, B)))
        values.append(abs(int(homogeneous)))
    packet_content = 0
    for value in values:
        packet_content = gcd(packet_content, value)
    assert gcd(packet_content, B) == 1
    packet_cases.append((m, packet_content.bit_length()))


# A rank-one moving direction pays at most one denominator.
for size in range(2, 8):
    rank_one = sp.diag(1+u, *([1]*(size-1)))
    assert rank_one.diff(u).rank() == 1
    assert sp.Poly(rank_one.det(), u).degree() == 1
    A, B, _ = scaled_pade(size, 19)
    assert Fraction(A+B, B).denominator == B


# Content can cancel powers only by carrying the same arithmetic size.
content_cases = []
A, B, _ = scaled_pade(5, 23)
primitive = (u+1)*(u+2)*(u+3)*(u+4)
primitive_value = sp.Rational(A, B)
primitive_value = sp.cancel(primitive.subs(u, primitive_value))
assert int(primitive_value.q) == B**4
for saved_powers in range(1, 5):
    content = B**saved_powers
    value = sp.cancel(content * primitive_value)
    assert int(value.q) == B**(4-saved_powers)
    assert abs(log(content) - saved_powers*log(B)) < 1e-10
    content_cases.append((saved_powers, int(value.q).bit_length()))


print({"full_denominator_cases": len(full_denominator_cases),
       "rank_cases": len(rank_cases),
       "interpolation_sizes": interpolation_cases,
       "primitive_packet_cases": packet_cases,
       "content_cases": content_cases})
print("PASS: shared Pade denominators are paid by determinant degree")
