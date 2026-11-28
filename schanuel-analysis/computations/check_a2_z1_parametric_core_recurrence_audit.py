"""Audit the period-four parametric core recurrence without extrapolation."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_defect_extension.py"

spec = importlib.util.spec_from_file_location("support_age", SOURCE)
support_age = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(support_age)
two_sided = support_age.two_sided
K = range(3)

KAPPA = {0: 94, 1: 91, 2: 91, 3: 90}
D = {0: 88, 1: 88, 2: 87, 3: 88}


def assignment_base(core_order: int, state):
    return two_sided.scipy_optimum(
        support_age.generalized_costs(core_order, state)[2]
    )


def column_moment(core_order: int, state) -> int:
    return sum(m for m, _ in support_age.generalized_columns(core_order, state))


def top_block(core_order: int) -> int:
    rows = [(j, a) for j in range(4) for a in K]
    columns = [(core_order + 4 + t, k) for t in range(4) for k in K]
    costs = [
        [
            j * m
            if support_age.expanded.bit(m, a)
            & support_age.expanded.bit(j, k)
            else None
            for m, k in columns
        ]
        for j, a in rows
    ]
    value = two_sided.scipy_optimum(costs)
    assert value is not None
    return value


def check_top_formula() -> None:
    # For r=rho+4n every supported top-block edge gains 4nj.  A perfect
    # matching uses three copies of each j, hence gains 4n*3*(0+1+2+3)=72n.
    assert 3 * sum(range(4)) == 18
    for rho in range(4):
        base_r = rho + 4
        assert top_block(base_r) - 18 * base_r == KAPPA[rho]
        for n in range(1, 4):
            r = base_r + 4 * n
            assert top_block(r) == 18 * r + KAPPA[rho]


def check_dual_interior_lift(core_order: int, state) -> None:
    rows, columns, costs = support_age.generalized_costs(core_order, state)
    dual = two_sided.robust_dual(costs)
    if dual is None:
        return
    optimum, u, v = dual
    assert optimum == sum(u) + sum(v)

    new_rows, new_columns, new_costs = support_age.generalized_costs(
        core_order + 4, state
    )
    new_row_index = {row: i for i, row in enumerate(new_rows)}
    new_column_index = {column: i for i, column in enumerate(new_columns)}

    # The old/old interior of the lifted dual is exact.  Only the 12 top
    # rows and 12 new high columns remain in the boundary extension LP.
    for i, (j, a) in enumerate(rows):
        ii = new_row_index[(j + 4, a)]
        for q, (m, k) in enumerate(columns):
            if costs[i][q] is None:
                continue
            qq = new_column_index[(m, k)]
            assert new_costs[ii][qq] is not None
            assert u[i] + v[q] + 4 * m <= new_costs[ii][qq]
    assert sum(u) + sum(v[q] + 4 * m for q, (m, _) in enumerate(columns)) \
        == optimum + 4 * column_moment(core_order, state)


def check_conditional_gamma_periodicity() -> None:
    # Q(r+4)-Q(r)=48r+72 and S_target=S_source+12r+M.  The core constants
    # cancel between source and target, leaving identically zero.
    for r in range(1, 25):
        for source_moment in (0, 17, 103):
            for completion_moment in (0, 11, 59):
                target_moment = source_moment + 12 * r + completion_moment
                q_difference = 6 * (r + 4) * (r + 3) - 6 * r * (r - 1)
                difference = (
                    4 * source_moment
                    + q_difference
                    + 4 * completion_moment
                    - 4 * target_moment
                    - 72
                )
                assert difference == 0


def audit_recurrence(last_order: int) -> None:
    family = sorted(support_age.finite_closure()[0], key=repr)
    assert len(family) == 119
    activations = []
    for r in range(11, last_order + 1):
        residuals = Counter()
        singular_pairs = 0
        for state in family:
            old = assignment_base(r, state)
            new = assignment_base(r + 4, state)
            if old is None or new is None:
                singular_pairs += 1
                activations.append((r, state, old, new))
                continue
            residual = new - old - 4 * column_moment(r, state) - 18 * r
            residuals[residual] += 1
            check_dual_interior_lift(r, state)
        assert residuals == Counter({D[r % 4]: 119 - singular_pairs})
        expected_singular = 5 if r == 13 else 0
        assert singular_pairs == expected_singular
        print(r, dict(residuals), "singular_pairs", singular_pairs)

    expected_activations = {
        ((), ((3, 0), (4, 0), (5, 0))),
        (((2, 1),), ((3, 0), (3, 1), (4, 0), (5, 0))),
        (((2, 1),), ((3, 0), (3, 2), (4, 0), (5, 0))),
        (((2, 2),), ((3, 0), (3, 1), (4, 0), (5, 0))),
        (((2, 2),), ((3, 0), (3, 2), (4, 0), (5, 0))),
    }
    if last_order >= 13:
        assert {state for r, state, old, new in activations if r == 13} \
            == expected_activations
        assert all(old is None and new is not None for r, _, old, new in activations)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--full",
        action="store_true",
        help="extend the finite recurrence audit from r<=18 to r<=22",
    )
    args = parser.parse_args()
    check_top_formula()
    check_conditional_gamma_periodicity()
    audit_recurrence(22 if args.full else 18)
    print("parametric core recurrence audit: PASS")


if __name__ == "__main__":
    main()
