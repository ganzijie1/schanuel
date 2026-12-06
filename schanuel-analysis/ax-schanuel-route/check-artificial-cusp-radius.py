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


elliptic_k = math.pi / (2 * agm(1.0, math.sqrt(0.5)))
cover_radius = 12 * elliptic_k**2 / math.pi
assert abs(cover_radius - 13.130637691358857) < 1e-13
assert cover_radius < 15

# Finite coefficient check for the predicted 3-adic and 5-adic slopes.
degree_bound = 120
i3 = [Fraction(0) for _ in range(degree_bound + 1)]
i5 = [Fraction(0) for _ in range(degree_bound + 1)]
for degree in range(1, degree_bound + 1, 2):
    i3[degree] = Fraction(1, degree * 3**degree)
    i5[degree] = Fraction(1, degree * 5**degree)

f = []
for degree in range(degree_bound + 1):
    f.append(
        sum(
            (
                i3[index] * (i3[degree - index] + i5[degree - index])
                for index in range(degree + 1)
            ),
            Fraction(0),
        )
    )

max_denominator_3 = max(-valuation(value, 3) for value in f if value)
max_denominator_5 = max(-valuation(value, 5) for value in f if value)
assert max_denominator_3 >= degree_bound
assert max_denominator_5 >= degree_bound - 1

print(f"K(1/2) = {elliptic_k:.16f}")
print(f"universal-cover radius = {cover_radius:.16f}")
print(f"log(15 / radius) = {math.log(15 / cover_radius):.16f}")
print("finite denominator exponents:", max_denominator_3, max_denominator_5)

