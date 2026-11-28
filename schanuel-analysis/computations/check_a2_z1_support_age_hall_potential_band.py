"""Exact Hall ages and a finite audit of the candidate dual boundary band."""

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

ROW_TYPES = [(q, a) for q in range(4) for a in range(3)]
COL_TYPES = [(q, k) for q in range(4) for k in range(3)]
BASE_ORDER = {0: 8, 1: 9, 2: 10, 3: 7}


def type_neighbourhoods():
    return [
        {
            h
            for h, (t, k) in enumerate(COL_TYPES)
            if support_age.expanded.bit(t, a)
            & support_age.expanded.bit(q, k)
        }
        for q, a in ROW_TYPES
    ]


NEIGHBOURS = type_neighbourhoods()


def counts(core_order: int, state):
    rows, columns, _ = support_age.generalized_costs(core_order, state)
    row_counts = Counter((j % 4, a) for j, a in rows)
    column_counts = Counter((m % 4, k) for m, k in columns)
    return row_counts, column_counts


def hall_age(state, rho: int):
    """Minimal n>=0 for feasibility at r=BASE_ORDER[rho]+4n."""
    r0 = BASE_ORDER[rho]
    row_counts, column_counts = counts(r0, state)
    required_age = 0
    witnesses = []
    for mask in range(1, 1 << 12):
        row_set = [i for i in range(12) if mask & (1 << i)]
        neighbourhood = set().union(*(NEIGHBOURS[i] for i in row_set))
        defect = (
            sum(column_counts[COL_TYPES[j]] for j in neighbourhood)
            - sum(row_counts[ROW_TYPES[i]] for i in row_set)
        )
        slope = len(neighbourhood) - len(row_set)
        assert slope >= 0
        if slope == 0:
            assert defect >= 0
            age = 0
        else:
            age = max(0, (-defect + slope - 1) // slope)
        record = (mask, tuple(sorted(neighbourhood)), defect, slope)
        if age > required_age:
            required_age = age
            witnesses = [record]
        elif age == required_age and age:
            witnesses.append(record)
    return required_age, witnesses


def check_hall_ages(family) -> None:
    distribution = Counter()
    hard = []
    for state in family:
        for rho in range(4):
            age, witnesses = hall_age(state, rho)
            distribution[(rho, age)] += 1
            if age == 2:
                hard.append((state, rho, witnesses))

            # Hall's theorem for duplicated type vertices says these type-set
            # inequalities are necessary and sufficient.  Direct assignments
            # merely check the transcription at the last failure/first success.
            r0 = BASE_ORDER[rho]
            if age:
                assert two_sided.scipy_optimum(
                    support_age.generalized_costs(r0 + 4 * (age - 1), state)[2]
                ) is None
            assert two_sided.scipy_optimum(
                support_age.generalized_costs(r0 + 4 * age, state)[2]
            ) is not None

    assert distribution == Counter(
        {
            (0, 0): 119,
            (1, 0): 82,
            (1, 1): 32,
            (1, 2): 5,
            (2, 0): 114,
            (2, 1): 5,
            (3, 0): 114,
            (3, 1): 5,
        }
    )
    assert len(hard) == 5
    expected = {
        ((), ((3, 0), (4, 0), (5, 0))),
        (((2, 1),), ((3, 0), (3, 1), (4, 0), (5, 0))),
        (((2, 1),), ((3, 0), (3, 2), (4, 0), (5, 0))),
        (((2, 2),), ((3, 0), (3, 1), (4, 0), (5, 0))),
        (((2, 2),), ((3, 0), (3, 2), (4, 0), (5, 0))),
    }
    assert {state for state, _, _ in hard} == expected
    for _, rho, witnesses in hard:
        assert rho == 1
        # mask 7 is all three row labels with residue zero.  Its neighbours
        # are the four residue classes with column label zero.
        assert (7, (0, 3, 6, 9), -2, 1) in witnesses
    print("Hall age distribution:", sorted(distribution.items()))


TEMPLATES = {
    0: (
        20,
        ((0, 0, -3), (0, 1, -1), (0, 2, -1)),
        ((-1, 0, 1), (0, 0, 1), (0, 2, -2)),
        (4, 4, 4, 9, 9, 9, 13, 14, 13, 17, 19, 19),
        (-5, -5, -5, -4, -4, -4, -4, -3, -1, -4, -2, 0),
    ),
    1: (
        19,
        ((0, 0, 1), (0, 1, -1), (0, 2, -1), (1, 0, 1)),
        ((-1, 0, 1), (0, 0, -1), (0, 1, -1), (0, 2, -1)),
        (0, 4, 4, 7, 9, 9, 14, 14, 14, 17, 17, 19),
        (-6, -5, -6, -4, -4, -4, -4, -3, -2, 0, 0, 0),
    ),
    2: (
        19,
        (
            (0, 0, 1), (0, 1, 2), (0, 2, -1), (1, 0, 1),
            (1, 1, 2), (1, 2, 1), (2, 0, 1),
        ),
        (
            (-2, 1, -1), (-1, 0, -1), (-1, 1, -1),
            (-1, 2, -1), (0, 0, -2), (0, 1, -2), (0, 2, -2),
        ),
        (0, 0, 4, 6, 7, 8, 12, 14, 14, 18, 18, 18),
        (-6, -6, -6, -4, -3, -4, 0, 0, 0, 0, 0, 0),
    ),
    3: (
        19,
        ((1, 2, 1),),
        ((0, 1, -1), (0, 2, -2)),
        (3, 3, 3, 8, 8, 8, 13, 13, 14, 18, 18, 18),
        (-6, -6, -6, -3, -3, -3, -3, -2, -1, -3, -1, 0),
    ),
}


def observed_template(core_order: int, state):
    rows, columns, costs = support_age.generalized_costs(core_order, state)
    new_rows, new_columns, new_costs = support_age.generalized_costs(
        core_order + 4, state
    )
    old = two_sided.robust_dual(costs)
    new = two_sided.robust_dual(new_costs)
    assert old is not None and new is not None
    u = dict(zip(rows, old[1]))
    v = dict(zip(columns, old[2]))
    new_u = dict(zip(new_rows, new[1]))
    new_v = dict(zip(new_columns, new[2]))
    raw_shifts = [new_u[(j + 4, a)] - value for (j, a), value in u.items()]
    gauge = Counter(raw_shifts).most_common(1)[0][0]
    row_error = tuple(
        sorted(
            (j, a, new_u[(j + 4, a)] - value - gauge)
            for (j, a), value in u.items()
            if new_u[(j + 4, a)] - value - gauge
        )
    )
    column_error = tuple(
        sorted(
            (m - (core_order + 3), k, new_v[(m, k)] - value - 4 * m + gauge)
            for (m, k), value in v.items()
            if new_v[(m, k)] - value - 4 * m + gauge
        )
    )
    top = tuple(
        new_u[(j, a)] - j * core_order for j in range(4) for a in range(3)
    )
    high = tuple(
        new_v[(m, k)]
        for m in range(core_order + 4, core_order + 8)
        for k in range(3)
    )
    return gauge - 4 * core_order, row_error, column_error, top, high


def check_potential_band(family) -> None:
    # One first-stable order per residue and the following residue cycle.
    # This is deliberately a finite template audit, not an induction proof.
    for core_order in range(14, 22):
        expected = TEMPLATES[core_order % 4]
        patterns = Counter(observed_template(core_order, state) for state in family)
        assert patterns == Counter({expected: 119})
        print("potential template", core_order, "states", 119)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--potentials", action="store_true",
        help="also run the slower finite canonical-potential template audit",
    )
    args = parser.parse_args()
    family = sorted(support_age.finite_closure()[0], key=repr)
    assert len(family) == 119
    check_hall_ages(family)
    if args.potentials:
        check_potential_band(family)
    print("support-age Hall/potential-band audit: PASS")


if __name__ == "__main__":
    main()
