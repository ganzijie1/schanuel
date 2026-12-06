import math
import sympy as sp


x = sp.symbols("x")


def F(n):
    out = sp.Integer(1)
    for j in range(1, n):
        out *= sp.factorial(j)
    return out


def lead_coefficient(r, rows, cols):
    k = len(rows)
    A = sp.Matrix([
        [sp.Rational(1, sp.factorial(2 * r + ell - i)) for ell in range(k)]
        for i in rows
    ])
    B = sp.Matrix([
        [sp.binomial(2 * r + ell, r + j) for j in cols]
        for ell in range(k)
    ])
    return sp.factor(A.det() * B.det())


def log_F(n):
    return sum(math.lgamma(j + 1) for j in range(1, n))


def main():
    for r in range(2, 16, 2):
        k = r // 2
        rows = list(range(k))
        cols = list(range(r - k, r))
        order_minor = sum(2 * r - i for i in rows) + k * (k - 1) // 2
        assert 2 * order_minor == 2 * r * r

        c_minor = lead_coefficient(r, rows, cols)
        c_full = lead_coefficient(r, list(range(r)), list(range(r)))
        quotient = sp.factor(c_minor ** 2 / c_full)
        expected = sp.factor(F(k) ** 6 * F(3 * k) ** 2 / F(2 * k) ** 6)
        assert quotient == expected
        assert expected.is_Integer and expected > 0

    r = 2000
    k = r // 2
    log_q = 6 * log_F(k) + 2 * log_F(3 * k) - 6 * log_F(2 * k)
    c_p = 9 * math.log(3) / 4 - 3 * math.log(2)
    assert abs(log_q / (r * r) - c_p) < 0.005

    c_k = 7 * math.log(7) / 24
    gamma = c_k - c_p
    assert gamma > 0.17
    print("balanced middle compound window: PASS")
    print("Pade constant =", c_p)
    print("Katz constant =", c_k)
    print("strict margin =", gamma)


if __name__ == "__main__":
    main()

