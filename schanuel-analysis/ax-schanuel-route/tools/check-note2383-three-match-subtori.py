import itertools
import random


def determinant(triple):
    (i0, j0), (i1, j1), (i2, j2) = triple
    u, v = i1 - i0, j1 - j0
    s, t = i2 - i0, j2 - j0
    return u * t - v * s


def signed_power_mod(base, exponent, modulus):
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(pow(base, -1, modulus), -exponent, modulus)


def main():
    # Enumerate genuine three-edge matchings and verify the determinant bound.
    for size in range(3, 10):
        rows = list(itertools.combinations(range(1, size + 1), 3))
        columns = list(itertools.combinations(range(1, size + 1), 3))
        for chosen_rows in rows:
            for chosen_columns in columns:
                for permutation in itertools.permutations(chosen_columns):
                    triple = list(zip(chosen_rows, permutation))
                    assert abs(determinant(triple)) <= (size - 1) ** 2

    # Modular specializations of non-collinear components imply X^D=Y^D=1.
    random.seed(2383)
    for modulus in [5, 7, 11, 13, 17, 25, 49]:
        resonance = [
            (i, j)
            for i in range(0, 24)
            for j in range(0, 24)
            if (pow(2, i, modulus) * pow(3, j, modulus)) % modulus == 1
        ]
        for _ in range(50):
            triple = random.sample(resonance, 3)
            d = determinant(triple)
            if d:
                assert signed_power_mod(2, d, modulus) == 1
                assert signed_power_mod(3, d, modulus) == 1

    # Both geometric types occur already in a small exponent box.
    assert determinant([(1, 1), (2, 2), (3, 3)]) == 0
    assert determinant([(1, 1), (2, 3), (4, 2)]) != 0

    print("note 2383 checks passed")


if __name__ == "__main__":
    main()
