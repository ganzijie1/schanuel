"""Exact checks for Note 1783.

The transfer-matrix calculations are over Q.  Numerical values are used
only to print the locations of the already symbolic singular products.
"""

from fractions import Fraction
from math import log, sqrt
from sympy import I, Matrix, Rational, factor, kronecker_product, simplify, symbols, sympify


def transfer(parameter, n):
    n = sympify(n)
    p = Rational(parameter) * (2 * n + 1) / (n + 1)
    q = -n / (n + 1)
    return Matrix([[p, q], [1, 0]])


def symmetric_square_transfer(parameter, n):
    n = sympify(n)
    p = Rational(parameter) * (2 * n + 1) / (n + 1)
    q = -n / (n + 1)
    return Matrix(
        [
            [p * p, 2 * p * q, q * q],
            [p, q, 0],
            [1, 0, 0],
        ]
    )


def kronecker(left, right):
    return kronecker_product(left, right)


def observation_rows(n0, count):
    observation = Matrix([[1, 0, 0, 0, 0, 0]])
    product = Matrix.eye(6)
    rows = [observation]
    for shift in range(count - 1):
        step = kronecker(
            symmetric_square_transfer(3, n0 + shift),
            transfer(5, n0 + shift),
        )
        # W_(n+j) = K(n+j-1)...K(n)W_n: the new factor is on the left.
        product = step * product
        rows.append(observation * product)
    return rows


def cofactor_relation(rows):
    matrix = Matrix.vstack(*rows)
    coefficients = []
    for deleted in range(7):
        minor = Matrix.vstack(*(rows[:deleted] + rows[deleted + 1 :]))
        coefficients.append((-1) ** deleted * minor.det())
    relation = Matrix([[0, 0, 0, 0, 0, 0]])
    for coefficient, row in zip(coefficients, rows):
        relation += coefficient * row
    assert relation == Matrix([[0, 0, 0, 0, 0, 0]])
    return coefficients


def recurrence_coefficients(n):
    """Primitive degree-11 order-six recurrence for every raw channel."""
    return [
        (n + 1) ** 3 * (n + 2) * (n + 3) * (2 * n + 9) * (2 * n + 11)
        * (1056 * n**4 + 16896 * n**3 + 98677 * n**2 + 248744 * n + 227828),
        -5 * (n + 2) * (n + 3) * (2 * n + 3) * (2 * n + 9) * (2 * n + 11)
        * (36960 * n**6 + 702240 * n**5 + 5310671 * n**4 + 20393706 * n**3
           + 41841647 * n**2 + 43463736 * n + 17907020),
        (n + 3) * (2 * n + 5) * (2 * n + 11)
        * (4915680 * n**8 + 127807680 * n**7 + 1415378363 * n**6
           + 8706687992 * n**5 + 32491834709 * n**4 + 75223442066 * n**3
           + 105390415682 * n**2 + 81630954584 * n + 26759303352),
        -10 * (2 * n + 3) * (2 * n + 7) * (2 * n + 11)
        * (698016 * n**8 + 19544448 * n**7 + 235195561 * n**6
           + 1587233949 * n**5 + 6562474232 * n**4 + 16997789669 * n**3
           + 26887546673 * n**2 + 23694304620 * n + 8878829220),
        (n + 4) * (2 * n + 3) * (2 * n + 9)
        * (4915680 * n**8 + 147470400 * n**7 + 1897115003 * n**6
           + 13645481974 * n**5 + 59907990994 * n**4 + 164046685646 * n**3
           + 272967651627 * n**2 + 251652263376 * n + 98068213836),
        -5 * (n + 4) * (n + 5) * (2 * n + 3) * (2 * n + 5) * (2 * n + 11)
        * (36960 * n**6 + 850080 * n**5 + 7897871 * n**4 + 37753082 * n**3
           + 97342295 * n**2 + 127414272 * n + 65540844),
        (n + 4) * (n + 5) * (n + 6) ** 3 * (2 * n + 3) * (2 * n + 5)
        * (1056 * n**4 + 12672 * n**3 + 54325 * n**2 + 97854 * n + 61921),
    ]


def local_amplitudes():
    ea, eb, kappa = symbols("eta_a eta_b kappa", positive=True)
    q = ea * ea + ea * eb
    rminus, rplus = ea, ea + kappa
    bminus, bplus = eb, eb + kappa
    amplitudes = {
        (0, "-"): rminus**2 + rminus * bminus - q,
        (0, "+"): rminus**2 + rminus * bplus - q,
        (1, "-"): rminus * rplus + (rminus + rplus) * bminus / 2 - q,
        (1, "+"): rminus * rplus + (rminus + rplus) * bplus / 2 - q,
        (2, "-"): rplus**2 + rplus * bminus - q,
        (2, "+"): rplus**2 + rplus * bplus - q,
    }
    amplitudes = {key: simplify(value) for key, value in amplitudes.items()}
    assert amplitudes[(0, "-")] == 0
    assert amplitudes[(0, "+")] == ea * kappa
    assert amplitudes[(1, "-")] == kappa * (2 * ea + eb) / 2
    assert amplitudes[(1, "+")] == kappa * (4 * ea + eb + kappa) / 2
    assert amplitudes[(2, "-")] == kappa * (2 * ea + eb + kappa)
    assert amplitudes[(2, "+")] == kappa * (3 * ea + eb + 2 * kappa)

    # On a coherent continuation kappa = i*pi.  The remaining five
    # expressions have a strictly positive imaginary coefficient.
    pi_symbol = symbols("pi", positive=True)
    for key, amplitude in amplitudes.items():
        if key != (0, "-"):
            value = amplitude.subs(kappa, I * pi_symbol).expand()
            assert value.coeff(I) != 0
    return amplitudes


