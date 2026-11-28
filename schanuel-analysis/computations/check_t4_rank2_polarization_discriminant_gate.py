from __future__ import annotations

from math import isqrt, sqrt


def det2(matrix: tuple[tuple[int, int], tuple[int, int]]) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def transpose(matrix: tuple[tuple[int, int], tuple[int, int]]):
    return ((matrix[0][0], matrix[1][0]), (matrix[0][1], matrix[1][1]))


def multiply(left, right):
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def lambda_min_symmetric(matrix) -> float:
    trace = matrix[0][0] + matrix[1][1]
    discriminant = (matrix[0][0] - matrix[1][1]) ** 2 + 4 * matrix[0][1] ** 2
    return (trace - sqrt(discriminant)) / 2


def main() -> None:
    checked = 0
    unimodular_checked = 0
    for q11 in range(1, 8):
        for q12 in range(-5, 6):
            for q22 in range(1, 8):
                q = ((q11, q12), (q12, q22))
                owner_discriminant = det2(q)
                if owner_discriminant <= 0:
                    continue
                for c11 in range(-3, 4):
                    for c12 in range(-3, 4):
                        for c21 in range(-3, 4):
                            for c22 in range(-3, 4):
                                c = ((c11, c12), (c21, c22))
                                comparison_det = det2(c)
                                if comparison_det == 0:
                                    continue
                                pullback = multiply(transpose(c), multiply(q, c))
                                expected_det = comparison_det**2 * owner_discriminant
                                assert det2(pullback) == expected_det
                                least = lambda_min_symmetric(pullback)
                                bound = abs(comparison_det) * sqrt(owner_discriminant)
                                assert least <= bound + 1e-12
                                checked += 1
                                if owner_discriminant == 1:
                                    assert least <= abs(comparison_det) + 1e-12
                                    unimodular_checked += 1

    assert checked > 100_000
    assert unimodular_checked > 1_000
    assert isqrt(1) == 1
    print(f"PASS: exact rank-two determinant identity on {checked} cases")
    print(f"PASS: unimodular-owner spectral bound on {unimodular_checked} cases")
    print("T4_RANK2_POLARIZATION_DISCRIMINANT_GATE=PASS")
    print("DISCRIMINANT_REBATE_CONSTRUCTED=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
