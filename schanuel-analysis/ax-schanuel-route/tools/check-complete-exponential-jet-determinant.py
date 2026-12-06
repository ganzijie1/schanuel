from fractions import Fraction
from math import factorial, lgamma, log

import sympy as sp


def hasse_matrix(A, B, a=0, b=1):
    N = (A + 1) * (B + 1)
    cols = []
    for j in range(B + 1):
        for i in range(A + 1):
            col = []
            for k in range(N):
                value = Fraction(0)
                for r in range(i + 1):
                    if k >= r:
                        value += (
                            Fraction(factorial(i), factorial(r) * factorial(i - r))
                            * Fraction(a ** (i - r))
                            * Fraction(j ** (k - r), factorial(k - r))
                        )
                col.append(Fraction(b**j) * value)
            cols.append(col)
    return sp.Matrix(N, N, lambda r, c: sp.Rational(cols[c][r].numerator, cols[c][r].denominator))


def formula(A, B, a=0, b=1):
    N = (A + 1) * (B + 1)
    numerator = 1
    for i in range(A + 1):
        numerator *= factorial(i) ** (B + 1)
    vandermonde = 1
    for j in range(B + 1):
        for ell in range(j + 1, B + 1):
            vandermonde *= ell - j
    numerator *= vandermonde ** ((A + 1) ** 2)
    denominator = 1
    for k in range(N):
        denominator *= factorial(k)
    char_exp = (A + 1) * B * (B + 1) // 2
    return sp.Rational(numerator, denominator) * b**char_exp


def log_factorial_product(M):
    return sum(lgamma(k + 1) for k in range(1, M + 1))


def log_abs_formula(D):
    A = B = D
    N = (D + 1) ** 2
    first = (B + 1) * log_factorial_product(A)
    vand = sum((B + 1 - d) * log(d) for d in range(1, B + 1))
    return first + (A + 1) ** 2 * vand - log_factorial_product(N - 1)


def audit():
    exact = []
    for A in range(3):
        for B in range(3):
            for a, b in ((0, 1), (2, 3)):
                det = sp.factor(hasse_matrix(A, B, a, b).det())
                target = formula(A, B, a, b)
                assert abs(det) == abs(target)
                exact.append((A, B, a, b))

    J1 = hasse_matrix(1, 1, 2, 3)
    J2 = hasse_matrix(1, 1, -1, 2)
    kron = sp.kronecker_product(J1, J2)
    assert sp.factor(kron.det()) == sp.factor(J1.det() ** J2.rows * J2.det() ** J1.rows)

    ratios = []
    for D in (20, 40, 80, 120):
        ratios.append(log_abs_formula(D) / (D**4 * log(D)))
    assert abs(ratios[-1] + 0.5) < 0.08
    assert abs(ratios[-1] + 0.5) < abs(ratios[0] + 0.5)
    print({"exact_cases": len(exact), "asymptotic_ratios": ratios})
    print("PASS: complete exponential jet determinant has fixed character and factorial boundary")


if __name__ == "__main__":
    audit()