def singularity_rows():
    a, b = 3.0, 5.0
    a_plus = a + sqrt(a * a - 1)
    b_plus = b + sqrt(b * b - 1)
    a_minus, b_minus = 1 / a_plus, 1 / b_plus
    rows = []
    for plus_count, a_factor in ((0, a_minus**2), (1, 1.0), (2, a_plus**2)):
        for b_label, b_factor in (("-", b_minus), ("+", b_plus)):
            x = a_factor * b_factor
            y = x * x / (x - 1)
            rows.append((plus_count, b_label, x, y))
    return rows


def slope_ledger():
    sigmas = sorted(2 * (i + j) for i in range(3) for j in range(2))
    assert sigmas == [0, 2, 2, 4, 4, 6]

    def tau_flat(entries):
        rank = len(entries)
        return Fraction(sum(s * (2 * j - 1) for j, s in enumerate(entries, 1)), rank**2)

    principal_rate = tau_flat(sigmas)
    assert principal_rate == Fraction(73, 18)
    log_derivative = log(256 * 1287 / 2516)
    coarse_surplus = log_derivative - float(principal_rate) - 10 / 6
    assert coarse_surplus < 0
    lower_rank = []
    for rank in range(1, 7):
        rate = tau_flat(sigmas[:rank])
        surplus = log_derivative - float(rate) - 10 / rank
        assert surplus < 0
        lower_rank.append((rank, rate, surplus))
    return principal_rate, coarse_surplus, lower_rank


def main():
    # Both A and H solve the same recurrence from n >= 1.
    assert transfer(3, 1).det() == Rational(1, 2)
    assert transfer(5, 1).det() == Rational(1, 2)

    # Cyclicity of the six-dimensional Sym^2(V_a) tensor V_b module.
    rows6 = observation_rows(1, 6)
    cyclic_determinant = Matrix.vstack(*rows6).det()
    assert cyclic_determinant == Rational(-30699823, 6000)

    # The signed maximal minors give an exact order-six recurrence in
    # determinant form, with no guessed coefficients.
    coefficients = cofactor_relation(observation_rows(1, 7))
    assert coefficients[-1] != 0

    # Exact identity for the primitive degree-11 recurrence.  After the
    # common denominator prod_(h=1)^6 (n+h)^3 is cleared, every entry has
    # degree at most 11+63=74.  Seventy-five exact rational specializations
    # therefore prove the polynomial identity, rather than merely sample it.
    n = symbols("n")
    primitive = recurrence_coefficients(n)
    assert max(factor(p).as_poly(n).degree() for p in primitive) == 11
    for n_value in range(1, 76):
        exact_rows = observation_rows(n_value, 7)
        exact_coefficients = recurrence_coefficients(n_value)
        relation = sum((p * row for p, row in zip(exact_coefficients, exact_rows)),
                       Matrix([[0, 0, 0, 0, 0, 0]]))
        assert relation == Matrix([[0, 0, 0, 0, 0, 0]])

    amplitudes = local_amplitudes()
    rows = singularity_rows()
    expected = (
        -8.86966226419371e-06,
        -0.119832177482237,
        -0.0113519212621507,
        11.0113519212622,
        4.84295465087002,
        337.276886396274,
    )
    for row, y_expected in zip(rows, expected):
        assert abs(row[3] - y_expected) < 1e-11 * max(1, abs(y_expected))

    candidate_x = [row[2] for row in rows]
    assert all(x < 1 for x in candidate_x[:3])
    assert all(x > 2 for x in candidate_x[3:])
    assert all(x / (x - 1) < 0 for x in candidate_x[:3])
    assert all(1 < x / (x - 1) < 2 for x in candidate_x[3:])
    assert not any(1 < x < 2 for x in candidate_x)

    principal_rate, coarse_surplus, lower_rank = slope_ledger()

    print("triple-Hadamard difference-module checks: ok")
    print(f"cyclic 6x6 determinant at n=1: {cyclic_determinant}")
    print("local amplitude factors:")
    for key, value in amplitudes.items():
        print(f"  a-plus count {key[0]}, b{key[1]}: {value}")
    print("candidate x and quotient y locations (* = canceled in P):")
    for plus_count, b_label, x, y in rows:
        marker = "*" if (plus_count, b_label) == (0, "-") else " "
        print(f" {marker} ({plus_count}, {b_label}) x={x:.12g}, y={y:.12g}")
    print("primitive universal recurrence: shift order 6, coefficient degree 11")
    print(f"rank-6 tau_flat={float(principal_rate):.12f} ({principal_rate})")
    print(f"old B<10 rank-6 surplus before integration costs: {coarse_surplus:.12f}")
    for rank, rate, surplus in lower_rank:
        print(f"  best-case M={rank}: tau_flat={float(rate):.12f}, surplus={surplus:.12f}")


if __name__ == "__main__":
    main()
