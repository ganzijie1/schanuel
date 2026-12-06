"""Symbolic ledgers for Note 1807's exp--log functional argument."""

from math import factorial

from sympy import Matrix, diff, exp, factor, log, prod, simplify, symbols


def check_differential_and_specialization_identities():
    z, alpha, beta = symbols("z alpha beta", nonzero=True)
    b = beta - 1
    e_fun = exp(alpha * z)
    g_fun = log(1 + b * z)
    assert simplify(diff(e_fun, z) - alpha * e_fun) == 0
    assert simplify((1 + b * z) * diff(g_fun, z) - b) == 0
    assert simplify(e_fun.subs(z, 1) - exp(alpha)) == 0
    assert simplify(g_fun.subs(z, 1) - log(beta)) == 0


def check_log_taylor_coefficients(max_n=12):
    b = symbols("b")
    for n in range(1, max_n + 1):
        ordinary = (-1) ** (n + 1) * b**n / n
        e_normalized = ordinary * factorial(n)
        expected = (-1) ** (n + 1) * factorial(n - 1) * b**n
        assert simplify(e_normalized - expected) == 0


def check_monodromy_finite_differences(max_degree=8):
    v, h = symbols("v h", nonzero=True)
    for degree in range(max_degree + 1):
        polynomial = v**degree
        difference = polynomial
        for _ in range(degree):
            difference = simplify(difference.subs(v, v + h) - difference)
        assert simplify(difference - factorial(degree) * h**degree) == 0
        one_more = simplify(difference.subs(v, v + h) - difference)
        assert one_more == 0


def check_exponential_wronskian(max_rank=7):
    # Constant-coefficient independence is reflected by the exact
    # Vandermonde Wronskian.  The note's C(z)-transcendence proof uses the
    # stronger ray-growth argument.
    z, alpha = symbols("z alpha", nonzero=True)
    for rank in range(1, max_rank + 1):
        funcs = [exp(k * alpha * z) for k in range(rank)]
        wronskian = Matrix([
            [diff(func, z, order) for func in funcs]
            for order in range(rank)
        ]).det()
        vandermonde = prod(
            (right - left) * alpha
            for left in range(rank)
            for right in range(left + 1, rank)
        )
        expected = exp(alpha * z * sum(range(rank))) * vandermonde
        assert factor(wronskian - expected) == 0


def main():
    check_differential_and_specialization_identities()
    check_log_taylor_coefficients()
    check_monodromy_finite_differences()
    check_exponential_wronskian()
    print("exp-log functional-independence ledgers: ok")
    print("monodromy differences checked through degree 8")
    print("exponential Wronskians checked through rank 7")


if __name__ == "__main__":
    main()
