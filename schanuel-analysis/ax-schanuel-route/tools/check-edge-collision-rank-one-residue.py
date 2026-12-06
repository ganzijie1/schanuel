"""Exact audits for Note 1750: the two edge-collision residues."""

import importlib.util
from pathlib import Path

import sympy as s


q, b = s.symbols("q b")


def load_pole_module():
    source = Path(__file__).with_name(
        "check-clean-star-inverse-pole-compression.py")
    spec = importlib.util.spec_from_file_location("pole_compression", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bits(value):
    value = s.cancel(value)
    return max(abs(int(s.numer(value))).bit_length(),
               int(s.denom(value)).bit_length())


def edge_data(matrix, m, d, anchor, bb=s.Integer(3)):
    at_collision = matrix.subs(q, d)
    right = s.Matrix([anchor**r for r in range(m)])
    left = s.Matrix([bb**(d*k) for k in range(m)])
    assert at_collision * right == s.zeros(m, 1)
    assert left.T * at_collision == s.zeros(1, m)
    assert at_collision.rank() == m - 1

    sigma = s.cancel((left.T * matrix.diff(q).subs(q, d) * right)[0])
    assert sigma != 0
    expected = (right * left.T / sigma).applyfunc(s.cancel)

    determinant_derivative = s.diff(matrix.det(), q).subs(q, d)
    assert determinant_derivative != 0
    actual = (at_collision.adjugate() / determinant_derivative).applyfunc(s.cancel)
    assert actual == expected

    # This identity verifies the complete principal part without asking SymPy
    # to invert a singular symbolic matrix entry by entry.
    assert (at_collision * expected == s.zeros(m)
            and expected * at_collision == s.zeros(m))
    return sigma, max(bits(entry) for entry in expected)


def v(m, value):
    return s.Matrix([value**r for r in range(m)])


def interpolation_value_and_derivative(m, point, d):
    """Return R_d(point), (partial_q R_q(point))|_d without limits."""
    value = s.zeros(m, 1)
    derivative = s.zeros(m, 1)
    moment_derivative = lambda x: s.Matrix(
        [0] + [r*x**(r - 1) for r in range(1, m)])
    for high in range(m + 1):
        indices = [j for j in range(m + 1) if j != high]
        denominator = s.prod(high - j for j in indices)
        factors = [point - d - j for j in indices]
        cardinal = s.Rational(s.prod(factors), denominator)
        cardinal_derivative = -s.Rational(sum(
            s.prod(factors[:i] + factors[i + 1:]) for i in range(m)
        ), denominator)
        value += b**high * cardinal * v(m, d + high)
        derivative += b**high * (
            cardinal_derivative*v(m, d + high)
            + cardinal*moment_derivative(d + high))
    return value, derivative


def direct_edge_sigma(m, d, anchor):
    columns = []
    for point in range(1, m):
        value, derivative = interpolation_value_and_derivative(
            m, point, d)
        if point == anchor:
            columns.append(-b**d * derivative)
        else:
            columns.append(b**point*v(m, point) - b**d*value)
    return s.factor(s.Matrix.hstack(
        *(columns + [v(m, anchor)])).det(method="domain-ge"))


def normalized_constant_matrix(matrix, m, d, bb=s.Integer(3)):
    h = m - 1 if d == 0 else m - abs(d)
    rows = []
    for ell in range(m):
        row = s.zeros(1, m)
        for k in range(ell, m):
            row += (s.factorial(k)/s.factorial(k - ell)
                    * bb**(d*(k - ell))*matrix[k, :])
        power = max(h - ell, 0)
        rows.append([s.cancel(entry/(q - d)**power).subs(q, d)
                     for entry in row])
    return s.Matrix(rows)


def cross_ratio(matrix):
    return s.cancel(matrix[0, 0]*matrix[1, 1]
                    / (matrix[0, 1]*matrix[1, 0]))


if __name__ == "__main__":
    pole = load_pole_module()
    records = []
    for m in range(2, 6):
        matrix = pole.interpolated_matrix(m)
        packet = []
        for d, anchor in ((-(m - 1), 1), (m - 1, m - 1)):
            sigma, residue_bits = edge_data(matrix, m, d, anchor)
            packet.append((d, sigma, residue_bits))
        records.append((m, packet))

    # The scalar which normalizes the two null vectors has a closed product.
    # This symbolic check is independent of interpolating C(q,3).
    for m in range(2, 6):
        factorial_product = s.factorial(m - 2) * s.prod(
            s.factorial(j) for j in range(1, m - 1))
        common = factorial_product * (b - 1)**(m*(m - 1))
        assert direct_edge_sigma(m, m - 1, m - 1) == \
            common * b**s.binomial(m, 2)
        assert direct_edge_sigma(m, -(m - 1), 1) == \
            (-1)**m * common * b**(-s.binomial(m, 2))

    # Counterexample to the naive diagonal-equivalence recursion.
    H42 = normalized_constant_matrix(pole.interpolated_matrix(4), 4, 2)
    V4 = s.Matrix.hstack(*[v(4, a) for a in range(4)])
    evaluated = H42 * V4[:, [2, 3, 0, 1]]
    H20 = normalized_constant_matrix(pole.interpolated_matrix(2), 2, 0)
    assert (cross_ratio(evaluated[:2, :2]),
            cross_ratio(evaluated[2:, 2:]), cross_ratio(H20)) == \
        (s.Rational(209, 207), s.Rational(3752, 3753), s.Rational(3, 2))

    print("edge data", records)
    print("PASS: both edge residues are the predicted rank-one matrices")
