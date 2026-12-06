#!/usr/bin/env python3
"""Finite two-parameter reflection-block certificates.

For a clean page ``s`` at global degree ``L``, the current Newton degree is
``2*L+1+s`` and the page contributes ``2*s`` rows in each reflection parity.
Full row rank modulo a good prime exhibits a nonzero integer maximal minor,
and hence proves the asserted rank over Q for each explicitly checked pair.
No interpolation in either parameter is made here.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import fmpq_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py",
               "general_reflection")
NEWTON = COUPLED.NEWTON


def reflect(column):
    i, j, u, v = column
    return (j, i, v, u)


def source_orbits(columns):
    available = set(columns)
    plus, minus = [], []
    while available:
        column = min(available)
        mate = reflect(column)
        assert mate in available
        available.remove(column)
        if mate == column:
            plus.append(column)
        else:
            available.remove(mate)
            representative = min(column, mate)
            plus.append(representative)
            minus.append(representative)
    return plus, minus


def parity_rows(rows, sign):
    rowset = set(rows)
    answer = []
    for q, n in sorted(rows):
        assert (q, -n) in rowset
        if n > 0 or (sign == 1 and n == 0):
            answer.append((q, n))
    return answer


def parity_matrix(rows, orbit_columns, sign, entry, prime):
    matrix = nmod_mat(len(rows), len(orbit_columns), prime)
    for i, (q, n) in enumerate(rows):
        for j, column in enumerate(orbit_columns):
            value = entry(q, n, column)
            mate_value = entry(q, n, reflect(column))
            combined = value + sign * mate_value
            if combined:
                matrix[i, j] = combined % prime
    return matrix


def anchor_row(orbit_columns, sign, prime, alpha=1):
    """Actual Newton-chart anchor at a nonzero alpha specialization."""
    row = nmod_mat(1, len(orbit_columns), prime)

    def value(column):
        i, j, u, v = column
        if i != j:
            return 0
        # Note 1296(1.3):
        # (-alpha)^i (-1/2)^u (-2/3)^v.
        return (pow(-alpha, i, prime)
                * pow(-pow(2, -1, prime), u, prime)
                * pow(-2 * pow(3, -1, prime), v, prime)) % prime

    for column_index, column in enumerate(orbit_columns):
        row[0, column_index] = (
            value(column) + sign * value(reflect(column))) % prime
    return row


def anchor_quotient_witness(rows, orbit_columns, sign, entry, prime,
                            width, alpha):
    """First canonical kernel coordinate on which the anchor is nonzero."""
    selected = orbit_columns[:width]
    matrix = parity_matrix(rows, selected, sign, entry, prime)
    reduced, pivots = pivot_columns(matrix)
    pivot_set = set(pivots)
    anchor = anchor_row(selected, sign, prime, alpha)
    for column in range(width):
        if column in pivot_set:
            continue
        value = int(anchor[0, column])
        for row, pivot in enumerate(pivots):
            value -= int(anchor[0, pivot]) * int(reduced[row, column])
        value %= prime
        if value:
            return {
                "orbit": selected[column],
                "residual_mod_p": value,
                "free_column": column,
            }
    return None


def full_row_rank_prefix(old_rows, new_rows, orbit_columns, sign, entry,
                         prime):
    needed = len(old_rows) + len(new_rows)
    width = min(len(orbit_columns), max(needed + 64, 2 * needed))
    while True:
        selected = orbit_columns[:width]
        old = parity_matrix(old_rows, selected, sign, entry, prime)
        full = parity_matrix(old_rows + new_rows, selected,
                             sign, entry, prime)
        ranks = old.rank(), full.rank()
        if ranks == (len(old_rows), needed):
            return ranks, width
        if width == len(orbit_columns):
            raise AssertionError((sign, ranks, len(old_rows), needed, width))
        width = min(len(orbit_columns), 2 * width)


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for row in range(rank):
        pivots.append(next(column for column in range(reduced.ncols())
                           if reduced[row, column]))
    return reduced, pivots


def quotient_witness(old_rows, new_rows, orbit_columns, sign, entry, prime,
                     width, degree, include_matrix=False):
    """Return free source orbits pivoting the new rows modulo all old rows."""
    selected = orbit_columns[:width]
    old = parity_matrix(old_rows, selected, sign, entry, prime)
    new = parity_matrix(new_rows, selected, sign, entry, prime)
    reduced, pivots = pivot_columns(old)
    pivot_set = set(pivots)
    free = [column for column in range(width) if column not in pivot_set]
    residual = nmod_mat(len(new_rows), len(free), prime)
    for i in range(len(new_rows)):
        for jf, column in enumerate(free):
            value = int(new[i, column])
            for row, pivot in enumerate(pivots):
                value -= int(new[i, pivot]) * int(reduced[row, column])
            residual[i, jf] = value % prime
    _residual_reduced, residual_pivots = pivot_columns(residual)
    assert len(residual_pivots) == len(new_rows)
    labels = [selected[free[index]] for index in residual_pivots]
    square = nmod_mat([[residual[i, index] for index in residual_pivots]
                       for i in range(len(new_rows))], prime)
    answer = {
        "orbits": labels,
        "determinant_mod_p": int(square.det()),
        "nonzero_entries": sum(bool(square[i, j])
                               for i in range(square.nrows())
                               for j in range(square.ncols())),
        "order": square.nrows(),
        "zero_pattern": ["".join("#" if square[i, j] else "."
                                for j in range(square.ncols()))
                         for i in range(square.nrows())],
    }
    first_chain = [j for j, column in enumerate(labels) if column[1] == 1]
    second_chain = [j for j, column in enumerate(labels) if column[1] == 2]
    tail = [j for j, column in enumerate(labels) if column[1] >= 3]
    if tail:
        def first_depth(column):
            i, j, u, v = column
            e = i - j
            r = min(i, j)
            return min(degree - e + r + 2 * v,
                       degree + e + r + 2 * u)

        tail_support = []
        for label_index in tail:
            free_index = residual_pivots[label_index]
            source_column = free[free_index]
            candidate_depth = first_depth(selected[source_column])
            correction_depths = [
                first_depth(selected[pivot])
                for row, pivot in enumerate(pivots)
                if reduced[row, source_column]
            ]
            tail_support.append({
                "orbit": labels[label_index],
                "candidate_depth": candidate_depth,
                "minimum_correction_depth": (
                    min(correction_depths) if correction_depths else None),
                "filtered": all(depth >= candidate_depth
                                for depth in correction_depths),
                "correction_terms": len(correction_depths),
            })
        answer["tail_projection_support"] = tail_support
    if first_chain or second_chain:
        tail_rows = list(range(square.nrows() - len(tail), square.nrows()))
        body_rows = list(range(square.nrows() - len(tail)))
        if not first_chain:
            first_rows, second_rows = [], body_rows
        elif not second_chain:
            first_rows, second_rows = body_rows, []
        else:
            second_rows = [i for i in body_rows
                           if all(not square[i, j] for j in first_chain)]
            first_rows = [i for i in body_rows if i not in set(second_rows)]
        assert len(first_rows) == len(first_chain)
        assert len(second_rows) == len(second_chain)

        def minor(rows, columns):
            return nmod_mat([[square[i, j] for j in columns]
                             for i in rows], prime)

        block_determinants = {
            "j1": int(minor(first_rows, first_chain).det())
                  if first_chain else 1,
            "j2": int(minor(second_rows, second_chain).det())
                  if second_chain else 1,
            "tail": int(minor(tail_rows, tail).det()) if tail else 1,
        }
        assert all(block_determinants.values())
        answer["block_orders"] = (len(first_chain), len(second_chain),
                                  len(tail))
        answer["block_rows"] = (first_rows, second_rows, tail_rows)
        answer["block_determinants_mod_p"] = block_determinants
    elif tail:
        tail_rows = list(range(square.nrows()))
        tail_minor = nmod_mat(
            [[square[i, j] for j in tail] for i in tail_rows], prime)
        assert tail_minor.det()
        answer["block_orders"] = (0, 0, len(tail))
        answer["block_rows"] = ([], [], tail_rows)
        answer["block_determinants_mod_p"] = {
            "j1": 1,
            "j2": 1,
            "tail": int(tail_minor.det()),
        }
    if include_matrix:
        answer["matrix_mod_p"] = [[int(square[i, j])
                                    for j in range(square.ncols())]
                                   for i in range(square.nrows())]
    return answer


def exact_quotient_witness(old_rows, new_rows, orbit_columns, sign, entry,
                           width):
    """Characteristic-zero version for small pages; returns exact factors."""
    from sympy import factorint

    selected = orbit_columns[:width]

    def exact_matrix(rows):
        matrix = fmpq_mat(len(rows), len(selected))
        for i, (q, n) in enumerate(rows):
            for j, column in enumerate(selected):
                value = entry(q, n, column) + sign * entry(
                    q, n, reflect(column))
                if value:
                    matrix[i, j] = value
        return matrix

    old = exact_matrix(old_rows)
    new = exact_matrix(new_rows)
    reduced, pivots = pivot_columns(old)
    pivot_set = set(pivots)
    free = [column for column in range(width) if column not in pivot_set]
    residual = fmpq_mat(len(new_rows), len(free))
    for i in range(len(new_rows)):
        for jf, column in enumerate(free):
            value = new[i, column]
            for row, pivot in enumerate(pivots):
                value -= new[i, pivot] * reduced[row, column]
            residual[i, jf] = value
    _reduced, residual_pivots = pivot_columns(residual)
    assert len(residual_pivots) == len(new_rows)
    labels = [selected[free[index]] for index in residual_pivots]
    square = fmpq_mat([[residual[i, index] for index in residual_pivots]
                       for i in range(len(new_rows))])
    first_chain = [j for j, column in enumerate(labels) if column[1] == 1]
    second_chain = [j for j, column in enumerate(labels) if column[1] == 2]
    tail = [j for j, column in enumerate(labels) if column[1] >= 3]
    tail_rows = list(range(square.nrows() - len(tail), square.nrows()))
    body_rows = list(range(square.nrows() - len(tail)))
    second_rows = [i for i in body_rows
                   if all(not square[i, j] for j in first_chain)]
    first_rows = [i for i in body_rows if i not in set(second_rows)]
    assert (len(first_rows), len(second_rows)) == (len(first_chain),
                                                   len(second_chain))

    def determinant(rows, columns):
        return fmpq_mat([[square[i, j] for j in columns]
                         for i in rows]).det()

    determinants = {
        "j1": determinant(first_rows, first_chain),
        "j2": determinant(second_rows, second_chain),
        "tail": determinant(tail_rows, tail) if tail else 1,
        "full": square.det(),
    }

    def describe(value):
        numerator = int(value.numerator)
        denominator = int(value.denominator)
        return {
            "value": str(value),
            "numerator_factors": factorint(numerator),
            "denominator_factors": factorint(denominator),
        }

    assert all(determinants.values())
    answer = {
        "orbits": labels,
        "block_orders": (len(first_chain), len(second_chain), len(tail)),
        "block_rows": (first_rows, second_rows, tail_rows),
        "determinants": {name: describe(value)
                         for name, value in determinants.items()},
    }
    if tail:
        tail_square = fmpq_mat(
            [[square[i, j] for j in tail] for i in tail_rows])
        normalized = fmpq_mat(tail_square.nrows(), tail_square.ncols())
        for j in range(tail_square.ncols()):
            diagonal = tail_square[j, j]
            assert diagonal
            for i in range(tail_square.nrows()):
                normalized[i, j] = tail_square[i, j] / diagonal
        for i in range(normalized.nrows()):
            for j in range(i, normalized.ncols()):
                assert normalized[i, j] == normalized[0, j - i]
        inverse = normalized.inv()
        answer["tail_column_normalized"] = [
            [str(normalized[i, j]) for j in range(normalized.ncols())]
            for i in range(normalized.nrows())
        ]
        answer["tail_column_normalized_inverse"] = [
            [str(inverse[i, j]) for j in range(inverse.ncols())]
            for i in range(inverse.nrows())
        ]
    return answer


def candidate_chain_scan(old_rows, new_rows, orbit_columns, sign, entry,
                         prime, width, block_rows, alpha=1):
    """Scan all i=0, j=1/2 quotient columns under natural orders."""
    selected = orbit_columns[:width]
    old = parity_matrix(old_rows, selected, sign, entry, prime)
    _reduced, pivots = pivot_columns(old)
    pivot_orbits = [selected[index] for index in pivots]
    pivot_old = parity_matrix(old_rows, pivot_orbits, sign, entry, prime)
    assert pivot_old.nrows() == pivot_old.ncols()
    pivot_inverse = pivot_old.inv()
    pivot_new = parity_matrix(new_rows, pivot_orbits, sign, entry, prime)

    answer = {}
    for chain, rows in ((1, block_rows[0]), (2, block_rows[1])):
        candidates = [column for column in orbit_columns
                      if column[0] == 0 and column[1] == chain]
        reports = {}
        orders = {
            "lex": lambda c: (c[2], c[3]),
            "total_u": lambda c: (c[2] + c[3], c[2], c[3]),
            "total_v": lambda c: (c[2] + c[3], c[3], c[2]),
            "v_then_u": lambda c: (c[3], c[2]),
            "v_then_minus_u": lambda c: (c[3], -c[2]),
        }
        for name, key in orders.items():
            ordered = sorted(candidates, key=key)
            old_candidates = parity_matrix(old_rows, ordered, sign, entry,
                                           prime)
            new_candidates = parity_matrix(new_rows, ordered, sign, entry,
                                           prime)
            residual = new_candidates - (pivot_new *
                                          (pivot_inverse * old_candidates))
            correction = pivot_inverse * old_candidates
            restricted = nmod_mat([[residual[i, j]
                                    for j in range(residual.ncols())]
                                   for i in rows], prime)
            _rr, chain_pivots = pivot_columns(restricted)
            assert len(chain_pivots) == len(rows)
            report = {
                "pivot_orbits": [ordered[index] for index in chain_pivots],
            }
            if ((chain == 1 and name == "lex") or
                    (chain == 2 and name == "v_then_minus_u")):
                pivot_square = nmod_mat(
                    [[restricted[row, column] for column in chain_pivots]
                     for row in range(restricted.nrows())], prime)
                report["pivot_zero_pattern"] = [
                    "".join("#" if pivot_square[row, column] else "."
                            for column in range(pivot_square.ncols()))
                    for row in range(pivot_square.nrows())]
                report["pivot_determinant_mod_p"] = int(
                    pivot_square.det())
                pivot_anchor = anchor_row(
                    pivot_orbits, sign, prime, alpha)
                candidate_anchor = anchor_row(
                    ordered, sign, prime, alpha)
                anchor_residuals = []
                for candidate_index in chain_pivots:
                    value = int(candidate_anchor[0, candidate_index])
                    for pivot_row in range(correction.nrows()):
                        value -= (int(pivot_anchor[0, pivot_row]) *
                                  int(correction[pivot_row,
                                                 candidate_index]))
                    anchor_residuals.append(value % prime)
                report["anchor_residuals_mod_p"] = anchor_residuals
                used_rows = set()
                nonzero_coefficients = 0
                for candidate_index in chain_pivots:
                    for pivot_row in range(correction.nrows()):
                        if correction[pivot_row, candidate_index]:
                            used_rows.add(pivot_row)
                            nonzero_coefficients += 1
                group_counts = {}
                valuations = []
                for pivot_row in sorted(used_rows):
                    column = pivot_orbits[pivot_row]
                    group = (column[0], column[1])
                    group_counts[group] = group_counts.get(group, 0) + 1
                    valuations.append(COUPLED.valuation(column))
                report["correction_support"] = {
                    "used_old_pivots": len(used_rows),
                    "nonzero_coefficients": nonzero_coefficients,
                    "groups": sorted((group, count)
                                     for group, count in group_counts.items()),
                    "valuation_range": ((min(valuations), max(valuations))
                                        if valuations else None),
                }
            reports[name] = report
        answer[f"j{chain}"] = {
            "candidate_count": len(candidates),
            "rank": len(rows),
            "pivot_orbits_by_order": reports,
        }
    return answer


def predicted_critical_chains(s, L, sign, first_order, second_order):
    """Check the simple coordinates suggested by the quotient scans."""
    remaining = 2 * s - max(L - 2, 0)
    a, b = remaining // 2, (remaining + 1) // 2
    first_v = 2 * L - s
    first_u = s + 1 if sign == 1 else s
    first_shift = 0 if sign == 1 else 1
    predicted_first = [
        (0, 1, first_u, first_v + first_shift + k) for k in range(a)
    ]

    ferrers_second = []
    for v in range(L // 2 + 1):
        ferrers_second.extend(
            (0, 2, u, v) for u in range(2 * L, L + 2 * v - 1, -1)
        )
    predicted_second = ferrers_second[:b]
    assert first_order == predicted_first, (
        "j=1 critical-chain formula", s, L, sign, first_order,
        predicted_first)
    assert second_order == predicted_second, (
        "j=2 critical Ferrers formula", s, L, sign, second_order,
        predicted_second)


def audit(s: int, L: int, prime: int = 1_000_003, witness: bool = False,
          witness_matrix: bool = False, exact_witness: bool = False,
          chain_scan: bool = False, anchor: bool = False, alpha: int = 1):
    assert s >= 1
    assert s <= 2 * L - 2, "page is not clean at this degree"
    _Q, labels, staircase = COUPLED.data(L)
    current_q = 2 * L + 1 + s
    old_rows = [row for row in labels if row[0] < current_q]
    positive = [(current_q, n) for n in range(3 * L - s, 3 * L + s)]
    negative = [(q, -n) for q, n in reversed(positive)]
    assert all(row in labels for row in positive + negative)

    columns = [column for column in staircase
               if COUPLED.valuation(column) < current_q]
    assert set(map(reflect, columns)) == set(columns)
    plus_columns, minus_columns = source_orbits(columns)
    old_plus = parity_rows(old_rows, 1)
    old_minus = parity_rows(old_rows, -1)
    new_representatives = positive
    stirling = NEWTON.stirling2_table(current_q)

    amplitudes = {column: NEWTON.amplitude_coefficients(
        abs(column[0] - column[1]), min(column[0], column[1]))
        for column in columns}
    factorials = [factorial(k) for k in range(current_q + 1)]

    def entry(q, n, column):
        i, j, u, v = column
        e, r = i-j, min(i, j)
        answer = 0
        for h, amplitude in enumerate(amplitudes[column]):
            remaining = q-r-h
            numerator = remaining+n-e
            if remaining < 0 or numerator & 1:
                continue
            p = numerator // 2
            zeta = remaining-p
            if p < u or zeta < v:
                continue
            base = (factorials[q] * amplitude * factorials[u]
                    * stirling[p][u] * factorials[v] * stirling[zeta][v]
                    // (factorials[p] * factorials[zeta]))
            answer += pow(alpha, j + zeta, prime) * base
        return answer

    plus_ranks, plus_width = full_row_rank_prefix(
        old_plus, new_representatives, plus_columns, 1, entry, prime)
    minus_ranks, minus_width = full_row_rank_prefix(
        old_minus, new_representatives, minus_columns, -1, entry, prime)
    ranks = {"plus": plus_ranks, "minus": minus_ranks}
    expected = 2 * s
    assert ranks["plus"] == (len(old_plus), len(old_plus) + expected)
    assert ranks["minus"] == (len(old_minus), len(old_minus) + expected)
    report = {
        "s": s,
        "L": L,
        "support_regime": "separated" if L >= 2*s+1 else "overlap",
        "old_rows": len(old_rows),
        "source_orbits": (len(plus_columns), len(minus_columns)),
        "certificate_columns": (plus_width, minus_width),
        "parity_old_rows": (len(old_plus), len(old_minus)),
        "parity_ranks": ranks,
        "total_jump": ((plus_ranks[1] - plus_ranks[0])
                       + (minus_ranks[1] - minus_ranks[0])),
        "prime": prime,
        "alpha_mod_p": alpha % prime,
    }
    if anchor:
        plus_full = parity_matrix(
            old_plus + new_representatives, plus_columns, 1, entry, prime)
        plus_anchor = anchor_row(plus_columns, 1, prime, alpha)
        plus_augmented = nmod_mat(
            [[plus_full[i, j] for j in range(plus_full.ncols())]
             for i in range(plus_full.nrows())]
            + [[plus_anchor[0, j] for j in range(plus_anchor.ncols())]],
            prime)
        minus_full = parity_matrix(
            old_minus + new_representatives, minus_columns, -1, entry,
            prime)
        minus_anchor = anchor_row(minus_columns, -1, prime, alpha)
        minus_augmented = nmod_mat(
            [[minus_full[i, j] for j in range(minus_full.ncols())]
             for i in range(minus_full.nrows())]
            + [[minus_anchor[0, j]
                for j in range(minus_anchor.ncols())]], prime)
        report["anchor_plus_rank"] = (
            plus_full.rank(), plus_augmented.rank())
        report["anchor_minus_rank"] = (
            minus_full.rank(), minus_augmented.rank())
        parity_gains = (
            plus_augmented.rank() - plus_full.rank(),
            minus_augmented.rank() - minus_full.rank())
        report["anchor_parity_gains"] = parity_gains
        report["anchor_gain"] = int(any(parity_gains))
        report["anchor_quotient_witness_plus"] = anchor_quotient_witness(
            old_plus + new_representatives, plus_columns, 1, entry, prime,
            plus_width, alpha)
        report["anchor_quotient_witness_minus"] = anchor_quotient_witness(
            old_minus + new_representatives, minus_columns, -1, entry,
            prime, minus_width, alpha)
    if witness:
        plus_witness = quotient_witness(
            old_plus, new_representatives, plus_columns, 1, entry, prime,
            plus_width, L, witness_matrix)
        minus_witness = quotient_witness(
            old_minus, new_representatives, minus_columns, -1, entry, prime,
            minus_width, L, witness_matrix)
        report["quotient_witness_plus"] = plus_witness
        report["quotient_witness_minus"] = minus_witness
        expected_tail = min(max(L - 2, 0), 2 * s)
        remaining = 2 * s - expected_tail
        expected_orders = (remaining // 2, (remaining + 1) // 2,
                           expected_tail)
        assert plus_witness["block_orders"] == expected_orders
        assert minus_witness["block_orders"] == expected_orders
        tail_start = max(3, L - 2 * s + 1)
        expected_tail_orbits = [
            (0, j, 1, s)
            for j in range(tail_start, tail_start + expected_tail)
        ]
        assert [c for c in plus_witness["orbits"] if c[1] >= 3] == \
            expected_tail_orbits
        assert [c for c in minus_witness["orbits"] if c[1] >= 3] == \
            expected_tail_orbits
        assert all(item["filtered"] for item in
                   plus_witness.get("tail_projection_support", []))
        assert all(item["filtered"] for item in
                   minus_witness.get("tail_projection_support", []))
        plus_j1 = [c for c in plus_witness["orbits"] if c[1] == 1]
        minus_j1 = [c for c in minus_witness["orbits"] if c[1] == 1]
        assert [(i, j, u - 1, v + 1) for i, j, u, v in plus_j1] == \
            minus_j1
        assert [c for c in plus_witness["orbits"] if c[1] == 2] == \
            [c for c in minus_witness["orbits"] if c[1] == 2]
        # The uniform folded-body comparison starts at L >= j + 2 = 4.
        # The two smaller widths are finite base cases and can have
        # different parity zero patterns while both blocks remain invertible.
        if L >= 4:
            assert (plus_witness["zero_pattern"] ==
                    minus_witness["zero_pattern"])
        if witness_matrix and expected_tail:
            def normalized_tail(witness):
                matrix = witness["matrix_mod_p"]
                rows = witness["block_rows"][2]
                columns = list(range(len(matrix) - expected_tail,
                                     len(matrix)))
                answer = []
                for i, row in enumerate(rows):
                    answer.append([
                        matrix[row][column]
                        * pow(matrix[rows[j]][column], -1, prime) % prime
                        for j, column in enumerate(columns)
                    ])
                for i in range(len(answer)):
                    for j in range(i, len(answer)):
                        assert answer[i][j] == answer[0][j - i]
                return answer
            assert normalized_tail(plus_witness) == normalized_tail(
                minus_witness)
        report["closed_block_profile"] = expected_orders
        if chain_scan:
            report["candidate_chain_scan_plus"] = candidate_chain_scan(
                old_plus, new_representatives, plus_columns, 1, entry,
                prime, plus_width, plus_witness["block_rows"], alpha)
            report["candidate_chain_scan_minus"] = candidate_chain_scan(
                old_minus, new_representatives, minus_columns, -1, entry,
                prime, minus_width, minus_witness["block_rows"], alpha)
            if L >= 4:
                predicted_critical_chains(
                    s, L, 1,
                    report["candidate_chain_scan_plus"]["j1"]
                          ["pivot_orbits_by_order"]["lex"]["pivot_orbits"],
                    report["candidate_chain_scan_plus"]["j2"]
                          ["pivot_orbits_by_order"]["v_then_minus_u"]
                          ["pivot_orbits"])
                predicted_critical_chains(
                    s, L, -1,
                    report["candidate_chain_scan_minus"]["j1"]
                          ["pivot_orbits_by_order"]["lex"]["pivot_orbits"],
                    report["candidate_chain_scan_minus"]["j2"]
                          ["pivot_orbits_by_order"]["v_then_minus_u"]
                          ["pivot_orbits"])
            # At the separated endpoint L = 2s + 1 the body attaches to
            # the tail chart, so the stronger three-face support statement
            # is not the relevant normal form.  It is asserted only in the
            # overlap range where Notes 1297--1311 use it.
            if L < 2 * s + 1:
                for parity_report in (
                        report["candidate_chain_scan_plus"],
                        report["candidate_chain_scan_minus"]):
                    j1_groups = {
                        tuple(group) for group, _count in
                        parity_report["j1"]["pivot_orbits_by_order"]["lex"]
                        ["correction_support"]["groups"]
                    }
                    j2_groups = {
                        tuple(group) for group, _count in
                        parity_report["j2"]["pivot_orbits_by_order"]
                        ["v_then_minus_u"]["correction_support"]["groups"]
                    }
                    assert j1_groups == {(0, 1)}
                    assert j2_groups <= {(0, 0), (0, 1), (0, 2)}
    if exact_witness:
        report["exact_quotient_witness_plus"] = exact_quotient_witness(
            old_plus, new_representatives, plus_columns, 1, entry,
            plus_width)
        report["exact_quotient_witness_minus"] = exact_quotient_witness(
            old_minus, new_representatives, minus_columns, -1, entry,
            minus_width)
        plus_exact = report["exact_quotient_witness_plus"]
        minus_exact = report["exact_quotient_witness_minus"]
        if "tail_column_normalized" in plus_exact:
            assert (plus_exact["tail_column_normalized"] ==
                    minus_exact["tail_column_normalized"])
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("degrees", nargs="+", type=int)
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--witness", action="store_true")
    parser.add_argument("--witness-matrix", action="store_true")
    parser.add_argument("--exact-witness", action="store_true")
    parser.add_argument("--chain-scan", action="store_true")
    parser.add_argument("--anchor", action="store_true")
    parser.add_argument("--alpha", type=int, default=1)
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(args.s, degree, args.prime,
                    (args.witness or args.witness_matrix or
                     args.exact_witness or args.chain_scan),
                    args.witness_matrix, args.exact_witness,
                    args.chain_scan, args.anchor, args.alpha), flush=True)
    print("PASS: every requested clean endpoint jump has rank 4s")
