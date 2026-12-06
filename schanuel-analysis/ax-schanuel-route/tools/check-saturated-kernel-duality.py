"""Exact checks for Note 1709's saturated-kernel duality."""

from __future__ import annotations

from itertools import combinations
from math import gcd

import sympy as sp


x = sp.symbols('Theta')


def minor_gcd(matrix, size):
    values = []
    for rows in combinations(range(matrix.rows), size):
        for columns in combinations(range(matrix.cols), size):
            value = sp.Poly(sp.expand(matrix.extract(rows, columns).det()),
                            x, domain=sp.QQ)
            if not value.is_zero:
                values.append(value)
    answer = values[0]
    for value in values[1:]:
        answer = sp.gcd(answer, value)
    return answer.monic()


def sample_system():
    # Start in Smith coordinates and apply a unimodular column transform.
    smith = sp.diag(x, x + 1)
    zero = sp.zeros(2, 2)
    normal = smith.row_join(zero)
    Q = sp.eye(4)
    Q[:, 1] = Q[:, 1] + Q[:, 0]
    Q[:, 2] = Q[:, 2] - 2 * Q[:, 1]
    Q[:, 3] = Q[:, 3] + Q[:, 2]
    assert Q.det() == 1
    A = normal * Q
    C0 = sp.zeros(4, 2)
    C0[2:, :] = sp.eye(2)
    C = Q.inv() * C0
    assert A * C == sp.zeros(2, 2)
    return A, C


def check_duality_and_residual_quotient():
    A, C = sample_system()
    delta = minor_gcd(A, 2)
    assert delta == sp.Poly(x * (x + 1), x, domain=sp.QQ).monic()

    # Complementary minors differ only by orientation sign.
    universe = set(range(4))
    for base in combinations(range(4), 2):
        complement = tuple(sorted(universe - set(base)))
        lhs = sp.expand(C[list(complement), :].det() * delta.as_expr())
        rhs = sp.expand(A[:, list(base)].det())
        assert sp.expand(lhs - rhs) == 0 or sp.expand(lhs + rhs) == 0

    v = sp.Matrix([[1 + x, 2 - x, x**2 + 1, 3]])
    augmented = A.col_join(v)
    augmented_delta = minor_gcd(augmented, 3)
    residual_gcd = minor_gcd(v * C, 1)
    quotient = sp.exquo(augmented_delta, delta)
    assert quotient.monic() == residual_gcd.monic()


def check_fixed_chart_transition():
    A, C = sample_system()
    v = sp.Matrix([[1 + x, 2 - x, x**2 + 1, 3]])
    # Find a nonzero chart and retain its natural order.
    for base in combinations(range(4), 2):
        AB = A[:, list(base)]
        D = sp.expand(AB.det())
        if D != 0:
            break
    extras = tuple(i for i in range(4) if i not in base)
    borders = []
    for edge in extras:
        value = (D * v[0, edge]
                 - (v[:, list(base)] * AB.adjugate() * A[:, edge])[0])
        borders.append(sp.expand(value))
    G = sp.Matrix([borders]).reshape(1, len(extras))
    U = C[list(extras), :]
    residual = v * C
    assert (G * U - D * residual).applyfunc(sp.expand) == sp.zeros(1, 2)


def check_rank_one_height_obstruction():
    primes = [101, 103, 107, 109]
    size = len(primes)
    A = sp.zeros(size, size + 1)
    for i, prime in enumerate(primes):
        A[i, i] = prime
        A[i, size] = 1
    product = sp.prod(primes)
    kernel = sp.Matrix([-product // prime for prime in primes] + [product])
    assert A * kernel == sp.zeros(size, 1)
    content = 0
    for value in kernel:
        content = gcd(content, abs(int(value)))
    assert content == 1
    input_bits = max(int(value).bit_length() for value in A if value)
    output_bits = max(abs(int(value)).bit_length() for value in kernel)
    assert output_bits > 3 * input_bits


if __name__ == '__main__':
    check_duality_and_residual_quotient()
    check_fixed_chart_transition()
    check_rank_one_height_obstruction()
    print('Note 1709 checks passed: saturated duality and height obstruction.')
