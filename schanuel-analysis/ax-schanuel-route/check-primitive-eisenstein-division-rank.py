"""Exact small-level rank checks for primitive Eisenstein components.

The target Legendre curve lambda=-1/2 is put in short Weierstrass form

    y^2 = x^3 - 7*x/12 - 5/54.

For odd Q and a rational two-torsion x-coordinate T, the polynomial
F_{Q,T} cuts out the nontrivial fibre [Q]P=T modulo P -> -P.  The script
checks linear independence of the sparse even Eisenstein-Kronecker
polynomials of weights K, K+6, ... in the union of two such fibres.
"""

from itertools import combinations

import sympy as sp


x, y = sp.symbols("x y")
A = -sp.Rational(7, 12)
B = -sp.Rational(5, 54)
G2 = sp.Rational(7, 3)
G3 = sp.Rational(10, 27)
CURVE = x**3 + A * x + B
TWO_TORSION_X = (-sp.Rational(1, 6), sp.Rational(5, 6), -sp.Rational(2, 3))


def reduce_y(expr):
    """Reduce an expression modulo y^2=CURVE."""
    numerator, denominator = sp.fraction(sp.cancel(expr))
    result = 0
    for (degree_y,), coefficient in sp.Poly(sp.expand(numerator), y).terms():
        result += coefficient * CURVE ** (degree_y // 2) * y ** (degree_y % 2)
    return sp.cancel(sp.expand(result) / denominator)


division = {
    0: sp.Integer(0),
    1: sp.Integer(1),
    2: 2 * y,
    3: 3 * x**4 + 6 * A * x**2 + 12 * B * x - A**2,
}
division[4] = 4 * y * (
    x**6
    + 5 * A * x**4
    + 20 * B * x**3
    - 5 * A**2 * x**2
    - 4 * A * B * x
    - 8 * B**2
    - A**3
)


def division_polynomial(n):
    if n in division:
        return division[n]
    if n % 2:
        m = (n - 1) // 2
        value = (
            division_polynomial(m + 2) * division_polynomial(m) ** 3
            - division_polynomial(m - 1) * division_polynomial(m + 1) ** 3
        )
    else:
        m = n // 2
        value = division_polynomial(m) / (2 * y) * (
            division_polynomial(m + 2) * division_polynomial(m - 1) ** 2
            - division_polynomial(m - 2) * division_polynomial(m + 1) ** 2
        )
    division[n] = reduce_y(value)
    return division[n]


def packet_polynomial(q, torsion_x):
    psi_q = division_polynomial(q)
    phi_q = reduce_y(
        x * psi_q**2
        - division_polynomial(q + 1) * division_polynomial(q - 1)
    )
    numerator = sp.factor(phi_q - torsion_x * psi_q**2)
    factors = sp.factor_list(numerator)[1]
    square_factor = [factor for factor, multiplicity in factors if multiplicity == 2]
    assert len(square_factor) == 1
    packet = sp.Poly(square_factor[0], x, domain=sp.QQ).monic()
    assert packet.degree() == (q * q - 1) // 2
    quotient = sp.cancel(numerator / ((x - torsion_x) * packet.as_expr() ** 2))
    assert not quotient.has(x)
    return packet


def raising_operator(polynomial):
    expression = polynomial.as_expr()
    raised = (
        (4 * x**3 - G2 * x - G3) * sp.diff(expression, x, 2)
        + (6 * x**2 - G2 / 2) * sp.diff(expression, x)
    )
    return sp.Poly(sp.expand(raised), x, domain=sp.QQ)


def eisenstein_polynomials(max_index):
    # R_m=L^m(x) is a nonzero scalar multiple of the weight 2m+2 value.
    values = [sp.Poly(x, x, domain=sp.QQ)]
    for _ in range(max_index):
        values.append(raising_operator(values[-1]))
    return values


def coefficient_matrix(modulus, first_weight, size, values):
    rows = []
    for index in range(size):
        weight = first_weight + 6 * index
        assert weight % 2 == 0
        remainder = values[weight // 2 - 1].rem(modulus)
        rows.append([remainder.nth(power) for power in range(size)])
    return sp.Matrix(rows)


def determinant_mod_prime(matrix, prime):
    rows = []
    for row in matrix.tolist():
        reduced_row = []
        for value in row:
            numerator, denominator = sp.fraction(value)
            denominator_mod = int(denominator) % prime
            if denominator_mod == 0:
                return None
            reduced_row.append(
                int(numerator) % prime * pow(denominator_mod, -1, prime) % prime
            )
        rows.append(reduced_row)

    determinant = 1
    size = len(rows)
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if rows[row][column]), None
        )
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant = -determinant
        pivot_value = rows[column][column]
        determinant = determinant * pivot_value % prime
        inverse = pow(pivot_value, -1, prime)
        for row in range(column + 1, size):
            if rows[row][column]:
                multiplier = rows[row][column] * inverse % prime
                for entry in range(column, size):
                    rows[row][entry] = (
                        rows[row][entry] - multiplier * rows[column][entry]
                    ) % prime
    return determinant % prime


def main():
    packet_by_level = {
        q: [packet_polynomial(q, torsion_x) for torsion_x in TWO_TORSION_X]
        for q in (3, 5)
    }
    max_weight = 48 + 6 * 23
    values = eisenstein_polynomials(max_weight // 2 - 1)

    for q, first_weights in ((3, (6, 18)), (5, (6, 48))):
        packets = packet_by_level[q]
        size = q * q - 1
        print(f"Q={q}, packet degree={(q*q-1)//2}, union dimension={size}")
        for left, right in combinations(range(3), 2):
            modulus = packets[left] * packets[right]
            for first_weight in first_weights:
                matrix = coefficient_matrix(modulus, first_weight, size, values)
                if q == 3:
                    determinant = matrix.det()
                    assert determinant != 0
                    print(
                        f"  sheets={left}{right}, K={first_weight}: "
                        f"exact nonzero ({len(str(abs(int(determinant))))} digits)"
                    )
                else:
                    residues = {
                        prime: determinant_mod_prime(matrix, prime)
                        for prime in (101, 103, 107, 109, 113)
                    }
                    assert residues[101] != 0
                    print(f"  sheets={left}{right}, K={first_weight}: {residues}")


if __name__ == "__main__":
    main()
