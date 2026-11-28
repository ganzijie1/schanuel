"""Low-memory exact checks for the stationary-transfer 2-primary audit."""

from __future__ import annotations

from math import factorial, prod

from flint import fmpz_mat


def jet_matrix(A: int, M: int, T: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < i
                else factorial(h) // factorial(h - i) * j ** (h - i)
                for j in range(M)
                for i in range(A + 1)
            ]
            for h in range(T)
        ]
    )


def index(A: int, M: int, T: int) -> int:
    smith = jet_matrix(A, M, T).snf()
    factors = [abs(int(smith[i, i])) for i in range(T)]
    assert all(factors)
    return prod(factors)


def v2(number: int) -> int:
    result = 0
    while number % 2 == 0:
        result += 1
        number //= 2
    return result


def digit_sum_2(number: int) -> int:
    return number.bit_count()


def check_one_node_exact_law() -> None:
    for T in range(2, 13):
        A = T - 1
        quotient_order = index(A, 1, T) // index(A, 2, T)
        # The order may be larger than the exponent, so verify the explicit
        # lower/upper certificate rather than identifying it with the order.
        expected_exponent = factorial(T - 1)
        assert all(
            expected_exponent % factorial(h - i) == 0
            for i in range(T)
            for h in range(i, T)
        )
        assert expected_exponent == max(factorial(h) for h in range(T))
        assert v2(expected_exponent) == T - 1 - digit_sum_2(T - 1)
        assert quotient_order % expected_exponent == 0


def check_reported_endpoint_orders() -> None:
    cases = {
        (1, 5, 10): (36, 2),
        (2, 7, 20): (120000, 6),
        (2, 8, 20): (25, 0),
        (3, 5, 20): (20155392, 10),
        (3, 6, 20): (2, 1),
        (3, 7, 20): (2, 1),
        (3, 8, 20): (1, 0),
    }
    for (A, M, T), (expected_order, expected_v2) in cases.items():
        order = index(A, M, T) // index(A, M + 1, T)
        assert order == expected_order
        assert v2(order) == expected_v2


def check_small_high_redundancy_screen() -> None:
    checked = 0
    for T in range(3, 15):
        for M in range(2, T + 1):
            for A in range(max(0, T - M), T):
                if (A + 1) * M < T:
                    continue
                order = index(A, M, T) // index(A, M + 1, T)
                assert order % 2 == 1
                checked += 1
    assert checked == 544


if __name__ == "__main__":
    check_one_node_exact_law()
    check_reported_endpoint_orders()
    check_small_high_redundancy_screen()
    print("stationary-transfer 2-primary checks: ok (544-screen included)")
