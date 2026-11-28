"""Exact finite certificates for the period-four boundary condensation."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PERIOD4-BOUNDARY-CONDENSATION.md"
q = sp.symbols("q")
RING = sp.GF(2).poly_ring(q)


def bit(t: int, order: int) -> int:
    return (1, t & 1, (t * (t - 1) // 2) & 1)[order]


def polynomial_order(rows) -> int | None:
    size = len(rows)
    matrix = DomainMatrix(
        [[RING.from_sympy(entry) for entry in row] for row in rows],
        (size, size),
        RING,
    )
    poly = sp.Poly(RING.to_sympy(matrix.det()), q, modulus=2)
    if poly.is_zero:
        return None
    return min(monomial[0] for monomial, _ in poly.terms())


def rows_for(row_groups, columns):
    return [
        [
            q ** (j * m) if bit(m, a) & bit(j, k) else 0
            for m, k in columns
        ]
        for j in row_groups
        for a in range(3)
    ]


def check_shift_and_principal_boundary() -> None:
    # Entrywise shifted-core identity, including the periodic Hasse bits.
    for j in range(12):
        for m in range(12):
            for a in range(3):
                assert bit(m + 4, a) == bit(m, a)
                for k in range(3):
                    left = q ** (j * (m + 4)) * bit(m + 4, a) * bit(j, k)
                    right = q ** (4 * j) * q ** (j * m) * bit(m, a) * bit(j, k)
                    assert sp.expand(left - right) == 0

    principal = [(m, k) for m in range(4) for k in range(3)]
    for n in range(4, 9):
        order = polynomial_order(rows_for(range(n, n + 4), principal))
        assert order == 18 * n + 22
        candidate_increment = 6 * n * n + 12 * n + 16
        principal_increment = 6 * n * (n - 1) + order
        assert principal_increment == candidate_increment + 6


def state_orders(core_order: int):
    base = [(m, k) for m in range(3) for k in range(3)]
    pool = [(m, k) for m in (3, 4) for k in range(3)]
    records = []
    for state in combinations(pool, 3):
        boundary_order = polynomial_order(
            rows_for(range(core_order, core_order + 4), base + list(state))
        )
        if boundary_order is None:
            continue
        complement = [column for column in pool if column not in state]
        complement += [
            (m, k)
            for m in range(5, core_order + 4)
            for k in range(3)
        ]
        core = polynomial_order(rows_for(range(core_order), complement))
        if core is not None:
            records.append((boundary_order + core, boundary_order, core, state))
    return sorted(records)


def check_multistate_packets() -> None:
    order_ten = state_orders(6)
    assert order_ten[0] == (
        377,
        133,
        244,
        ((3, 1), (3, 2), (4, 2)),
    )
    assert order_ten[1][0] == 378

    order_eleven = state_orders(7)
    leading = [record for record in order_eleven if record[0] == 513]
    assert len(leading) == 3
    assert {record[3] for record in leading} == {
        ((3, 0), (3, 1), (4, 0)),
        ((3, 0), (3, 1), (4, 1)),
        ((3, 0), (3, 1), (4, 2)),
    }
    assert all(record[1:3] == (152, 361) for record in leading)
    assert len(leading) % 2 == 1


def check_n5_hall_defect() -> None:
    rows = {(0, 1), (0, 2), (4, 1), (4, 2)}
    neighbors = set()
    for j, a in rows:
        for m in range(5):
            for k in range(3):
                if bit(m, a) & bit(j, k):
                    neighbors.add((m, k))
    assert neighbors == {(1, 0), (2, 0), (3, 0)}
    assert len(neighbors) < len(rows)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "one-state boundary condensation                     REFUTED (gap 6)",
        "total order 11 three-state odd packet               EXACT CERTIFICATE",
        "PeriodFourBoundaryClosure:",
        "all-order finite boundary closure (5.1)             OPEN",
        "Schanuel                                            NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_shift_and_principal_boundary()
    check_multistate_packets()
    check_n5_hall_defect()
    check_report_contract()
    print(
        "A2 period-four boundary condensation passed: principal state is "
        "six powers late, multi-state packets exact, all-order closure open."
    )


if __name__ == "__main__":
    main()
