"""Exact coefficient growth of [X]+[1] in 2-typical Witt coordinates."""

from math import log


def trim(polynomial: list[int]) -> list[int]:
    while len(polynomial) > 1 and polynomial[-1] == 0:
        polynomial.pop()
    return polynomial


def add(left: list[int], right: list[int]) -> list[int]:
    result = [0] * max(len(left), len(right))
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    return trim(result)


def scale(polynomial: list[int], scalar: int) -> list[int]:
    return trim([scalar * value for value in polynomial])


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            result[i + j] += left_value * right_value
    return trim(result)


def power(polynomial: list[int], exponent: int) -> list[int]:
    result = [1]
    base = polynomial
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent //= 2
        if exponent:
            base = multiply(base, base)
    return result


def main() -> None:
    coordinates = [[1, 1]]
    for level in range(1, 9):
        ghost = [0] * (2**level + 1)
        ghost[0] = 1
        ghost[2**level] = 1

        previous = [0]
        for index in range(level):
            previous = add(
                previous,
                scale(
                    power(coordinates[index], 2 ** (level - index)),
                    2**index,
                ),
            )

        numerator = add(ghost, scale(previous, -1))
        divisor = 2**level
        assert all(coefficient % divisor == 0 for coefficient in numerator)
        coordinate = trim(
            [coefficient // divisor for coefficient in numerator]
        )
        coordinates.append(coordinate)

        maximum = max(abs(value) for value in coordinate)
        nonzero = sum(value != 0 for value in coordinate)
        height = log(maximum) if maximum > 1 else 0.0
        finite_gain = level * log(2)

        lower_bound_numerator = 2 ** (2**level) - 2
        assert maximum * (2**level - 1) * 2**level >= lower_bound_numerator

        print(
            f"n={level}: degree={len(coordinate)-1}, terms={nonzero}, "
            f"log-height={height:.6f}, finite-gain={finite_gain:.6f}, "
            f"ratio={height/finite_gain:.6f}"
        )

    print("PASS: fixed-prime Witt tower has supercritical height growth")


if __name__ == "__main__":
    main()
