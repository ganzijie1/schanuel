import math
import random


def signed_power_mod(base, exponent, modulus):
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(pow(base, -1, modulus), -exponent, modulus)


def resonance(i, j, modulus):
    return (signed_power_mod(2, i, modulus) * signed_power_mod(3, j, modulus)) % modulus


def check_triangle(points, modulus):
    (i0, j0), (i1, j1), (i2, j2) = points
    assert all(resonance(i, j, modulus) == 1 for i, j in points)
    u, v = i1 - i0, j1 - j0
    s, t = i2 - i0, j2 - j0
    determinant = u * t - v * s
    assert pow(2, determinant, modulus) == 1
    assert pow(3, determinant, modulus) == 1
    if determinant:
        common = math.gcd(2 ** abs(determinant) - 1, 3 ** abs(determinant) - 1)
        assert common % modulus == 0
    return determinant


def main():
    # q=5: 2^i 3^j = 1 exactly when i+3j = 0 mod 4.
    points = [(1, 1), (2, 2), (4, 0)]
    determinant = check_triangle(points, 5)
    assert abs(determinant) == 4

    # Generate further genuine triples from the resonance grid.
    random.seed(2378)
    for modulus in [5, 7, 11, 13, 25, 49]:
        grid = [
            (i, j)
            for i in range(0, 18)
            for j in range(0, 18)
            if resonance(i, j, modulus) == 1
        ]
        for _ in range(20):
            points = random.sample(grid, 3)
            check_triangle(points, modulus)

    # Normalized triangle areas in a triangulation add to twice polygon area.
    # The unit M-square split by one diagonal has total normalized area 2 M^2.
    for m in range(1, 20):
        triangles = [((0, 0), (m, 0), (m, m)), ((0, 0), (m, m), (0, m))]
        area_sum = 0
        for (i0, j0), (i1, j1), (i2, j2) in triangles:
            area_sum += abs((i1 - i0) * (j2 - j0) - (j1 - j0) * (i2 - i0))
        assert area_sum == 2 * m * m

    print("note 2378 checks passed")


if __name__ == "__main__":
    main()
