"""Exact audits for Note 1742: inverse poles versus determinant orders."""

import importlib.util
from pathlib import Path

import sympy as s


q, z, u, x, b = s.symbols("q z u x b")


def coefficient_matrix(m, bb):
    def v(value):
        return s.Matrix([value**t for t in range(m)])

    nodes = [q + h for h in range(m + 1)]
    lagrange = [
        s.prod((z - nodes[t]) / (nodes[h] - nodes[t])
               for t in range(m + 1) if t != h)
        for h in range(m + 1)
    ]
    R = sum((lagrange[h] * bb**h * v(nodes[h]) for h in range(m + 1)),
            s.zeros(m, 1))
    fixed = [bb**a * v(a) - u * R.subs(z, a) for a in range(1, m)]
    A = s.expand(s.Matrix.hstack(*fixed, v(z)).det())
    return s.Matrix([
        [s.Poly(s.Poly(A, u).coeff_monomial(u**k), z)
         .coeff_monomial(z**r) for r in range(m)]
        for k in range(m)
    ])


def reduced_q_denominator(m):
    return q**(m - 1) * s.prod(
        (q*q - d*d)**(m - d) for d in range(1, m)
    )


def universal_denominator(m):
    return (b**s.binomial(m, 2) * (b - 1)**(m * (m - 1))
            * reduced_q_denominator(m))


def common_denominator(matrix):
    return s.factor(s.lcm([s.denom(s.cancel(entry)) for entry in matrix]))


def coefficient_bits_in_q(expression):
    answer = 1
    for coefficient in s.Poly(s.cancel(expression), q).all_coeffs():
        answer = max(answer,
                     abs(int(s.numer(coefficient))).bit_length(),
                     int(s.denom(coefficient)).bit_length())
    return answer


def newton_polynomial(values):
    """Interpolate f(0),...,f(D) in the binomial(q,k) basis."""
    differences = [s.Rational(value.numerator, value.denominator)
                   for value in values]
    coefficients = []
    while differences:
        coefficients.append(differences[0])
        differences = [differences[i + 1] - differences[i]
                       for i in range(len(differences) - 1)]
    answer = s.Integer(0)
    falling = s.Integer(1)
    for k, coefficient in enumerate(coefficients):
        if k:
            falling *= q - (k - 1)
        answer += coefficient * falling / s.factorial(k)
    return s.expand(answer)


