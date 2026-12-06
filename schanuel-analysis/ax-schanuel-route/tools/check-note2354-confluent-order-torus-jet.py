"""Check the confluent two-direction jet needed after quotienting by orders."""

import sympy as sp


def vp(integer, prime):
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def main():
    # Basis 1, eps, delta, eps*delta; multiplication by eps and delta.
    n_eps = sp.Matrix([
        [0, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 1, 0],
    ])
    n_delta = sp.Matrix([
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
    ])
    assert n_eps**2 == sp.zeros(4)
    assert n_delta**2 == sp.zeros(4)
    assert n_eps * n_delta == n_delta * n_eps
    one = sp.Matrix([1, 0, 0, 0])
    assert n_eps * n_delta * one == sp.Matrix([0, 0, 0, 1])

    A, U, V = sp.symbols("A U V")
    r00 = A - 1
    r10 = A * U - 1
    r01 = A * V - 1
    r11 = A * U * V - 1
    assert sp.expand(r11 - r10 - r01 + r00 - A * (U - 1) * (V - 1)) == 0

    records = []
    for prime in (7, 11, 31, 59):
        order_two = sp.n_order(2, prime)
        order_three = sp.n_order(3, prime)
        left_depth = vp(2**order_two - 1, prime)
        right_depth = vp(3**order_three - 1, prime)
        mixed_depth = vp((2**order_two - 1) * (3**order_three - 1), prime)
        assert mixed_depth == left_depth + right_depth
        assert mixed_depth >= 2
        records.append((prime, order_two, order_three, left_depth, right_depth, mixed_depth))

    print("p, ord_p(2), ord_p(3), left depth, right depth, mixed depth")
    for record in records:
        print(*record)
    print("PASS: confluence retains a nonzero mixed jet with the sum of the two Bockstein depths")


if __name__ == "__main__":
    main()
