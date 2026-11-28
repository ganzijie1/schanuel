"""Exact checks for the arithmetic period-cell Kummer observability audit."""

from fractions import Fraction
from math import factorial

import sympy as sp


def kron_power(matrix, degree):
    result = sp.Matrix([[1]])
    for _ in range(degree):
        result = sp.kronecker_product(result, matrix)
    return result


def check_kummer_owner_and_cells():
    L, tau, alpha = sp.symbols("L tau alpha", nonzero=True)
    base = sp.Matrix([[1, L], [0, tau]])
    coeffs = sp.symbols("q0:5")

    for n in range(4):
        translate = sp.Matrix([[1, alpha + n], [0, 1]])
        shifted = translate * base
        assert shifted == sp.Matrix([[1, L + (alpha + n) * tau], [0, tau]])
        value = 0
        expected = 0
        for degree, coeff in enumerate(coeffs):
            tensor = kron_power(shifted, degree)
            row = sp.zeros(1, 2**degree)
            col = sp.zeros(2**degree, 1)
            row[0, 0] = 1
            col[2**degree - 1, 0] = 1
            value += coeff * (row * tensor * col)[0]
            expected += coeff * (L + (alpha + n) * tau) ** degree
        assert sp.expand(value - expected) == 0


def check_pascal_lattice():
    for degree in range(1, 8):
        pascal = sp.Matrix(
            [
                [sp.binomial(n, k) if k <= n else 0 for k in range(degree + 1)]
                for n in range(degree + 1)
            ]
        )
        assert pascal.det() == 1
        inverse = pascal.inv()
        assert all(entry.q == 1 for entry in inverse)

        # Direct finite-difference basis conversion.
        x = sp.symbols("x")
        values = sp.Matrix([x**n for n in range(degree + 1)])
        differences = inverse * values
        assert pascal * differences == values


def check_vandermonde_tate_determinant():
    z, tau = sp.symbols("z tau", nonzero=True)
    for degree in range(1, 7):
        matrix = sp.Matrix(
            [
                [(z + n * tau) ** power for power in range(degree + 1)]
                for n in range(degree + 1)
            ]
        )
        weight = degree * (degree + 1) // 2
        expected = tau**weight * sp.prod(factorial(k) for k in range(1, degree + 1))
        assert sp.factor(matrix.det() - expected) == 0
        assert z not in expected.free_symbols
        divided = sp.Matrix(
            [
                [(z + n * tau) ** power / factorial(power) for power in range(degree + 1)]
                for n in range(degree + 1)
            ]
        )
        assert sp.factor(divided.det() - tau**weight) == 0


def finite_difference(values):
    row = list(values)
    result = [row[0]]
    while len(row) > 1:
        row = [sp.expand(row[i + 1] - row[i]) for i in range(len(row) - 1)]
        result.append(row[0])
    return result


def check_invariant_quotient_and_prefix_defect():
    x = sp.symbols("x")
    for degree in range(2, 8):
        coeffs = sp.symbols(f"c0:{degree + 1}")
        polynomial = sum(coeffs[k] * x**k for k in range(degree + 1))
        cells = [sp.expand(polynomial.subs(x, n)) for n in range(degree + 1)]
        differences = finite_difference(cells)
        assert sp.expand(differences[-1] - factorial(degree) * coeffs[degree]) == 0

        # The derivative image has rank A, so its annihilator is the unique
        # translation-invariant quotient and selects the leading coefficient.
        derivative = sp.zeros(degree + 1, degree + 1)
        for k in range(1, degree + 1):
            derivative[k - 1, k] = k
        assert derivative.rank() == degree
        left_kernel = derivative.T.nullspace()
        assert len(left_kernel) == 1
        assert left_kernel[0] == sp.eye(degree + 1)[:, degree]

        for prefix in range(1, degree + 1):
            evaluation = sp.Matrix(
                [[sp.Integer(n) ** k for k in range(degree + 1)] for n in range(prefix)]
            )
            assert evaluation.rank() == prefix
            witness = sp.prod(x - n for n in range(prefix))
            assert all(witness.subs(x, n) == 0 for n in range(prefix))
            assert sp.Poly(witness, x).LC() == 1
            assert witness.subs(x, degree + 1) != 0


def valuation(number, prime):
    total = 0
    while number % prime == 0 and number:
        total += 1
        number //= prime
    return total


def check_finite_factorial_indices():
    for degree in range(2, 12):
        determinant = sp.prod(factorial(k) for k in range(1, degree + 1))
        for prime in [2, 3, 5, 7, 11]:
            direct = valuation(int(determinant), prime)
            summed = sum(valuation(factorial(k), prime) for k in range(1, degree + 1))
            assert direct == summed


def check_nontrivial_unipotent_not_unitary():
    a, b, c = sp.symbols("a b c", real=True)
    metric = sp.Matrix([[a, b], [b, c]])
    monodromy = sp.Matrix([[1, 1], [0, 1]])
    defect = monodromy.T * metric * monodromy - metric
    equations = list(defect.reshape(4, 1))
    solutions = sp.solve(equations, [a, b], dict=True)
    assert solutions == [{a: 0, b: 0}]

    n = sp.symbols("n", integer=True, positive=True)
    translated = sp.Matrix([[1, n], [0, 1]]) * sp.Matrix([0, 1])
    assert (translated.T * translated)[0] == n**2 + 1


def check_exponent_ledger():
    t0 = Fraction(6, 5)
    u = Fraction(27, 20)
    vector_cost = t0
    exterior_cost = 2 * t0
    assert vector_cost < u
    assert exterior_cost == Fraction(12, 5)
    assert exterior_cost > u
    assert u - vector_cost == Fraction(3, 20)


def main():
    check_kummer_owner_and_cells()
    check_pascal_lattice()
    check_vandermonde_tate_determinant()
    check_invariant_quotient_and_prefix_defect()
    check_finite_factorial_indices()
    check_nontrivial_unipotent_not_unitary()
    check_exponent_ledger()
    print("T4_ARITHMETIC_PERIOD_CELL_KUMMER_OBSERVABILITY=PASS")
    print("PERIOD_CELL_KUMMER_OWNER=CONSTRUCTED")
    print("ORBIT_DIFFERENCE_LATTICE_INDEX=1")
    print("TOP_EXTERIOR_IS_PURE_TATE=TRUE")
    print("SELECTED_Q_SUPPLIES_FULL_EXTERIOR=FALSE")
    print("NONTRIVIAL_UNIPOTENT_FIXED_POSITIVE_METRIC=FALSE")
    print("INVARIANT_RANK_ONE_QUOTIENT=LEADING_COEFFICIENT")
    print("PREFIX_CONTROLS_INVARIANT_QUOTIENT=FALSE")
    print("VECTOR_COST_EXPONENT=6/5")
    print("EXTERIOR_COST_EXPONENT=12/5")
    print("ARITHMETIC_PERIOD_CELL_OBSERVABILITY=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
