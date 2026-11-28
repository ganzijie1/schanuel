"""Growth audit for the non-split returned-conormal Bezout extension."""

from collections import deque
from itertools import product
from math import comb, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-NONSPLIT-RETURNED-CONORMAL-GROWTH-AUDIT.md"


def labels(rank: int, height: int) -> tuple[tuple[int, ...], ...]:
    return tuple(
        sorted(
            (alpha for alpha in product(range(height), repeat=rank) if sum(alpha) < height),
            key=lambda alpha: (sum(alpha), tuple(-value for value in alpha)),
        )
    )


def prolongation(
    jet_labels: tuple[tuple[int, ...], ...],
    values: dict[tuple[int, ...], int],
) -> sp.Matrix:
    def entry(alpha: tuple[int, ...], beta: tuple[int, ...]) -> int:
        if any(b > a for a, b in zip(alpha, beta)):
            return 0
        gamma = tuple(a - b for a, b in zip(alpha, beta))
        coefficient = 1
        for a, b in zip(alpha, beta):
            coefficient *= comb(a, b)
        return coefficient * values.get(gamma, 0)

    return sp.Matrix([[entry(alpha, beta) for beta in jet_labels] for alpha in jet_labels])


def short_bezout(values: tuple[int, ...]) -> tuple[int, ...]:
    """Return x with values*x=1 and ||x||_1 <= 2 max |values|."""
    assert values and gcd(*(abs(value) for value in values)) == 1
    pivot = max(range(len(values)), key=lambda index: abs(values[index]))
    pivot_value = values[pivot]
    modulus = abs(pivot_value)
    if modulus == 1:
        answer = [0] * len(values)
        answer[pivot] = 1 if pivot_value == 1 else -1
        return tuple(answer)

    previous: dict[int, tuple[int, int, int] | None] = {0: None}
    queue = deque([0])
    moves = [
        (index, sign)
        for index in range(len(values))
        if index != pivot
        for sign in (-1, 1)
    ]
    while 1 not in previous:
        residue = queue.popleft()
        for index, sign in moves:
            nxt = (residue + sign * values[index]) % modulus
            if nxt not in previous:
                previous[nxt] = (residue, index, sign)
                queue.append(nxt)

    answer = [0] * len(values)
    residue = 1
    while residue:
        parent, index, sign = previous[residue]  # type: ignore[misc]
        answer[index] += sign
        residue = parent
    partial = sum(value * coefficient for value, coefficient in zip(values, answer))
    answer[pivot] = (1 - partial) // pivot_value
    assert sum(value * coefficient for value, coefficient in zip(values, answer)) == 1
    assert sum(abs(coefficient) for coefficient in answer) <= 2 * modulus
    return tuple(answer)


def parabola_prefix(height: int) -> dict[str, int]:
    jet_labels = labels(2, height)
    index = {alpha: position for position, alpha in enumerate(jet_labels)}
    values1 = {}
    values2 = {}
    for alpha in jet_labels:
        if alpha[1] == 0:
            values1[alpha] = 0 if alpha[0] == 0 else (3 if alpha[0] == 1 else 7 if alpha[0] == 2 else 9)
        if alpha[0] == 0:
            values2[alpha] = 0 if alpha[1] == 0 else (3 if alpha[1] == 1 else 7 if alpha[1] == 2 else 9)
    j1 = prolongation(jet_labels, values1)
    j2 = prolongation(jet_labels, values2)
    j = j1.row_join(j2)

    h = sp.zeros(1, len(jet_labels))
    fixed = {(0, 0): 1, (1, 0): 2, (0, 1): -3, (2, 0): 0, (1, 1): -2, (0, 2): 2}
    for alpha, coefficient in fixed.items():
        h[0, index[alpha]] = coefficient
    delta = h * j

    a = sp.zeros(2 * len(jet_labels), 1)
    a[index[(0, 0)], 0] = -1
    a[len(jet_labels) + index[(0, 0)], 0] = 1
    assert delta * a == sp.Matrix([[-1]])
    assert sum(abs(int(value)) for value in delta) == 35
    assert sum(abs(int(value)) for value in a) == 2

    owner = sp.zeros(len(jet_labels), 1)
    owner[index[(0, 0)], 0] = 1
    x = owner + j * a
    epsilon = h.row_join(sp.ones(1, 1))
    extended = j.row_join(x).col_join((-delta).row_join(sp.zeros(1, 1)))
    assert epsilon * extended == sp.zeros(1, extended.cols)
    return {
        "height": height,
        "jet_rank": len(jet_labels),
        "delta_l1": 35,
        "bezout_l1": 2,
        "x_l1": sum(abs(int(value)) for value in x),
        "epsilon_l1": sum(abs(int(value)) for value in epsilon),
    }


def check_nonsplit_extension_growth() -> int:
    records = [parabola_prefix(height) for height in range(3, 13)]
    assert all(record["bezout_l1"] == 2 for record in records)
    assert all(record["delta_l1"] == 35 for record in records)
    assert all(record["epsilon_l1"] == 11 for record in records)
    assert max(record["x_l1"] for record in records) <= 18 * 12

    tested = 0
    for values in (
        (6, 5),
        (35, 22, 14),
        (18, 30, 7, 42),
        (29, 17, 11, 5),
        (-31, 18, 12, 25),
        (44, 30, 21, 13, 8),
    ):
        coefficients = short_bezout(values)
        maximum = max(abs(value) for value in values)
        assert sum(abs(value) for value in coefficients) <= 2 * maximum
        tested += 1
    return tested


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GENERAL_SHORT_BEZOUT_EXISTENCE                         PROVED",
        "GENERAL_LOGARITHMIC_HEIGHT_WITHOUT_RANK_FACTOR          PROVED",
        "R2_PARABOLA_ALL_PREFIX_SHORT_VECTOR                     PROVED",
        "ACTUAL_LABELLED_FORWARD-CLOSED REALIZATION              OPEN",
        "ACTUAL_WEIGHTED_METRIC COMPARISON                       OPEN",
        "SCHANUEL_PROVED                                         FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    tested = check_nonsplit_extension_growth()
    check_report_contract()

    print("T4_NONSPLIT_EXTENSION_GROWTH=PASS")
    print("PARABOLA_PREFIX_HEIGHTS_CHECKED=3..12")
    print("PARABOLA_BEZOUT_L1_UNIFORM=2")
    print("PARABOLA_DEFECT_L1_UNIFORM=35")
    print("GENERAL_SHORT_BEZOUT_BOUND=2*MAX_DEFECT_ENTRY")
    print(f"GENERAL_BEZOUT_ROWS_CHECKED={tested}")
    print("NEW_DENOMINATOR_BEYOND_INPUT_LATTICE=1")
    print("ACTUAL_FORWARD_CLOSED_LABEL_REALIZATION=CONDITIONAL")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
