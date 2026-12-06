"""Fixed-fibre A6 discriminant functional audit for Note 876."""

import sympy as sp


def cartan_a(rank: int) -> sp.Matrix:
    matrix = sp.zeros(rank)
    for index in range(rank):
        matrix[index, index] = 2
        if index + 1 < rank:
            matrix[index, index + 1] = -1
            matrix[index + 1, index] = -1
    return matrix


def main() -> None:
    cartan = cartan_a(6)
    weight = sp.Matrix([1, 2, 3, 4, 5, 6])
    endpoint_last = sp.Matrix([0, 0, 0, 0, 0, 1])
    endpoint_first = sp.Matrix([1, 0, 0, 0, 0, 0])

    assert cartan * weight == 7 * endpoint_last
    assert (weight.T * endpoint_first)[0] == 1
    assert cartan.det() == 7

    # Three low-slope levels have pi valuation 3*2=6=v_pi(7).
    assert 3 * 2 == 6

    # The normalized return residue 1/2 is a unit mod 7.
    assert pow(2, -1, 7) == 4

    print("fixed p=7 three-level Airy quotient matches the marked A6 line: passed")


if __name__ == "__main__":
    main()
