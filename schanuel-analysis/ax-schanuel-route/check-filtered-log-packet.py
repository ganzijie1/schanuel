import math
from fractions import Fraction


def agm(a: float, b: float) -> float:
    for _ in range(20):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def valuation_integer(value: int, prime: int) -> int:
    value = abs(value)
    valuation = 0
    while value and value % prime == 0:
        value //= prime
        valuation += 1
    return valuation


def valuation(value: Fraction, prime: int) -> int:
    return valuation_integer(value.numerator, prime) - valuation_integer(
        value.denominator, prime
    )


def primes(limit: int) -> list[int]:
    result = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in result if prime * prime <= candidate):
            result.append(candidate)
    return result


for prime in primes(47):
    if prime in (2, 3):
        continue
    degree_bound = 3 * prime
    l2 = [Fraction(0) for _ in range(degree_bound + 1)]
    l3 = [Fraction(0) for _ in range(degree_bound + 1)]
    for degree in range(1, degree_bound + 1):
        sign = (-1) ** (degree + 1)
        l2[degree] = Fraction(sign, degree)
        l3[degree] = Fraction(sign * 2**degree, degree)

    f = []
    for degree in range(degree_bound + 1):
        f.append(
            sum(
                (
                    l2[index] * l3[degree - index]
                    for index in range(degree + 1)
                ),
                Fraction(0),
            )
        )

    partial_sum = sum(f[: 3 * prime], Fraction(0))
    assert valuation(partial_sum, prime) == -2
    assert valuation(partial_sum / (3 * prime), prime) == -3

tau_three = Fraction(8, 9)
tau_four_optimistic = Fraction(59, 48)
required_log_radius = 4 * tau_four_optimistic - 3 * tau_three
assert required_log_radius == Fraction(9, 4)

elliptic_k = math.pi / (2 * agm(1.0, math.sqrt(0.5)))
actual_log_radius = math.log(4 * elliptic_k**2 / math.pi)
assert actual_log_radius < float(required_log_radius)

print("optimistic tau_3 =", tau_three)
print("optimistic tau_4 =", tau_four_optimistic)
print("required log-radius =", required_log_radius)
print(f"available log-radius = {actual_log_radius:.16f}")
print("third prime layer verified through p=47")

