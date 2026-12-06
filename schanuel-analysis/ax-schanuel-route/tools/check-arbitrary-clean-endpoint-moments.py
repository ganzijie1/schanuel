#!/usr/bin/env python3
"""Check the all-page depth/moment formula for the clean endpoint bands.

The identities checked here are integral coefficient identities.  The
clean-range endpoint intervals are also audited on the finite staircase
instances requested on the command line.  No finite rank computation is
promoted to an all-L surjectivity theorem.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
from math import factorial


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py",
               "arbitrary_endpoint_coupled")
NEWTON = COUPLED.NEWTON


def reflected(column):
    i, j, u, v = column
    return j, i, v, u


def endpoint_depth_moment(L: int, q: int, D: int, column, stirling) -> int:
    """The row (q,q+L-D), written as a depth-D Newton moment."""
    e, r, u, v = NEWTON.er_column(column)
    delta = L - e - r
    assert delta >= 0  # follows from |e|+r <= L on the node triangle
    answer = 0
    for h, amplitude in enumerate(NEWTON.amplitude_coefficients(e, r)):
        numerator = D - 2 * r - delta - h
        if numerator < 0 or numerator & 1:
            continue
        s = numerator // 2
        p = q - r - h - s
        if p < u or s < v:
            continue
        answer += (factorial(q) * amplitude
                   * factorial(u) * stirling[p][u]
                   * factorial(v) * stirling[s][v]
                   // (factorial(p) * factorial(s)))
    return answer


def structural_addresses(L: int, q: int, D: int, column):
    """Addresses before the vanishing tests p>=u and s>=v.

    At fixed D these addresses are unchanged on the next page, except that
    p is replaced by p+1.  This is the precise page-to-page jet recursion.
    """
    e, r, _u, _v = NEWTON.er_column(column)
    delta = L - e - r
    result = []
    for h, amplitude in enumerate(NEWTON.amplitude_coefficients(e, r)):
        numerator = D - 2 * r - delta - h
        if numerator >= 0 and not (numerator & 1):
            s = numerator // 2
            p = q - r - h - s
            result.append((r, delta, h, s, p, amplitude))
    return result


def leading_label(column):
    i, j, u, v = column
    return i - j + u - v


def outer_depth_two_formula(L: int, q: int, column, stirling) -> int:
    """Column coefficient in the D=2 Padé-log seed, including outer edge."""
    i, j, u, v = column
    value = 0
    if (i, j, v) == (L - 2, 0, 0):
        value += factorial(u) * stirling[q][u]
    if (i, j, v) == (L, 0, 1):
        value += q * factorial(u) * stirling[q - 1][u]
    if (i, j, v) == (L - 1, 0, 0):
        value += q * (L - 1) * factorial(u) * stirling[q - 1][u]
    if (i, j, v) == (L, 1, 0):
        value += 2 * q * factorial(u) * stirling[q - 1][u]
    if (i, j, v) == (L, 0, 0):
        value += (q * (q - 1) * (L * (L - 1) // 2)
                  * factorial(u) * stirling[q - 2][u])
    return value


def shifted_edge_egf_entry(L: int, q: int, D: int, column, stirling):
    """q! [t^q] of the fixed-depth Hermite--Pade symbol.

    Also returns the powers ell of t=log(1+z) that occur.  The formula is
    intentionally evaluated independently of endpoint_depth_moment.
    """
    e, r, u, v = NEWTON.er_column(column)
    value = 0
    powers = set()
    for h, amplitude in enumerate(NEWTON.amplitude_coefficients(e, r)):
        numerator = D - (L - e + r) - h
        if numerator < 0 or numerator & 1:
            continue
        s = numerator // 2
        if s < v:
            continue
        ell = r + h + s
        assert ell <= D
        powers.add(ell)
        p = q - ell
        if p < u:
            continue
        value += (factorial(q) * amplitude
                  * factorial(v) * stirling[s][v]
                  * factorial(u) * stirling[p][u]
                  // (factorial(s) * factorial(p)))
    return value, powers


def audit(L: int):
    assert L >= 2
    Q, labels, columns = COUPLED.data(L)
    row_sets = {}
    shell_sets = {}
    for q, n in labels:
        row_sets.setdefault(q, set()).add(n)
    for column in columns:
        shell_sets.setdefault(COUPLED.valuation(column), set()).add(
            leading_label(column))

    maximum_q = min(4 * L - 1, Q - 1)
    stirling = NEWTON.stirling2_table(maximum_q + 1)
    pages = []
    checked_entries = 0
    checked_recursions = 0
    checked_depth_pivots = 0
    checked_pade_seed_entries = 0
    checked_hermite_pade_entries = 0
    for q in range(2 * L + 2, maximum_q + 1):
        t = q - (2 * L + 1)
        expected_positive = {
            q + L - D for D in range(2, 2 * t + 2)
        }
        endpoints = row_sets[q] - shell_sets[q]
        positive = {n for n in endpoints if n > 0}
        negative = {n for n in endpoints if n < 0}
        assert positive == expected_positive
        assert negative == {-n for n in expected_positive}

        old_columns = [
            column for column in columns if COUPLED.valuation(column) < q
        ]
        # In the whole clean range, every earlier D=2 row is central.  Thus
        # B_(q-1) kills consecutive Taylor coefficients 0,...,q-1 of the
        # Padé-log symbol described in the accompanying note.
        for earlier_q in range(q):
            assert earlier_q + L - 2 in row_sets[earlier_q]

        for column in old_columns:
            e, r, u, v = NEWTON.er_column(column)
            positive_weight = L - e + r + 2 * v
            negative_weight = L + e + r + 2 * u
            assert positive_weight + negative_weight == (
                2 * (L + COUPLED.valuation(column)))

            p = q - r - v
            expected = (factorial(q) * (2 ** r) * factorial(u)
                        * stirling[p][u] // factorial(p))
            assert endpoint_depth_moment(
                L, q, positive_weight, column, stirling) == expected
            for D in range(positive_weight):
                assert endpoint_depth_moment(
                    L, q, D, column, stirling) == 0

            reflected_column = reflected(column)
            p_reflected = q - r - u
            reflected_expected = (
                factorial(q) * (2 ** r) * factorial(v)
                * stirling[p_reflected][v] // factorial(p_reflected))
            assert endpoint_depth_moment(
                L, q, negative_weight, reflected_column, stirling
            ) == reflected_expected
            checked_depth_pivots += 2

            assert endpoint_depth_moment(
                L, q, 2, column, stirling
            ) == outer_depth_two_formula(L, q, column, stirling)
            checked_pade_seed_entries += 1

        for D in range(2, 2 * t + 2):
            n = q + L - D
            for column in old_columns:
                value = endpoint_depth_moment(L, q, D, column, stirling)
                direct = NEWTON.scaled_entry(q, n, column, stirling)
                assert value == direct
                hp_value, hp_powers = shifted_edge_egf_entry(
                    L, q, D, column, stirling)
                assert hp_value == direct
                assert all(0 <= ell <= D for ell in hp_powers)
                reflected_value = endpoint_depth_moment(
                    L, q, D, reflected(column), stirling)
                reflected_direct = NEWTON.scaled_entry(
                    q, -n, column, stirling)
                assert reflected_value == reflected_direct
                checked_entries += 2
                checked_hermite_pade_entries += 1

                if q < maximum_q:
                    now = structural_addresses(L, q, D, column)
                    later = structural_addresses(L, q + 1, D, column)
                    assert len(now) == len(later)
                    for a, b in zip(now, later):
                        assert a[:4] == b[:4]
                        assert b[4] == a[4] + 1
                        assert a[5] == b[5]
                    checked_recursions += 1

        pages.append({
            "q": q,
            "t": t,
            "positive_depths": (2, 2 * t + 1),
            "positive_labels": (min(positive), max(positive)),
            "endpoint_dimension": len(endpoints),
        })

    # T_p(u)=u!S(p,u) obeys the dual Newton raising identity.  This is the
    # one-variable operator behind the p -> p+1 recursion above.
    for p in range(maximum_q):
        for u in range(maximum_q + 1):
            left = factorial(u) * stirling[p + 1][u]
            right = u * factorial(u) * stirling[p][u]
            if u:
                right += u * factorial(u - 1) * stirling[p][u - 1]
            assert left == right

    return {
        "L": L,
        "clean_pages": pages,
        "integral_entries_checked": checked_entries,
        "fixed_depth_page_recursions_checked": checked_recursions,
        "depth_pivots_checked": checked_depth_pivots,
        "pade_log_seed_entries_checked": checked_pade_seed_entries,
        "hermite_pade_symbol_entries_checked": checked_hermite_pade_entries,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree), flush=True)
    print("PASS: arbitrary clean endpoint bands are nested Newton moment jets")
