"""Exact checks for the 3-adic point-content obstruction at z=2."""

from math import comb


def mul(a: list[int], b: list[int], modulus: int | None = None) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
            if modulus is not None:
                out[i + j] %= modulus
    return out


def power(a: list[int], n: int, modulus: int | None = None) -> list[int]:
    out = [1]
    while n:
        if n & 1:
            out = mul(out, a, modulus)
        n //= 2
        if n:
            a = mul(a, a, modulus)
    return out


def divided_derivative(a: list[int], order: int) -> list[int]:
    return [a[j] * comb(j, order) for j in range(order, len(a))]


def evaluate(a: list[int], x: int) -> int:
    value = 0
    for coefficient in reversed(a):
        value = value * x + coefficient
    return value


def exact_q(n: int) -> list[int]:
    # V=t^n(t-1)^(2n)(t+1)^n and W=t(t-1)(t+1).
    v = power([0, 1], n)
    v = mul(v, power([-1, 1], 2 * n))
    v = mul(v, power([1, 1], n))
    s = divided_derivative(v, 2 * n)
    return divided_derivative(mul(power([0, -1, 0, 1], n), s), n)


def exact_conic_q(n: int) -> list[int]:
    # The full conic family has V=W^(2n).
    w = [0, -1, 0, 1]
    s = divided_derivative(power(w, 2 * n), 2 * n)
    return divided_derivative(mul(power(w, n), s), n)
def central_coefficient_mod_3(n: int) -> int:
    polynomial = power([1, 1, -1, -1], n, 3)
    return polynomial[n] % 3


def digit_matrices() -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    # F_r=(1-x)^r(1+x)^(2r), for one base-3 digit r.
    f1 = [1, 1, 2, 2]
    digit_polynomials = ([1], f1, mul(f1, f1, 3))
    matrices = []
    for digit, polynomial in enumerate(digit_polynomials):
        matrix = [[0, 0], [0, 0]]
        for carry_in in (0, 1):
            for exponent, coefficient in enumerate(polynomial):
                numerator = carry_in + exponent - digit
                if numerator % 3 == 0 and numerator // 3 in (0, 1):
                    carry_out = numerator // 3
                    matrix[carry_in][carry_out] += coefficient
                    matrix[carry_in][carry_out] %= 3
        matrices.append(tuple(tuple(row) for row in matrix))
    return tuple(matrices)


def step(vector: tuple[int, int], matrix) -> tuple[int, int]:
    return tuple(
        sum(vector[i] * matrix[i][j] for i in (0, 1)) % 3
        for j in (0, 1)
    )


def automaton_value(n: int, matrices) -> int:
    vector = (1, 0)
    while n:
        vector = step(vector, matrices[n % 3])
        n //= 3
    return vector[0]


def main() -> None:
    matrices = digit_matrices()
    assert matrices == (
        ((1, 0), (0, 0)),
        ((1, 0), (1, 2)),
        ((2, 2), (2, 2)),
    )

    reachable = {(1, 0)}
    while True:
        enlarged = reachable | {
            step(vector, matrix) for vector in reachable for matrix in matrices
        }
        if enlarged == reachable:
            break
        reachable = enlarged
    assert reachable == {(1, 0), (2, 0), (1, 1), (2, 2)}
    assert all(vector[0] != 0 for vector in reachable)

    for n in range(1, 21):
        direct = evaluate(exact_q(n), 2) % 3
        central = central_coefficient_mod_3(n)
        automatic = automaton_value(n, matrices)
        assert direct == central == automatic != 0
        assert evaluate(exact_conic_q(n), 3) % 3 == (-1) ** n % 3

    for n in range(10_001):
        assert automaton_value(n, matrices) != 0

    print("PASS: Q_n(2) is nonzero mod 3 for every n by the carry automaton")
    print("PASS: full-conic Q_n(3) equals (-1)^n mod 3")
    print("REACHABLE_STATES:", sorted(reachable))


if __name__ == "__main__":
    main()