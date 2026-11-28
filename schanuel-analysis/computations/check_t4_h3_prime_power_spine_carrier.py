"""Exact low-memory audit of the prime-power spine carrier."""

from math import factorial, lcm, log
from pathlib import Path

from flint import fmpq, fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-PRIME-POWER-SPINE-CARRIER-AUDIT.md"


def primes_up_to(n: int) -> list[int]:
    return [
        p
        for p in range(2, n + 1)
        if all(p % d for d in range(2, int(p**0.5) + 1))
    ]


def prime_powers_up_to(n: int) -> set[int]:
    powers = {1}
    for p in primes_up_to(n):
        q = p
        while q <= n:
            powers.add(q)
            q *= p
    return powers


def base_labels(s: int) -> list[tuple[int, int]]:
    return [(j, r) for j in range(s) for r in range(s) if j + r <= s]


def spine_labels(s: int) -> list[tuple[int, int]]:
    spine_nodes = {s - q for q in prime_powers_up_to(s)}
    return [
        (j, r)
        for j in range(s)
        for r in range(s)
        if j + r <= s or j in spine_nodes
    ]


def exp_column(nrows: int, j: int, r: int) -> list[int]:
    return [
        0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
        for h in range(nrows)
    ]


def endpoint_grade(s: int, labels: list[tuple[int, int]]) -> int:
    nrows = s * s // 2
    hnf = fmpz_mat([exp_column(nrows, *label) for label in labels]).hnf()
    basis = fmpz_mat(
        [[hnf[i, j] for j in range(nrows)] for i in range(nrows)]
    )
    endpoint = fmpz_mat(nrows, 1, [s**h for h in range(nrows)])
    coordinates = basis.transpose().solve(endpoint)
    grade = 1
    for i in range(nrows):
        grade = lcm(grade, int(coordinates[i, 0].denominator))
    return grade


def nearest_integer(q) -> int:
    numerator = int(q.numerator)
    denominator = int(q.denominator)
    if numerator >= 0:
        return (numerator + denominator // 2) // denominator
    return -((-numerator + denominator // 2) // denominator)


def attainable_height(s: int) -> int:
    """Return one certified height, not the minimum height."""
    nrows = s * s // 2
    labels = spine_labels(s)
    rows = [exp_column(nrows, *label) for label in labels]
    hnf, transform = fmpz_mat(rows).hnf(transform=True)
    basis = fmpz_mat(
        [[hnf[i, j] for j in range(nrows)] for i in range(nrows)]
    )
    endpoint = fmpz_mat(nrows, 1, [s**h for h in range(nrows)])
    coordinates = basis.transpose().solve(endpoint)
    assert all(coordinates[i, 0].denominator == 1 for i in range(nrows))

    qcols = len(labels)
    integral_coordinates = fmpz_mat(
        nrows, 1, [int(coordinates[i, 0]) for i in range(nrows)]
    )
    leading_transform = fmpz_mat(
        [[transform[i, j] for j in range(qcols)] for i in range(nrows)]
    )
    coefficient = leading_transform.transpose() * integral_coordinates

    nullity = qcols - nrows
    if nullity:
        kernel = fmpz_mat(
            [
                [transform[nrows + i, j] for j in range(qcols)]
                for i in range(nullity)
            ]
        ).lll()
        gram = kernel * kernel.transpose()
        target = gram.solve(-(kernel * coefficient))
        rounding = fmpz_mat(
            nullity, 1, [nearest_integer(target[i, 0]) for i in range(nullity)]
        )
        coefficient += kernel.transpose() * rounding

        for _ in range(30):
            changed = False
            for i in range(nullity):
                dot = sum(
                    int(kernel[i, j]) * int(coefficient[j, 0])
                    for j in range(qcols)
                )
                norm = sum(int(kernel[i, j]) ** 2 for j in range(qcols))
                step = nearest_integer(fmpq(-dot, norm))
                if step:
                    for j in range(qcols):
                        coefficient[j, 0] += step * kernel[i, j]
                    changed = True
            if not changed:
                break

    matrix = fmpz_mat(rows).transpose()
    assert matrix * coefficient == endpoint
    return max([1] + [abs(int(coefficient[i, 0])) for i in range(qcols)])


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "PRIME_POWER_SPINE_GRADE_s3_TO_s13:          ONE",
        "S13_MINIMAL_TWO_CHANNEL_PAIR:                (6,8)+(12,2)",
        "TOTAL_DEGREE_SUBLINEAR_BAND_OBSTRUCTION:     NOT_APPLICABLE",
        "ALL_s_GRADE_ONE:                             OPEN",
        "SUBQUADRATIC_HEIGHT_AT_HALF_CONTACT:         IMPOSSIBLE_BY_FULL_SQUARE_DUAL",
        "SCHANUEL_PROVED:                             FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    for s in range(3, 14):
        assert endpoint_grade(s, spine_labels(s)) == 1

    # The p=7 spine and the q=1 spine give an exact minimal-cardinality
    # repair of the old width-one carrier at s=13.
    repaired = base_labels(13) + [(6, 8), (12, 2)]
    assert endpoint_grade(13, repaired) == 1

    expected_heights = {3: 1, 4: 6, 5: 13, 6: 505, 7: 3840, 8: 367130}
    for s, expected in expected_heights.items():
        assert attainable_height(s) == expected

    check_report()
    print("PRIME_POWER_SPINE_CARRIER_CHECK: PASS")
    print("GRADE_RANGE: s=3..13, all one")
    print("S13_TWO_CHANNEL_REPAIR: (6,8)+(12,2)")
    for s, height in expected_heights.items():
        print(f"ATTAINED_HEIGHT_s{s}: {height}; log(H)/s^2={log(height)/s**2:.9f}")


if __name__ == "__main__":
    main()
