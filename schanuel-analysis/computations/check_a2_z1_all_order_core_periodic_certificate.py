"""All-order primal/dual certificate for the 119 generalized core states."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import sympy as sy
from scipy.optimize import linear_sum_assignment


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "computations" / "check_a2_z1_support_age_hall_potential_band.py"
spec = importlib.util.spec_from_file_location("age_band", SOURCE)
age_band = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(age_band)
support_age = age_band.support_age
two_sided = age_band.two_sided

ANCHOR = {0: 16, 1: 17, 2: 14, 3: 15}
D = {0: 88, 1: 88, 2: 87, 3: 88}
POLYNOMIAL_CACHE = set()
QUADRATIC_CACHE = {}

# (removed shifted-old edges, added edges), with columns stored as m-r.
PRIMAL = {
    0: ((
        (4, 0, 3, 0), (4, 1, 1, 0), (6, 1, 3, 2), (7, 1, 1, 2),
    ), (
        (0, 0, 7, 0), (0, 1, 5, 0), (0, 2, 6, 0),
        (1, 0, 7, 1), (1, 1, 5, 1), (1, 2, 6, 1),
        (2, 0, 4, 2), (2, 1, 7, 2), (2, 2, 6, 2),
        (3, 0, 4, 1), (3, 1, 5, 2), (3, 2, 3, 2),
        (4, 0, 4, 0), (4, 1, 3, 0), (6, 1, 1, 2), (7, 1, 1, 0),
    )),
    1: ((
        (4, 1, 2, 0), (4, 2, 1, 0), (6, 0, 3, 2),
    ), (
        (0, 0, 7, 0), (0, 1, 6, 0), (0, 2, 5, 0),
        (1, 0, 7, 1), (1, 1, 6, 1), (1, 2, 5, 1),
        (2, 0, 7, 2), (2, 1, 4, 2), (2, 2, 6, 2),
        (3, 0, 3, 2), (3, 1, 4, 1), (3, 2, 5, 2),
        (4, 1, 4, 0), (4, 2, 2, 0), (6, 0, 1, 0),
    )),
    2: ((
        (4, 2, 1, 0), (6, 1, 3, 2), (6, 2, 1, 2),
    ), (
        (0, 0, 6, 0), (0, 1, 7, 0), (0, 2, 5, 0),
        (1, 0, 6, 1), (1, 1, 7, 1), (1, 2, 5, 1),
        (2, 0, 6, 2), (2, 1, 7, 2), (2, 2, 5, 2),
        (3, 0, 4, 2), (3, 1, 3, 2), (3, 2, 4, 1),
        (4, 2, 4, 0), (6, 1, 1, 2), (6, 2, 1, 0),
    )),
    3: ((
        (4, 0, 1, 0), (6, 2, 3, 2), (7, 0, -1, 2),
        (7, 1, 0, 2), (7, 2, 0, 1),
    ), (
        (0, 0, 5, 0), (0, 1, 6, 0), (0, 2, 7, 0),
        (1, 0, 5, 1), (1, 1, 6, 1), (1, 2, 7, 1),
        (2, 0, 5, 2), (2, 1, 6, 2), (2, 2, 7, 2),
        (3, 0, 3, 2), (3, 1, 4, 2), (3, 2, 4, 1),
        (4, 0, 4, 0), (6, 2, 0, 2), (7, 0, 1, 0),
        (7, 1, 0, 1), (7, 2, -1, 2),
    )),
}

PRIMAL_RHO3_AGE2 = ((
    (4, 0, 1, 0), (6, 2, 3, 2), (7, 0, -1, 2), (7, 2, 0, 2),
), (
    (0, 0, 5, 0), (0, 1, 6, 0), (0, 2, 7, 0),
    (1, 0, 5, 1), (1, 1, 6, 1), (1, 2, 7, 1),
    (2, 0, 5, 2), (2, 1, 6, 2), (2, 2, 7, 2),
    (3, 0, 3, 2), (3, 1, 4, 2), (3, 2, 4, 1),
    (4, 0, 4, 0), (6, 2, 0, 2), (7, 0, 1, 0), (7, 2, -1, 2),
))

AGE2_STATES = {
    ((), ((3, 0), (4, 0), (5, 0))),
    (((2, 1),), ((3, 0), (3, 1), (4, 0), (5, 0))),
    (((2, 1),), ((3, 0), (3, 2), (4, 0), (5, 0))),
    (((2, 2),), ((3, 0), (3, 1), (4, 0), (5, 0))),
    (((2, 2),), ((3, 0), (3, 2), (4, 0), (5, 0))),
}


def optimal_matching(core_order, state):
    rows, columns, costs = support_age.generalized_costs(core_order, state)
    matrix = np.asarray(
        [[two_sided.INF if value is None else value for value in row] for row in costs],
        dtype=np.int64,
    )
    ii, jj = linear_sum_assignment(matrix)
    assert sum(int(matrix[i, j]) for i, j in zip(ii, jj)) < two_sided.INF
    return {(rows[i][0], rows[i][1], columns[j][0], columns[j][1]) for i, j in zip(ii, jj)}


def rewrite_for(state, core_order):
    # The age-two states pay a different boundary rewrite exactly once, on
    # 15 -> 19.  Thereafter their boundary signature is the ordinary rho=3
    # signature.  This one-bit preperiod flag is essential.
    if core_order == 15 and state in AGE2_STATES:
        return PRIMAL_RHO3_AGE2
    return PRIMAL[core_order % 4]


def lift_matching(core_order, state, matching):
    removed, added = rewrite_for(state, core_order)
    lifted = {(j + 4, a, m, k) for j, a, m, k in matching}
    absolute_removed = {(j, a, core_order + offset, k) for j, a, offset, k in removed}
    assert absolute_removed <= lifted, (core_order, state, absolute_removed - lifted)
    lifted.difference_update(absolute_removed)
    lifted.update((j, a, core_order + offset, k) for j, a, offset, k in added)
    return lifted


def check_matching(core_order, state, matching):
    rows = {(j, a) for j in range(core_order) for a in range(3)}
    columns = set(support_age.generalized_columns(core_order, state))
    assert len(matching) == 3 * core_order
    assert {(j, a) for j, a, _, _ in matching} == rows
    assert {(m, k) for _, _, m, k in matching} == columns
    for j, a, m, k in matching:
        assert support_age.expanded.bit(m, a) & support_age.expanded.bit(j, k)


def check_primal_induction(family):
    r_symbol = sy.symbols("r", integer=True)
    for rho, rewrites in ((0, (PRIMAL[0],)), (1, (PRIMAL[1],)),
                          (2, (PRIMAL[2],)),
                          (3, (PRIMAL[3], PRIMAL_RHO3_AGE2))):
        for removed, added in rewrites:
            correction = sy.expand(
                sum(j * (r_symbol + offset) for j, _, offset, _ in added)
                - sum(j * (r_symbol + offset) for j, _, offset, _ in removed)
            )
            assert correction == 18 * r_symbol + D[rho]
    # Every edge required by the next ordinary rewrite is the shifted image
    # of an edge just added.  This is the literal boundary-signature closure.
    for rho in range(4):
        removed, added = PRIMAL[rho]
        assert {
            (j - 4, a, offset + 4, k) for j, a, offset, k in removed
        } <= set(added)
    ordinary_removed_rho3 = PRIMAL[3][0]
    assert {
        (j - 4, a, offset + 4, k)
        for j, a, offset, k in ordinary_removed_rho3
    } <= set(PRIMAL_RHO3_AGE2[1])
    for rho in range(4):
        for state in family:
            r = ANCHOR[rho]
            matching = optimal_matching(r, state)
            # Two translation-identical rewrites prove that the required
            # boundary edges reproduce themselves; the set operation is then
            # invariant under every further r -> r+4 translation.
            for _ in range(3):
                matching = lift_matching(r, state, matching)
                r += 4
                check_matching(r, state, matching)


def integer_quadratic_minimum(poly, variable, lower=None, upper=None):
    p = sy.Poly(sy.expand(poly), variable)
    key = (tuple(p.all_coeffs()), lower, upper)
    if key in QUADRATIC_CACHE:
        return QUADRATIC_CACHE[key]
    assert p.degree() <= 2
    a = int(p.coeff_monomial(variable**2))
    b = int(p.coeff_monomial(variable))
    candidates = set()
    if lower is not None:
        candidates.add(lower)
    if upper is not None:
        candidates.add(upper)
    if a:
        floor_vertex = (-b) // (2 * a)
        candidates.update({floor_vertex - 1, floor_vertex, floor_vertex + 1, floor_vertex + 2})
    else:
        if lower is None and upper is None:
            assert b == 0
            candidates.add(0)
        elif lower is not None:
            assert b >= 0
        else:
            assert b <= 0
    valid = [z for z in candidates if (lower is None or z >= lower) and (upper is None or z <= upper)]
    answer = min(int(p.eval(z)) for z in valid)
    QUADRATIC_CACHE[key] = answer
    return answer


def assert_nonnegative_coefficients(expression, variables):
    expanded = sy.expand(expression)
    key = (expanded, variables)
    if key in POLYNOMIAL_CACHE:
        return
    polynomial = sy.Poly(expanded, *variables)
    assert all(int(coefficient) >= 0 for coefficient in polynomial.coeffs())
    POLYNOMIAL_CACHE.add(key)


def check_dual_induction_for_state(rho, state, check_born_born=False):
    r0 = ANCHOR[rho]
    c0, row_errors, column_errors, top, high = age_band.TEMPLATES[rho]
    er = {(j, a): value for j, a, value in row_errors}
    ec = {(q, k): value for q, k, value in column_errors}
    rows, columns, costs = support_age.generalized_costs(r0, state)
    dual = two_sided.robust_dual(costs)
    assert dual is not None
    old_u = dict(zip(rows, dual[1]))
    old_v = dict(zip(columns, dual[2]))
    N, E, F, X = sy.symbols("N E F X", integer=True, nonnegative=True)

    # Base/base edges.  n=0 is the anchor dual; n=N+1 covers every lift.
    n = N + 1
    for j0, a in rows:
        U = old_u[(j0, a)] + n * (4 * r0 + c0) + 8 * n * (n - 1) + er.get((j0, a), 0)
        j = j0 + 4 * n
        for m, k in columns:
            if not (support_age.expanded.bit(m, a) & support_age.expanded.bit(j0, k)):
                continue
            V = old_v[(m, k)] + n * (4 * m - 4 * r0 - c0) - 8 * n * (n - 1) + ec.get((m - r0 - 3, k), 0)
            assert_nonnegative_coefficients(j * m - U - V, (N,))

    # Base row / born column.  Set n=N+e+1 and split e=0, e=E+1.
    for j0, a in rows:
        for t in range(4):
            for k in range(3):
                if not (support_age.expanded.bit((rho + t) % 4, a) & support_age.expanded.bit(j0, k)):
                    continue
                for positive_age in (False, True):
                    e = 0 if not positive_age else E + 1
                    n = N + e + 1
                    r = r0 + 4 * n
                    m = r - 4 * e + t
                    U = old_u[(j0, a)] + n * (4 * r0 + c0) + 8 * n * (n - 1) + er.get((j0, a), 0)
                    V = high[3 * t + k] + e * (4 * t - c0) - 8 * e * (e - 1)
                    if positive_age:
                        V += ec.get((t - 3, k), 0)
                    assert_nonnegative_coefficients((j0 + 4 * n) * m - U - V, (N, E))

    # Born row / base column.  Set n=N+d+1 and split d=0, d=F+1.
    for s in range(4):
        for a in range(3):
            for m, k in columns:
                if not (support_age.expanded.bit(m, a) & support_age.expanded.bit(s, k)):
                    continue
                for positive_age in (False, True):
                    d = 0 if not positive_age else F + 1
                    n = N + d + 1
                    r = r0 + 4 * n
                    U = (
                        s * r - 4 * s * (d + 1) + top[3 * s + a]
                        + 4 * d * r - 8 * d**2 + (c0 - 8) * d
                    )
                    if positive_age:
                        U += er.get((s, a), 0)
                    V = old_v[(m, k)] + n * (4 * m - 4 * r0 - c0) - 8 * n * (n - 1) + ec.get((m - r0 - 3, k), 0)
                    assert_nonnegative_coefficients((s + 4 * d) * m - U - V, (N, F))

    if not check_born_born:
        return

    # Born/born edges depend only on x=d-e.  Check the exact integer domain
    # for the four cases d=0/>0 and e=0/>0.
    r = r0 + 4 * sy.symbols("n", integer=True, nonnegative=True)
    for s in range(4):
        for a in range(3):
            for t in range(4):
                for k in range(3):
                    if not (support_age.expanded.bit((rho + t) % 4, a) & support_age.expanded.bit(s, k)):
                        continue
                    for d_positive, e_positive in ((False, False), (True, False), (False, True), (True, True)):
                        d = (X if d_positive else 0)
                        e = 0
                        U = s * r - 4 * s * (d + 1) + top[3 * s + a] + 4 * d * r - 8 * d**2 + (c0 - 8) * d
                        if d_positive:
                            U += er.get((s, a), 0)
                        # Replace e through x=d-e after forming the slack.
                        e_symbol = sy.symbols("e_symbol", integer=True, nonnegative=True)
                        V = high[3 * t + k] + e_symbol * (4 * t - c0) - 8 * e_symbol * (e_symbol - 1)
                        if e_positive:
                            V += ec.get((t - 3, k), 0)
                        slack = sy.expand((s + 4 * d) * (r - 4 * e_symbol + t) - U - V)
                        x = sy.symbols("x", integer=True)
                        slack_x = sy.expand(slack.subs(e_symbol, d - x))
                        assert not slack_x.has(r)
                        if not d_positive and not e_positive:
                            assert int(slack_x.subs(x, 0)) >= 0
                        elif d_positive and not e_positive:
                            assert integer_quadratic_minimum(slack_x, x, lower=1) >= 0
                        elif not d_positive and e_positive:
                            assert integer_quadratic_minimum(slack_x, x, upper=-1) >= 0
                        else:
                            assert integer_quadratic_minimum(slack_x, x) >= 0


def check_dual_induction(family):
    for rho in range(4):
        c0, row_errors, column_errors, top, high = age_band.TEMPLATES[rho]
        # Gauge terms cancel between the 3r old rows and 3r old columns.
        # These fixed boundary terms are the whole residual objective.
        assert (
            sum(value for _, _, value in row_errors)
            + sum(value for _, _, value in column_errors)
            + sum(top) + sum(high)
        ) == D[rho]
        for index, state in enumerate(family):
            check_dual_induction_for_state(rho, state, check_born_born=index == 0)
        print("all-order dual cohort certificate", rho, "states", len(family))


def main():
    family = sorted(support_age.finite_closure()[0], key=repr)
    assert len(family) == 119
    check_primal_induction(family)
    check_dual_induction(family)
    print("all-order core periodic certificate: PASS")


if __name__ == "__main__":
    main()
