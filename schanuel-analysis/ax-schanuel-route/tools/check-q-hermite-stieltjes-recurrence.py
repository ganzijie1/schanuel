#!/usr/bin/env python3
"""Checks for Note 1672: recurrence and normalized Stieltjes moments."""

import math
import mpmath as mp

mp.mp.dps = 70


def confluent_dd_power(nodes, multiplicities, alpha):
    ys = []
    for x, mult in zip(nodes, multiplicities):
        ys.extend([mp.mpf(x)] * mult)
    size = len(ys)
    table = [[mp.mpf("0") for _ in range(size)] for _ in range(size)]
    for i, x in enumerate(ys):
        table[i][0] = x**alpha
    for order in range(1, size):
        for i in range(size - order):
            if ys[i + order] == ys[i]:
                falling = mp.fprod(alpha - k for k in range(order))
                table[i][order] = falling * ys[i] ** (alpha - order) / math.factorial(order)
            else:
                table[i][order] = (
                    table[i + 1][order - 1] - table[i][order - 1]
                ) / (ys[i + order] - ys[i])
    return table[0][size - 1]


alpha = mp.sqrt(2)
b = mp.mpf("2.3")

# S=1 exact ratio.
for T in range(1, 9):
    d_t = mp.fprod(alpha - k for k in range(T)) / math.factorial(T) * b ** (alpha - T)
    d_next = mp.fprod(alpha - k for k in range(T + 1)) / math.factorial(T + 1) * b ** (alpha - T - 1)
    assert mp.almosteq(d_next / d_t, (alpha - T) / (b * (T + 1)))


def two_node_hyper(T, distinguished, b_value, alpha_value):
    n_total = 2 * T
    first_parameter = T + (distinguished == 0)
    q = 1 - 1 / b_value
    expectation = b_value ** (2 * (alpha_value - n_total)) * mp.hyper(
        [n_total - alpha_value, first_parameter], [n_total + 1], q
    )
    falling = mp.fprod(alpha_value - k for k in range(n_total))
    return falling / math.factorial(n_total) * expectation


# Formula (1.4) against the confluent Newton table.
for T in range(1, 5):
    for distinguished in (0, 1):
        multiplicities = [T, T]
        multiplicities[distinguished] += 1
        direct = confluent_dd_power([b, b**2], multiplicities, alpha)
        hyper = two_node_hyper(T, distinguished, b, alpha)
        assert mp.almosteq(direct, hyper, rel_eps=mp.mpf("1e-50"))


# Dirichlet size bias: B(T+1,T,...)/B(T,T,...)=1/S after multiplying by u_n.
for S in range(1, 9):
    for T in range(1, 8):
        n_total = S * T
        density_ratio = mp.gamma(n_total + 1) / mp.gamma(n_total)
        density_ratio *= mp.gamma(T) / mp.gamma(T + 1)
        assert mp.almosteq(density_ratio, S)


def normalized_moment(T, distinguished, b_value, alpha_value):
    d_value = abs(two_node_hyper(T, distinguished, b_value, alpha_value))
    return mp.gamma(T + 1) * mp.gamma(T) * d_value


def laplace_moment_two_nodes(T, distinguished, b_value, alpha_value):
    """Equation (3.1) after radial integration, for S=2."""
    x1, x2 = b_value, b_value**2
    radial = mp.gamma(2 * T - alpha_value) / abs(mp.gamma(-alpha_value))

    def integrand(u):
        barycentric = u if distinguished == 0 else 1 - u
        product_weight = (u * (1 - u)) ** (T - 1)
        linear_form = u * x1 + (1 - u) * x2
        return barycentric * product_weight * linear_form ** (alpha_value - 2 * T)

    return radial * mp.quad(integrand, [0, 1])


# Directly check the fixed-measure Laplace representation.
for T in range(1, 4):
    for distinguished in (0, 1):
        lhs = normalized_moment(T, distinguished, b, alpha)
        rhs = laplace_moment_two_nodes(T, distinguished, b, alpha)
        assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf("1e-50"))


# Numeric instances of the rigorously proved Hankel positivity.
for b_value in (mp.mpf("1.2"), mp.mpf("2"), mp.mpf("7")):
    for alpha_value in (mp.mpf("-0.4"), mp.mpf("0.3"), mp.mpf("1.7")):
        for distinguished in (0, 1):
            values = [normalized_moment(T, distinguished, b_value, alpha_value) for T in range(2, 14)]
            for size in (2, 3, 4):
                for shift in (0, 1, 2):
                    matrix = mp.matrix(
                        [[values[shift + i + j] for j in range(size)] for i in range(size)]
                    )
                    assert mp.det(matrix) > 0


# Factorial normalization and the radial exponent after v_m=r*u_m.
for S in range(1, 8):
    for T in range(1, 9):
        c_t = math.factorial(T) * math.factorial(T - 1) ** (S - 1)
        c_next = math.factorial(T + 1) * math.factorial(T) ** (S - 1)
        assert c_next // c_t == (T + 1) * T ** (S - 1)
        radial_exponent = (S * T - alpha - 1) - (S * T + 1 - S) - (S - 1)
        assert mp.almosteq(radial_exponent, -alpha - 1)


print("q-Hermite Stieltjes recurrence checks passed")
