"""High-precision `r=s/T_d` diagnostic for Note 752."""

from __future__ import annotations

import sys
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from search_reciprocal_ferrers_order_exact import corrected_column  # noqa: E402


def evaluate(polynomial, x_value, y_value):
    return mp.fsum(
        coefficient * x_value**i * y_value**j
        for (i, j), coefficient in polynomial.items()
    )


def ratio(degree: int, scaled_r: mp.mpf) -> mp.mpf:
    counts = tuple(range(degree + 1, 0, -1))
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    within = sum(count * (count - 1) // 2 for count in counts)
    cross = size * (size - 1) // 2 - within
    r_value = scaled_r / cross
    a_value = mp.log(2)
    b_value = mp.log(3)
    x_value = a_value * r_value
    y_value = b_value / r_value
    columns = [corrected_column(i, j, size) for i, j in pairs]
    matrix = mp.matrix(
        [
            [evaluate(columns[col][row], x_value, y_value) for col in range(size)]
            for row in range(size)
        ]
    )
    determinant = abs(mp.det(matrix))
    log_leading = within * mp.log(a_value) + cross * mp.log(b_value)
    log_leading += mp.fsum(
        mp.log(mp.factorial(q)) for count in counts for q in range(1, count)
    )
    log_leading += mp.fsum(
        counts[left] * counts[right] * mp.log(right - left)
        for left in range(len(counts))
        for right in range(left + 1, len(counts))
    )
    log_leading += (within - cross) * mp.log(r_value)
    return mp.exp(mp.log(determinant) - log_leading)


def main() -> None:
    mp.mp.dps = 350
    scales = (mp.mpf("0.05"), mp.mpf("0.2"), mp.mpf("1"))
    last_errors = []
    for scaled_r in scales:
        target = mp.exp(scaled_r / mp.log(3))
        values = []
        for degree in range(2, 7):
            value = ratio(degree, scaled_r)
            values.append(value)
            print(
                f"s={mp.nstr(scaled_r, 3)} d={degree} "
                f"Q={mp.nstr(value, 13)}"
            )
        errors = [abs(value - target) for value in values]
        assert all(errors[index + 1] < errors[index] for index in range(len(errors) - 1))
        last_errors.append(errors[-1])
    assert max(last_errors) < mp.mpf("0.01")
    print("triangle cusp scaling diagnostic: accepted")


if __name__ == "__main__":
    main()