def interpolated_matrix(m):
    """Recover C_A(q,3) exactly using the fast rational evaluator."""
    source = Path(__file__).with_name("check-phi-sharp-degree-profile.py")
    spec = importlib.util.spec_from_file_location("phi_profile", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    degrees = [[0 if k == 0 else
                k * (2*m + 1 - 2*k) - max(0, r + k - m + 1)
                for r in range(m)] for k in range(m)]
    largest = max(max(row) for row in degrees)
    samples = [module.coefficient_matrix(m, value, 3)
               for value in range(largest + 1)]
    return s.Matrix([
        [newton_polynomial([samples[value][r][k]
                            for value in range(degrees[k][r] + 1)])
         for r in range(m)]
        for k in range(m)
    ])


def check_local_smith_profiles(m):
    matrix = interpolated_matrix(m)
    for d in range(-(m - 1), m):
        h = m - 1 if d == 0 else m - abs(d)
        residual_rows = []
        for ell in range(m):
            jet_row = s.zeros(1, m)
            for k in range(ell, m):
                jet_row += (s.factorial(k) / s.factorial(k - ell)
                            * s.Integer(3)**(d * (k - ell))
                            * matrix[k, :])
            weight = max(h - ell, 0)
            divided = [s.cancel(entry / (q - d)**weight) for entry in jet_row]
            assert all(s.denom(entry) == 1 for entry in divided)
            residual_rows.append([entry.subs(q, d) for entry in divided])
        residual = s.Matrix(residual_rows)
        assert residual.det() != 0
        assert sorted([max(h - ell, 0) for ell in range(m)]) \
            == [0] * (m - h) + list(range(1, h + 1))


def full_clean_certificate(m):
    alpha, bb = s.Rational(2, 7), s.Integer(3)
    qq = alpha * m

    def v(n, value):
        return s.Matrix([value**t for t in range(n)])

    high = s.Matrix.hstack(*[v(m + 1, qq + h) for h in range(m + 1)])
    data = s.Matrix.hstack(*[bb**h * v(m, qq + h) for h in range(m + 1)])
    R = s.simplify(data * high.inv() * v(m + 1, z))
    fixed = [bb**a * v(m, a) - u * R.subs(z, a) for a in range(1, m)]

    def residual(i, j):
        value = s.Rational(i) + alpha * j
        columns = [column.subs(u, x**m) for column in fixed]
        last = bb**i * x**j * v(m, value) - x**m * R.subs(z, value)
        return s.expand(s.Matrix.hstack(*(columns + [last])).det())

    labels = [(0, 0), (m, 0)] + [
        (i, j) for j in range(1, m) for i in range(m + 1)
    ]
    polynomials = [residual(i, j) for i, j in labels]
    matrix = s.Matrix([
        [s.Poly(polynomial, x).coeff_monomial(x**degree)
         for polynomial in polynomials]
        for degree in range(m*m + 1)
    ])
    certificate = matrix.inv()[:, 0]
    assert matrix * certificate == s.eye(m*m + 1)[:, 0]

    def bits(value):
        return max(abs(int(s.numer(value))).bit_length(),
                   int(s.denom(value)).bit_length())

    return (max(bits(value) for value in certificate),
            sum(value != 0 for value in certificate),
            max(bits(value) for value in matrix),
            bits(matrix.det()))


if __name__ == "__main__":
    # The determinant collision orders are triangular sums, while the largest
    # local Smith exponent is only the overlap h.
    for m in range(1, 31):
        q_degree = (m - 1) + 2 * sum(m - d for d in range(1, m))
        assert q_degree == m*m - 1
        invariant_factors = [
            q**(i - 1) * s.prod((q*q - d*d)**(i - d)
                                 for d in range(1, i))
            for i in range(1, m + 1)
        ]
        collision_product = q**s.binomial(m, 2) * s.prod(
            (q*q - d*d)**s.binomial(m - d + 1, 2)
            for d in range(1, m)
        )
        assert s.expand(invariant_factors[-1] - reduced_q_denominator(m)) == 0
        assert s.expand(s.prod(invariant_factors) - collision_product) == 0
        overlap_orders = [m - 1] + [m - d for d in range(1, m) for _ in (0, 1)]
        assert sum(overlap_orders) == m*m - 1
        b_zero_max = m * (m - 1) // 2
        b_one_max = m * (m - 1)
        assert s.binomial(m, 2) + m * (m - 1) == b_zero_max + b_one_max

    # Full symbolic common denominators in the first nontrivial packets.
    for m in (2, 3):
        matrix = coefficient_matrix(m, b)
        denominator = common_denominator(matrix.inv())
        assert s.factor(denominator / universal_denominator(m)) == 1

    for m in range(2, 7):
        check_local_smith_profiles(m)

    # At b=3 the q-part is exact through m=4.  The numerator left after the
    # pole cancellation is dramatically shorter than the determinant.
    numerator_data = []
    for m in range(1, 5):
        matrix = coefficient_matrix(m, s.Integer(3))
        inverse = matrix.inv()
        denominator = common_denominator(inverse)
        assert s.factor(denominator / reduced_q_denominator(m)).has(q) is False
        numerator = (inverse * reduced_q_denominator(m)).applyfunc(s.cancel)
        datum = (max(coefficient_bits_in_q(entry) for entry in numerator),
                 max(s.degree(entry, q) for entry in numerator))
        numerator_data.append(datum)
    assert numerator_data == [(1, 0), (2, 3), (9, 8), (21, 15)]

    # Actual constant certificates for the complete normalized clean star.
    certificate_data = [full_clean_certificate(m) for m in range(1, 5)]
    assert certificate_data == [
        (5, 2, 5, 4),
        (18, 5, 14, 34),
        (38, 10, 31, 149),
        (74, 17, 51, 482),
    ]
    print("numerator data", numerator_data)
    print("full certificate data", certificate_data)
    print("PASS: clean-star inverse pole compression and certificates checked")
