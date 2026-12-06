from fractions import Fraction
import sys


def add(left, right):
    result = [Fraction(0)] * max(len(left), len(right))
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    return result


def shift(poly):
    return [Fraction(0)] + poly


def scale(poly, value):
    return [value * coefficient for coefficient in poly]


def legendre_values(argument, count):
    values = [Fraction(1), Fraction(argument)]
    for n in range(1, count - 1):
        values.append(
            (
                (2 * n + 1) * argument * values[n]
                - n * values[n - 1]
            )
            / (n + 1)
        )
    return values[:count]


def v2(integer):
    value = 0
    while integer % 2 == 0 and integer:
        integer //= 2
        value += 1
    return value


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    u3 = legendre_values(3, 2 * count + 1)
    u2 = legendre_values(2, 2 * count + 1)
    coefficients = [left * right for left, right in zip(u3, u2)]

    power_sums = [[Fraction(2)], [Fraction(0), Fraction(1)]]
    for n in range(2, 2 * count + 1):
        power_sums.append(
            add(shift(power_sums[n - 1]), scale(shift(power_sums[n - 2]), -1))
        )

    symmetrized = [Fraction(0)] * (count + 1)
    for n, coefficient in enumerate(coefficients):
        for degree, value in enumerate(power_sums[n]):
            if degree <= count:
                symmetrized[degree] += coefficient * value

    print("n denominator_v2 predicted_v2 symmetrized_v2 predicted_symmetrized_v2")
    for n in range(2, count + 1):
        denominator_v2 = v2(u2[n].denominator)
        predicted = n - n.bit_count() - (n % 2)
        symmetrized_v2 = v2(symmetrized[n].denominator)
        predicted_symmetrized = 2 * n - n.bit_count() - 1
        print(n, denominator_v2, predicted, symmetrized_v2, predicted_symmetrized)
        if denominator_v2 != predicted:
            raise SystemExit(f"Legendre denominator mismatch at n={n}")
        if symmetrized_v2 != predicted_symmetrized:
            raise SystemExit(f"Symmetrized denominator mismatch at n={n}")


if __name__ == "__main__":
    main()
