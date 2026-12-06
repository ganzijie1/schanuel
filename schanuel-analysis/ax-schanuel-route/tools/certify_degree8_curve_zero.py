"""Arb certificate for a degree-eight reciprocal Wronskian sign change."""

from __future__ import annotations

from flint import arb, arb_mat, ctx

try:
    from .search_reciprocal_ferrers_order_exact import corrected_column
except ImportError:
    from search_reciprocal_ferrers_order_exact import corrected_column


def evaluate(polynomial, x_value, y_value):
    x_powers = [arb(1)]
    y_powers = [arb(1)]
    for _ in range(max((a for a, _b in polynomial), default=0)):
        x_powers.append(x_powers[-1] * x_value)
    for _ in range(max((b for _a, b in polynomial), default=0)):
        y_powers.append(y_powers[-1] * y_value)
    return sum(
        (coefficient * x_powers[a] * y_powers[b] for (a, b), coefficient in polynomial.items()),
        arb(0),
    )


def determinant_at(columns, numerator: int, denominator: int):
    size = len(columns)
    r_value = arb(numerator) / denominator
    x_value = arb(2).log() * r_value
    y_value = arb(3).log() / r_value
    rows = [
        [evaluate(columns[column][row], x_value, y_value) for column in range(size)]
        for row in range(size)
    ]
    # Point midpoint scalings are positive and only improve conditioning.
    for row in range(size):
        scale = max(abs(value.mid()) for value in rows[row])
        rows[row] = [value / scale for value in rows[row]]
    for column in range(size):
        scale = max(abs(rows[row][column].mid()) for row in range(size))
        for row in range(size):
            rows[row][column] /= scale
    return arb_mat(rows).det()


def main() -> None:
    ctx.dps = 1000
    degree = 8
    pairs = tuple((i, d - i) for d in range(degree + 1) for i in range(d + 1))
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]
    left = determinant_at(columns, 47, 40)
    right = determinant_at(columns, 6, 5)
    assert not left.contains(0) and left > 0
    assert not right.contains(0) and right < 0
    print("degree-eight curve signs: r=47/40 positive; r=6/5 negative")
    print("degree-eight reciprocal Wronskian has a zero in (47/40,6/5)")


if __name__ == "__main__":
    main()
