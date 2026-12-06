"""Symbolic Witt translation determinant and exponential-section costs."""

from sympy import Poly, diff, expand, factorint, lcm, symbols


def ghost(coordinates, level: int, p: int):
    return sum(
        p**index * coordinates[index] ** (p ** (level - index))
        for index in range(level + 1)
    )


def addition_polynomials(length: int, p: int):
    left = symbols(f"x0:{length}")
    right = symbols(f"y0:{length}")
    result = []
    for level in range(length):
        numerator = ghost(left, level, p) + ghost(right, level, p)
        numerator -= sum(
            p**index * result[index] ** (p ** (level - index))
            for index in range(level)
        )
        result.append(expand(numerator / p**level))
    return left, right, result


def exp_section(levels: int, p: int):
    x = symbols("x")
    coordinates = [x]
    for level in range(1, levels):
        previous = sum(
            p**index
            * coordinates[index] ** (p ** (level - index))
            for index in range(level)
        )
        coordinates.append(expand((p**level * x - previous) / p**level))
    return x, coordinates


def main() -> None:
    left, _, addition = addition_polynomials(4, 2)
    jacobian = [
        [diff(addition[row], left[column]) for column in range(4)]
        for row in range(4)
    ]
    assert all(jacobian[i][i] == 1 for i in range(4))
    assert all(jacobian[i][j] == 0 for i in range(4) for j in range(i + 1, 4))
    print("PASS: length-four Witt translation Jacobian is triangular unipotent")

    x, coordinates = exp_section(7, 2)
    for level, coordinate in enumerate(coordinates):
        polynomial = Poly(coordinate, x)
        denominator = lcm(
            [coefficient.q for coefficient in polynomial.all_coeffs()]
        )
        exponent = factorint(int(denominator)).get(2, 0)
        expected = 0 if level == 0 else 2**level - 1
        assert exponent == expected
        assert polynomial.degree() == 2**level
        print(
            f"n={level}: degree={polynomial.degree()}, "
            f"2-denominator exponent={exponent}"
        )

    print("PASS: ghost-compatible exponential section has exact denominators")


if __name__ == "__main__":
    main()
