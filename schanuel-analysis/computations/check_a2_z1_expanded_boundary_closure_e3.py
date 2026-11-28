"""Low-memory exact audit of the m=3,4,5 boundary window through excess 3."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-EXPANDED-BOUNDARY-CLOSURE-E3.md"


def bit(t: int, order: int) -> int:
    return (1, t & 1, (t * (t - 1) // 2) & 1)[order]


def valuation(poly: int) -> int:
    return (poly & -poly).bit_length() - 1


def multiply(left: int, right: int, precision: int) -> int:
    answer = 0
    mask = (1 << precision) - 1
    while right:
        low = right & -right
        answer ^= left << (low.bit_length() - 1)
        right ^= low
    return answer & mask


def unit_inverse(unit: int, precision: int) -> int:
    """Inverse of an odd F2 power series modulo q**precision."""
    assert unit & 1
    inverse = 1
    known = 1
    while known < precision:
        known = min(2 * known, precision)
        # In characteristic two, f*g^2 is the Newton lift of g: if
        # f*g=1+e then f*(f*g^2)=(1+e)^2=1+e^2.
        inverse = multiply(unit, multiply(inverse, inverse, known), known)
    assert multiply(unit, inverse, precision) == 1
    return inverse


def quotient(dividend: int, divisor: int, precision: int) -> int:
    """DVR quotient when v(dividend) >= v(divisor), modulo q**precision."""
    shift = valuation(divisor)
    assert valuation(dividend) >= shift
    unit = divisor >> shift
    available = precision - shift
    return multiply(dividend >> shift, unit_inverse(unit, available), available)


def determinant_order(matrix: list[list[int]], precision: int) -> int | None:
    """Valuation over F2[[q]], exact if the answer is below precision."""
    rows = [row[:] for row in matrix]
    size = len(rows)
    mask = (1 << precision) - 1
    total = 0
    for pivot_index in range(size):
        candidates = [
            (valuation(rows[i][j]), i, j)
            for i in range(pivot_index, size)
            for j in range(pivot_index, size)
            if rows[i][j]
        ]
        if not candidates:
            return None
        pivot_value, pivot_row, pivot_column = min(candidates)
        if total + pivot_value >= precision:
            return None
        rows[pivot_index], rows[pivot_row] = rows[pivot_row], rows[pivot_index]
        for row in rows:
            row[pivot_index], row[pivot_column] = row[pivot_column], row[pivot_index]

        pivot = rows[pivot_index][pivot_index]
        for i in range(pivot_index + 1, size):
            entry = rows[i][pivot_index]
            if not entry:
                continue
            factor = quotient(entry, pivot, precision)
            for j in range(pivot_index, size):
                rows[i][j] ^= multiply(factor, rows[pivot_index][j], precision)
                rows[i][j] &= mask
            assert rows[i][pivot_index] == 0
        total += pivot_value
        if pivot_value:
            for j in range(pivot_index, size):
                rows[pivot_index][j] >>= pivot_value
    return total


def hasse_matrix(row_groups: range, columns: list[tuple[int, int]], precision: int):
    mask = (1 << precision) - 1
    return [
        [
            ((1 << (j * m)) & mask) if bit(m, a) & bit(j, k) else 0
            for m, k in columns
        ]
        for j in row_groups
        for a in range(3)
    ]


def assignment_potentials(costs: list[list[int | None]]):
    """Hungarian dual potentials u_i+v_j<=c_ij and the exact optimum."""
    size = len(costs)
    infinity = 10**12
    u = [0] * (size + 1)
    v = [0] * (size + 1)
    p = [0] * (size + 1)
    way = [0] * (size + 1)
    for i in range(1, size + 1):
        p[0] = i
        minimum = [infinity] * (size + 1)
        used = [False] * (size + 1)
        j0 = 0
        while True:
            used[j0] = True
            i0 = p[j0]
            delta, j1 = infinity, 0
            for j in range(1, size + 1):
                if used[j]:
                    continue
                entry = costs[i0 - 1][j - 1]
                current = infinity if entry is None else entry - u[i0] - v[j]
                if current < minimum[j]:
                    minimum[j], way[j] = current, j0
                if minimum[j] < delta:
                    delta, j1 = minimum[j], j
            if delta == infinity:
                return None
            for j in range(size + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minimum[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    optimum = -v[0]
    assert optimum == sum(u[1:]) + sum(v[1:])
    return optimum, u[1:], v[1:]


def hasse_determinant_order(
    row_groups: range, columns: list[tuple[int, int]], residual_precision: int = 64
) -> int | None:
    labels = [(j, a) for j in row_groups for a in range(3)]
    costs = [
        [j * m if bit(m, a) & bit(j, k) else None for m, k in columns]
        for j, a in labels
    ]
    dual = assignment_potentials(costs)
    if dual is None:
        return None
    optimum, row_potentials, column_potentials = dual
    reduced = []
    for i, row in enumerate(costs):
        reduced_row = []
        for j, entry in enumerate(row):
            if entry is None:
                reduced_row.append(0)
            else:
                exponent = entry - row_potentials[i] - column_potentials[j]
                assert exponent >= 0
                reduced_row.append(
                    (1 << exponent) if exponent < residual_precision else 0
                )
        reduced.append(reduced_row)
    residual = determinant_order(reduced, residual_precision)
    return None if residual is None else optimum + residual


def assignment_lower_bound(row_groups: range, columns: list[tuple[int, int]]):
    labels = [(j, a) for j in row_groups for a in range(3)]
    costs = [
        [j * m if bit(m, a) & bit(j, k) else None for m, k in columns]
        for j, a in labels
    ]
    dual = assignment_potentials(costs)
    return None if dual is None else dual[0]


BASE = [(m, k) for m in range(3) for k in range(3)]
WINDOW = [(m, k) for m in range(3, 6) for k in range(3)]
STATES = tuple(combinations(WINDOW, 3))


def mu(total_order: int) -> int:
    return total_order * (total_order - 1) * (total_order - 2) // 2 + total_order + 7


def records(core_order: int, excess: int = 3):
    total_order = core_order + 4
    answer = []
    for state in STATES:
        boundary = hasse_determinant_order(
            range(core_order, core_order + 4), BASE + list(state)
        )
        complement = [column for column in WINDOW if column not in state]
        complement += [
            (m, k)
            for m in range(6, total_order)
            for k in range(3)
        ]
        core = hasse_determinant_order(range(core_order), complement)
        if boundary is None or core is None:
            boundary_lb = assignment_lower_bound(
                range(core_order, core_order + 4), BASE + list(state)
            )
            core_lb = assignment_lower_bound(range(core_order), complement)
            if boundary_lb is not None and core_lb is not None:
                # A missing result means cancellation through all 64 retained
                # residual degrees in at least one factor.
                assert boundary_lb + core_lb + 64 > mu(total_order) + excess
        if boundary is not None and core is not None:
            answer.append((boundary + core - mu(total_order), state, boundary, core))
    return sorted(answer)


EXPECTED = {
    7: [
        (0, ((3, 0), (3, 1), (4, 0))),
        (0, ((3, 0), (3, 1), (4, 1))),
        (0, ((3, 0), (3, 1), (4, 2))),
        (1, ((3, 1), (3, 2), (4, 0))),
        (1, ((3, 1), (3, 2), (4, 1))),
        (1, ((3, 1), (3, 2), (4, 2))),
        (3, ((3, 0), (3, 1), (5, 0))),
        (3, ((3, 0), (3, 1), (5, 1))),
        (3, ((3, 0), (3, 1), (5, 2))),
        (3, ((3, 0), (3, 2), (4, 0))),
        (3, ((3, 0), (3, 2), (4, 1))),
        (3, ((3, 0), (3, 2), (4, 2))),
        (3, ((3, 0), (4, 0), (5, 1))),
        (3, ((3, 0), (4, 1), (5, 1))),
        (3, ((3, 0), (4, 2), (5, 1))),
        (3, ((3, 1), (4, 0), (5, 1))),
        (3, ((3, 1), (4, 1), (5, 1))),
        (3, ((3, 1), (4, 2), (5, 1))),
        (3, ((3, 2), (4, 0), (5, 1))),
        (3, ((3, 2), (4, 1), (5, 1))),
        (3, ((3, 2), (4, 2), (5, 1))),
    ],
    8: [
        (0, ((3, 0), (3, 1), (4, 0))),
        (1, ((3, 0), (3, 2), (4, 0))),
        (3, ((3, 0), (3, 1), (5, 0))),
        (3, ((3, 0), (4, 0), (5, 0))),
        (3, ((3, 1), (3, 2), (4, 0))),
    ],
    9: [
        (0, ((3, 1), (3, 2), (4, 1))),
        (3, ((3, 0), (3, 1), (4, 1))),
        (3, ((3, 0), (3, 2), (4, 1))),
        (3, ((3, 1), (3, 2), (5, 1))),
        (3, ((3, 1), (4, 1), (5, 1))),
    ],
    10: [
        (0, ((3, 1), (3, 2), (4, 2))),
        (1, ((3, 0), (3, 2), (4, 2))),
        (3, ((3, 1), (3, 2), (4, 0))),
        (3, ((3, 1), (3, 2), (5, 2))),
        (3, ((3, 2), (4, 2), (5, 0))),
    ],
}


def near_signature(core_order: int):
    return [(excess, state) for excess, state, _, _ in records(core_order) if excess <= 3]


def check_first_closed_cycle() -> None:
    packet_counts = {}
    for core_order in range(7, 11):
        left_records = [record for record in records(core_order) if record[0] <= 3]
        right_records = [record for record in records(core_order + 4) if record[0] <= 3]
        assert [(x[0], x[1]) for x in left_records] == EXPECTED[core_order]
        assert [(x[0], x[1]) for x in right_records] == EXPECTED[core_order]
        right_by_state = {record[1]: record for record in right_records}
        for excess, state, boundary, core in left_records:
            right = right_by_state[state]
            boundary_increment = 4 * sum(m for m, _ in BASE + list(state))
            assert right[2] - boundary == boundary_increment
            assert right[0] == excess
            assert right[3] - core == mu(core_order + 8) - mu(core_order + 4) - boundary_increment
        counts = tuple(
            sum(record[0] == e for record in left_records) for e in range(4)
        )
        packet_counts[core_order] = counts
    assert packet_counts == {
        7: (3, 3, 0, 15),
        8: (1, 1, 0, 3),
        9: (1, 0, 0, 4),
        10: (1, 1, 0, 3),
    }


def check_preperiod_counterexample() -> None:
    old = set(near_signature(6))
    new = set(near_signature(10))
    entrant = (3, ((3, 1), (3, 2), (4, 0)))
    assert entrant not in old
    assert entrant in new


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "first full residue cycle r=7,8,9,10 -> r+4     EXACT FINITE CLOSURE",
        "preperiod transition r=6 -> 10                  NOT CLOSED",
        "all-order ExpandedBoundaryClosure(3)            OPEN",
        "BinaryDoubleHasseStrictness                      OPEN",
        "Schanuel                                         NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_first_closed_cycle()
    check_preperiod_counterexample()
    check_report_contract()
    print(
        "A2 expanded boundary e=3 passed: exact m=3,4,5 states close on "
        "the first stable residue cycle r=7..10 -> r+4; all-order closure open."
    )


if __name__ == "__main__":
    main()
