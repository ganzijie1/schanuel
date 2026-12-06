#!/usr/bin/env python3
"""Build a concrete combined interior/missing high-tail minor.

The missing columns are first aligned at fixed lambda and changed to the
consecutive low-degree basis of Note 1239.  A structural matching chooses
actual high-tail rows, after which the full combined determinant (including
the interior cross block) is evaluated modulo a prime.
"""

from __future__ import annotations

import argparse
import hashlib
import heapq
from collections import defaultdict, deque
from math import comb, factorial

from flint import nmod_mat


def multiply(left, right, prime):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] = (out[i + j] + a * b) % prime
    return out


def power(base, exponent, prime):
    out = [1]
    for _ in range(exponent):
        out = multiply(out, base, prime)
    return out


def aligned_slices(s, U):
    D = 2 * s + 1
    groups = defaultdict(list)
    for p in range(s):
        left = p + 2 - D
        groups[left].append((p, "odd"))
        for lam in range(left + 1, left + U + 1):
            groups[lam].append((p, "even"))
            groups[lam].append((p, "odd"))
        groups[left + U + 1].append((p, "right"))
    return groups


def normalized_missing_columns(s, U, prime):
    D = 2 * s + 1
    C = [0] * (D - 3) + [1, 2, 1]
    Y = [2, 3, 1]
    answer = []
    for lam, labels in sorted(aligned_slices(s, U).items()):
        polys = []
        for p, kind in labels:
            poly = power(Y, p, prime)
            if kind == "odd":
                poly = [0] + poly
            elif kind == "right":
                poly = multiply([1, 1], poly, prime)
            polys.append(poly)
        minimum = min(next(i for i, value in enumerate(poly) if value)
                      for poly in polys)
        size = len(polys)
        low = nmod_mat(size, size, prime)
        for i in range(size):
            degree = minimum + i
            for j, poly in enumerate(polys):
                if degree < len(poly):
                    low[i, j] = poly[degree]
        assert low.det()
        change = low.inv()
        maximum = max(len(poly) for poly in polys)
        raw = nmod_mat(maximum, size, prime)
        for i in range(maximum):
            for j, poly in enumerate(polys):
                if i < len(poly):
                    raw[i, j] = poly[i]
        normalized = raw * change
        for j in range(size):
            poly = [int(normalized[i, j]) for i in range(maximum)]
            while poly and poly[-1] == 0:
                poly.pop()
            full = multiply(C, poly, prime)
            answer.append((lam, full))
    return answer


def hopcroft_karp(adjacency, right_size):
    pair_left = [-1] * len(adjacency)
    pair_right = [-1] * right_size
    distance = [0] * len(adjacency)

    def bfs():
        queue = deque()
        found = False
        for u in range(len(adjacency)):
            if pair_left[u] < 0:
                distance[u] = 0
                queue.append(u)
            else:
                distance[u] = -1
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                mate = pair_right[v]
                if mate < 0:
                    found = True
                elif distance[mate] < 0:
                    distance[mate] = distance[u] + 1
                    queue.append(mate)
        return found

    def dfs(u):
        for v in adjacency[u]:
            mate = pair_right[v]
            if mate < 0 or (distance[mate] == distance[u] + 1 and dfs(mate)):
                pair_left[u] = v
                pair_right[v] = u
                return True
        distance[u] = -1
        return False

    matching = 0
    while bfs():
        for u in range(len(adjacency)):
            if pair_left[u] < 0 and dfs(u):
                matching += 1
    return matching, pair_left


def column_entry(poly, lam, q, degree, prime):
    level = degree - q + lam
    if level < 1:
        return 0
    index = degree - 2 * level
    if index < 0 or index >= len(poly):
        return 0
    return poly[index] * pow(factorial(level) % prime, -1, prime) % prime


def interior_poly(D, a, prime):
    poly = [0] * a
    poly.extend(comb(D - a, j) % prime for j in range(D - a + 1))
    return poly


def audit(s, prime, terminal_packet=False):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    K = s * (s + 1)
    width = 2 * s - 2
    T = 4 * s + 2
    maximum_degree = 2 * s * (s + 2) + 1
    L = (2 * s * s - s + 3) // 2
    missing = normalized_missing_columns(s, L - 1, prime)
    assert len(missing) == 2 * s * L

    base_rows = [(D + u, 2 * D + b)
                 for u in range(K) for b in range(width)]
    base_row_set = set(base_rows)
    candidate_rows = [(q, degree)
                      for degree in range(T, maximum_degree + 1)
                      for q in range(B)
                      if (q, degree) not in base_row_set]
    adjacency = []
    for lam, poly in missing:
        neighbors = [i for i, (q, degree) in enumerate(candidate_rows)
                     if column_entry(poly, lam, q, degree, prime)]
        assert neighbors
        adjacency.append(neighbors)
    matching, chosen = hopcroft_karp(adjacency, len(candidate_rows))
    assert matching == len(missing)
    base_columns = [(u, a) for u in range(K) for a in range(width)]
    base_polys = [interior_poly(D, a, prime) for _u, a in base_columns]

    base_size = len(base_columns)
    missing_size = len(missing)
    base_square = nmod_mat(base_size, base_size, prime)
    base_to_missing = nmod_mat(base_size, missing_size, prime)
    for i, (q, degree) in enumerate(base_rows):
        for j, ((u, a), poly) in enumerate(zip(base_columns, base_polys)):
            base_square[i, j] = column_entry(poly, u - a, q, degree, prime)
        for j, (lam, poly) in enumerate(missing):
            base_to_missing[i, j] = column_entry(poly, lam, q, degree, prime)
    assert base_square.det()

    candidate_to_base = nmod_mat(len(candidate_rows), base_size, prime)
    candidate_to_missing = nmod_mat(len(candidate_rows), missing_size, prime)
    for i, (q, degree) in enumerate(candidate_rows):
        for j, ((u, a), poly) in enumerate(zip(base_columns, base_polys)):
            candidate_to_base[i, j] = column_entry(
                poly, u - a, q, degree, prime)
        for j, (lam, poly) in enumerate(missing):
            candidate_to_missing[i, j] = column_entry(
                poly, lam, q, degree, prime)
    schur = (candidate_to_missing
             - candidate_to_base * base_square.inv() * base_to_missing)
    terminal_packet_rank_increment = None
    terminal_extended_rank = None
    terminal_extended_columns = None
    terminal_new_pivot_columns = None
    terminal_new_pivot_slice_data = None
    terminal_new_pivot_row_data = None
    terminal_new_pivot_minor_nonzero = None
    terminal_explicit_minor_nonzero = None
    terminal_explicit_minor_values = None
    terminal_explicit_row_indices = None
    terminal_augmented_closed_determinant_nonzero = None
    terminal_augmented_row_data = None
    if terminal_packet:
        extended_missing = normalized_missing_columns(s, L, prime)
        terminal_extended_columns = len(extended_missing)
        base_to_extended = nmod_mat(base_size, len(extended_missing), prime)
        candidate_to_extended = nmod_mat(
            len(candidate_rows), len(extended_missing), prime)
        for i, (q, degree) in enumerate(base_rows):
            for j, (lam, poly) in enumerate(extended_missing):
                base_to_extended[i, j] = column_entry(
                    poly, lam, q, degree, prime)
        for i, (q, degree) in enumerate(candidate_rows):
            for j, (lam, poly) in enumerate(extended_missing):
                candidate_to_extended[i, j] = column_entry(
                    poly, lam, q, degree, prime)
        extended_schur = (candidate_to_extended
                          - candidate_to_base * base_square.inv()
                          * base_to_extended)
        terminal_extended_rank = extended_schur.rank()
        terminal_packet_rank_increment = terminal_extended_rank - missing_size
        prefix_reduced, prefix_rank = schur.transpose().rref()
        assert prefix_rank == missing_size
        prefix_row_indices = [
            next(j for j in range(prefix_reduced.ncols())
                 if prefix_reduced[i, j])
            for i in range(prefix_rank)]
        prefix_square = nmod_mat(missing_size, missing_size, prime)
        extended_on_prefix = nmod_mat(
            missing_size, len(extended_missing), prime)
        for i, old_i in enumerate(prefix_row_indices):
            for j in range(missing_size):
                prefix_square[i, j] = schur[old_i, j]
            for j in range(len(extended_missing)):
                extended_on_prefix[i, j] = extended_schur[old_i, j]
        quotient_extended = (extended_schur
                             - schur * prefix_square.inv()
                             * extended_on_prefix)
        quotient_reduced, quotient_rank = quotient_extended.rref()
        assert quotient_rank == terminal_packet_rank_increment
        terminal_new_pivot_columns = [
            next(j for j in range(quotient_reduced.ncols())
                 if quotient_reduced[i, j])
            for i in range(quotient_rank)]
        terminal_new_pivot_slice_data = []
        for j in terminal_new_pivot_columns:
            lam, poly = extended_missing[j]
            mu = next(i for i, value in enumerate(poly) if value)
            top = max(i for i, value in enumerate(poly) if value)
            terminal_new_pivot_slice_data.append((j, lam, mu, top))
        terminal_block = nmod_mat(
            len(candidate_rows), quotient_rank, prime)
        for i in range(len(candidate_rows)):
            for j, old_j in enumerate(terminal_new_pivot_columns):
                terminal_block[i, j] = quotient_extended[i, old_j]
        terminal_row_reduced, terminal_row_rank = terminal_block.transpose().rref()
        assert terminal_row_rank == quotient_rank
        terminal_row_indices = [
            next(j for j in range(terminal_row_reduced.ncols())
                 if terminal_row_reduced[i, j])
            for i in range(terminal_row_rank)]
        terminal_new_pivot_row_data = []
        terminal_minor = nmod_mat(quotient_rank, quotient_rank, prime)
        for i, old_i in enumerate(terminal_row_indices):
            q, degree = candidate_rows[old_i]
            H = 2 * q - (D - 1) - degree
            terminal_new_pivot_row_data.append((old_i, q, degree, H))
            for j in range(quotient_rank):
                terminal_minor[i, j] = terminal_block[old_i, j]
        terminal_new_pivot_minor_nonzero = bool(terminal_minor.det())
        if s % 2 == 0:
            half = s // 2
            lam0 = L - 2 * s + 1
            expected_slice_pairs = ([(lam0 + j, 2 * s - 2)
                                     for j in range(half + 1)]
                                    + [(lam0 + j, 2 * s - 1)
                                       for j in range(1, half)])
            actual_slice_pairs = [(lam, mu) for _j, lam, mu, _top
                                  in terminal_new_pivot_slice_data]
            assert set(actual_slice_pairs) == set(expected_slice_pairs), (
                s, actual_slice_pairs, expected_slice_pairs)
            terminal_candidate_index = {
                row: i for i, row in enumerate(candidate_rows)}
            explicit_row_indices = [
                terminal_candidate_index[(B - s + i, 8 * s - 1)]
                for i in range(s)]
            terminal_explicit_row_indices = explicit_row_indices
            explicit_minor = nmod_mat(s, s, prime)
            for i, old_i in enumerate(explicit_row_indices):
                for j, old_j in enumerate(terminal_new_pivot_columns):
                    explicit_minor[i, j] = quotient_extended[old_i, old_j]
            terminal_explicit_minor_nonzero = bool(explicit_minor.det())
            if s <= 6:
                half_prime = prime // 2
                terminal_explicit_minor_values = [
                    [int(explicit_minor[i, j]) - prime
                     if int(explicit_minor[i, j]) > half_prime
                     else int(explicit_minor[i, j])
                     for j in range(s)] for i in range(s)]
    column_low_labels = []
    column_high_labels = []
    for lam, poly in missing:
        minimum_degree = next(i for i, value in enumerate(poly) if value)
        maximum_polynomial_degree = max(i for i, value in enumerate(poly) if value)
        column_low_labels.append(2 * lam + minimum_degree - (D - 1))
        column_high_labels.append(
            2 * lam + maximum_polynomial_degree - (D - 1))
    support_violations = 0
    diagonal_changes = 0
    diagonal_groups = defaultdict(lambda: ([], []))
    for i, (q, degree) in enumerate(candidate_rows):
        row_label = 2 * q - (D - 1) - degree
        for j, column_label in enumerate(column_low_labels):
            if row_label < column_label and schur[i, j]:
                support_violations += 1
            if row_label == column_label:
                if schur[i, j] != candidate_to_missing[i, j]:
                    diagonal_changes += 1
    for i, (q, degree) in enumerate(candidate_rows):
        label = 2 * q - (D - 1) - degree
        diagonal_groups[label][0].append(i)
    for j, label in enumerate(column_low_labels):
        diagonal_groups[label][1].append(j)
    diagonal_rank_defects = []
    for label, (row_indices, column_indices) in diagonal_groups.items():
        if not row_indices or not column_indices:
            continue
        block = nmod_mat(len(row_indices), len(column_indices), prime)
        for i, old_i in enumerate(row_indices):
            for j, old_j in enumerate(column_indices):
                block[i, j] = schur[old_i, old_j]
        expected_rank = min(len(row_indices), len(column_indices))
        if block.rank() != expected_rank:
            diagonal_rank_defects.append(
                (label, len(row_indices), len(column_indices), block.rank()))

    # Earliest-deadline interval matching on the actual Schur entries.
    row_order = sorted(
        range(len(candidate_rows)),
        key=lambda i: (2 * candidate_rows[i][0] - (D - 1)
                       - candidate_rows[i][1],
                       candidate_rows[i][0], candidate_rows[i][1]))
    column_order = sorted(
        range(missing_size),
        key=lambda j: (column_high_labels[j], column_low_labels[j],
                       missing[j][0], j))
    unused_rows = set(row_order)
    greedy_row_for_column = [-1] * missing_size
    for j in column_order:
        chosen_row = -1
        for i in row_order:
            if i not in unused_rows:
                continue
            q, degree = candidate_rows[i]
            label = 2 * q - (D - 1) - degree
            if label < column_low_labels[j]:
                continue
            if label > column_high_labels[j]:
                break
            if schur[i, j]:
                chosen_row = i
                break
        if chosen_row < 0:
            break
        greedy_row_for_column[j] = chosen_row
        unused_rows.remove(chosen_row)
    greedy_matching_ok = all(i >= 0 for i in greedy_row_for_column)
    greedy_determinant = 0
    greedy_rows = []
    if greedy_matching_ok:
        greedy_rows = [candidate_rows[i] for i in greedy_row_for_column]
        greedy_minor = nmod_mat(missing_size, missing_size, prime)
        for i, old_i in enumerate(greedy_row_for_column):
            for j in range(missing_size):
                greedy_minor[i, j] = schur[old_i, j]
        greedy_determinant = int(greedy_minor.det())

    # Terminal-first interval construction from the closed Ferrers profile.
    # Reserve its explicit bottom-label triangle, then run earliest deadline
    # on the remaining columns and rows.  This tests the proposed all-order
    # row formula against the actual Schur complement, not only its support.
    a_terminal = (s - 1) // 2
    lambda_terminal = L - s - a_terminal
    h_terminal = 2 * L - 2 * s - 2
    row_index = {row: i for i, row in enumerate(candidate_rows)}
    key_to_columns = defaultdict(list)
    for j, (lam, _poly) in enumerate(missing):
        key_to_columns[(lam, column_low_labels[j])].append(j)
    terminal_row_for_column = {}
    for j_terminal in range(a_terminal + 1):
        maximum_t = (2 * a_terminal - 1 if j_terminal == 0
                     else 2 * (a_terminal - j_terminal))
        for t_terminal in range(maximum_t + 1):
            key = (lambda_terminal + j_terminal, h_terminal - t_terminal)
            assert len(key_to_columns[key]) == 1, (s, key, key_to_columns[key])
            column = key_to_columns[key][0]
            q = B - 1 - j_terminal
            degree = 2 * q - (D - 1) - column_low_labels[column]
            terminal_row_for_column[column] = row_index[(q, degree)]
    terminal_used_rows = set(terminal_row_for_column.values())
    assert len(terminal_used_rows) == len(terminal_row_for_column)
    terminal_first_row_for_column = [-1] * missing_size
    for column, old_i in terminal_row_for_column.items():
        terminal_first_row_for_column[column] = old_i
    terminal_unused_rows = set(range(len(candidate_rows))) - terminal_used_rows
    terminal_remaining_columns = sorted(
        (j for j in range(missing_size)
         if j not in terminal_row_for_column),
        key=lambda j: (column_high_labels[j], column_low_labels[j],
                       missing[j][0], j))
    for j in terminal_remaining_columns:
        chosen_row = -1
        for i in row_order:
            if i not in terminal_unused_rows:
                continue
            q, degree = candidate_rows[i]
            label = 2 * q - (D - 1) - degree
            if label < column_low_labels[j]:
                continue
            if label > column_high_labels[j]:
                break
            if schur[i, j]:
                chosen_row = i
                break
        if chosen_row < 0:
            break
        terminal_first_row_for_column[j] = chosen_row
        terminal_unused_rows.remove(chosen_row)
    terminal_first_matching_ok = all(
        i >= 0 for i in terminal_first_row_for_column)
    terminal_first_determinant = 0
    if terminal_first_matching_ok:
        terminal_first_minor = nmod_mat(missing_size, missing_size, prime)
        for i, old_i in enumerate(terminal_first_row_for_column):
            for j in range(missing_size):
                terminal_first_minor[i, j] = schur[old_i, j]
        terminal_first_determinant = int(terminal_first_minor.det())

    # Closed odd-order construction of Notes 1245--1246: displaced terminal
    # rows first, then descending top rows at each bottom label, skipping the
    # already used terminal rows.
    odd_closed_matching_ok = None
    odd_closed_determinant = 0
    if s % 2 == 1:
        a_odd = (s - 1) // 2
        lambda_odd = L - s - a_odd
        h_odd = 2 * L - 2 * s - 2
        odd_row_for_column = [-1] * missing_size
        odd_terminal_rows = set()
        odd_terminal_columns = set()
        for j_odd in range(a_odd + 1):
            maximum_t = (2 * a_odd - 1 if j_odd == 0
                         else 2 * (a_odd - j_odd))
            for t_odd in range(maximum_t, -1, -1):
                low = h_odd - t_odd
                key = (lambda_odd + j_odd, low)
                assert len(key_to_columns[key]) == 1
                column = key_to_columns[key][0]
                if j_odd == 0:
                    if t_odd >= a_odd:
                        H = h_odd - 2 * (t_odd - a_odd)
                        q = B - 1
                    else:
                        H = h_odd + 1
                        q = B - 1 - t_odd
                else:
                    m_odd = a_odd - j_odd
                    if t_odd >= m_odd:
                        H = h_odd + 2 * j_odd
                        q = B - 1 - (t_odd - m_odd)
                    else:
                        H = h_odd + 2 * j_odd + 1
                        q = B - 1 - t_odd
                degree = 2 * q - (D - 1) - H
                old_i = row_index[(q, degree)]
                odd_row_for_column[column] = old_i
                odd_terminal_columns.add(column)
                odd_terminal_rows.add((H, q))
        odd_columns_by_label = defaultdict(list)
        for column, (lam, _poly) in enumerate(missing):
            if column not in odd_terminal_columns:
                odd_columns_by_label[column_low_labels[column]].append(
                    (lam, column))
        for H, columns in odd_columns_by_label.items():
            upper = min(B - 1, (maximum_degree + (D - 1) + H) // 2)
            q = upper
            for _lam, column in sorted(columns):
                while (H, q) in odd_terminal_rows:
                    q -= 1
                degree = 2 * q - (D - 1) - H
                odd_row_for_column[column] = row_index[(q, degree)]
                q -= 1
        odd_closed_matching_ok = (all(i >= 0 for i in odd_row_for_column)
                                  and len(set(odd_row_for_column))
                                  == missing_size)
        if odd_closed_matching_ok:
            odd_closed_minor = nmod_mat(missing_size, missing_size, prime)
            for i, old_i in enumerate(odd_row_for_column):
                for j in range(missing_size):
                    odd_closed_minor[i, j] = schur[old_i, j]
            odd_closed_determinant = int(odd_closed_minor.det())

    even_closed_matching_ok = None
    even_closed_determinant = 0
    if s % 2 == 0:
        even_row_for_column = [-1] * missing_size
        even_terminal_rows = set()
        even_terminal_columns = set(terminal_row_for_column)
        for column, old_i in terminal_row_for_column.items():
            even_row_for_column[column] = old_i
            q, degree = candidate_rows[old_i]
            H = 2 * q - (D - 1) - degree
            even_terminal_rows.add((H, q))
        even_columns_by_label = defaultdict(list)
        for column, (lam, _poly) in enumerate(missing):
            if column not in even_terminal_columns:
                even_columns_by_label[column_low_labels[column]].append(
                    (lam, column))
        hstar_even = 2 * L - 2 * s - 2
        for H, columns in even_columns_by_label.items():
            upper = min(B - 1, (maximum_degree + (D - 1) + H) // 2)
            base_q = upper
            for _lam, column in sorted(columns):
                while (H, base_q) in even_terminal_rows:
                    base_q -= 1
                q = base_q
                base_q -= 1
                target_H = H
                degree = 2 * q - (D - 1) - target_H
                reserved = (D <= q < D + K
                            and 2 * D <= degree < 2 * D + width)
                if reserved:
                    delta = 6 * s - degree
                    h = hstar_even - H
                    q += delta + h
                    target_H += delta + h
                    degree = 2 * q - (D - 1) - target_H
                even_row_for_column[column] = row_index[(q, degree)]
        even_closed_matching_ok = (all(i >= 0 for i in even_row_for_column)
                                   and len(set(even_row_for_column))
                                   == missing_size)
        if even_closed_matching_ok:
            even_closed_minor = nmod_mat(missing_size, missing_size, prime)
            for i, old_i in enumerate(even_row_for_column):
                for j in range(missing_size):
                    even_closed_minor[i, j] = schur[old_i, j]
            even_closed_determinant = int(even_closed_minor.det())
            if terminal_packet:
                occupied_prefix_rows = set(even_row_for_column)
                extended_on_closed_rows = nmod_mat(
                    missing_size, len(extended_missing), prime)
                for i, old_i in enumerate(even_row_for_column):
                    for j in range(len(extended_missing)):
                        extended_on_closed_rows[i, j] = extended_schur[
                            old_i, j]
                closed_quotient_extended = (
                    extended_schur
                    - schur * even_closed_minor.inv()
                    * extended_on_closed_rows)
                available_terminal_rows = [
                    i for i in range(len(candidate_rows))
                    if i not in occupied_prefix_rows]
                available_terminal_block = nmod_mat(
                    len(available_terminal_rows), s, prime)
                for i, old_i in enumerate(available_terminal_rows):
                    for j, old_j in enumerate(terminal_new_pivot_columns):
                        available_terminal_block[i, j] = (
                            closed_quotient_extended[old_i, old_j])
                available_reduced, available_rank = (
                    available_terminal_block.transpose().rref())
                assert available_rank == s
                available_local_rows = [
                    next(j for j in range(available_reduced.ncols())
                         if available_reduced[i, j])
                    for i in range(s)]
                augmented_terminal_rows = [
                    available_terminal_rows[i] for i in available_local_rows]
                terminal_augmented_row_data = []
                for old_i in augmented_terminal_rows:
                    q, degree = candidate_rows[old_i]
                    H = 2 * q - (D - 1) - degree
                    terminal_augmented_row_data.append((q, degree, H))
                expected_augmented_rows = [
                    (B - 1, 6 * s + i,
                     2 * (B - 1) - (D - 1) - (6 * s + i))
                    for i in range(s)]
                assert terminal_augmented_row_data == expected_augmented_rows, (
                    s, terminal_augmented_row_data, expected_augmented_rows)
                augmented_size = missing_size + s
                augmented_minor = nmod_mat(
                    augmented_size, augmented_size, prime)
                augmented_rows = (even_row_for_column
                                  + augmented_terminal_rows)
                for i, old_i in enumerate(augmented_rows):
                    for j in range(missing_size):
                        augmented_minor[i, j] = schur[old_i, j]
                    for j, old_j in enumerate(
                            terminal_new_pivot_columns, missing_size):
                        augmented_minor[i, j] = extended_schur[old_i, old_j]
                terminal_augmented_closed_determinant_nonzero = bool(
                    augmented_minor.det())
    greedy_rows_by_degree = defaultdict(list)
    for q, degree in greedy_rows:
        greedy_rows_by_degree[degree].append(q)
    reduced, rank = schur.transpose().rref()
    assert rank == missing_size
    schur_row_indices = [
        next(j for j in range(reduced.ncols()) if reduced[i, j])
        for i in range(rank)]
    missing_rows = [candidate_rows[i] for i in schur_row_indices]
    schur_minor = nmod_mat(missing_size, missing_size, prime)
    for i, old_i in enumerate(schur_row_indices):
        for j in range(missing_size):
            schur_minor[i, j] = schur[old_i, j]
    schur_determinant = int(schur_minor.det())
    assert schur_determinant

    rows = base_rows + missing_rows
    size = len(rows)
    matrix = nmod_mat(size, size, prime)
    for i in range(base_size):
        for j in range(base_size):
            matrix[i, j] = base_square[i, j]
        for j in range(missing_size):
            matrix[i, base_size + j] = base_to_missing[i, j]
    for i, old_i in enumerate(schur_row_indices, base_size):
        for j in range(base_size):
            matrix[i, j] = candidate_to_base[old_i, j]
        for j in range(missing_size):
            matrix[i, base_size + j] = candidate_to_missing[old_i, j]
    determinant = int(matrix.det())
    assert determinant
    if s % 2 == 0:
        q0 = 5 * s // 2 + 1
        plateau_start = s - 1
        extra_start = s + 1
    else:
        q0 = (5 * s + 3) // 2
        plateau_start = max(0, s - 4)
        extra_start = s + 2
    expected_main = set()
    for r in range(2 * s):
        extras = (0 if r < extra_start
                  else (r - extra_start) // 2 + 1)
        q_min = q0 + r - (1 if r >= plateau_start else 0) + extras
        q_max = B - 1
        if s % 2 == 0 and r == 2 * s - 1:
            q_max -= s
        expected_main.update((q, 6 * s + r)
                             for q in range(q_min, q_max + 1))
    actual_main = {(q, degree) for q, degree in missing_rows
                   if degree >= 6 * s}
    main_formula_verified = actual_main == expected_main
    main_formula_symmetric_difference = len(actual_main ^ expected_main)
    main_formula_only_expected = sorted(expected_main - actual_main)[:8]
    main_formula_only_actual = sorted(actual_main - expected_main)[:8]
    row_label_histogram = defaultdict(int)
    rows_by_degree = defaultdict(list)
    for q, degree in missing_rows:
        row_label_histogram[2 * q - (D - 1) - degree] += 1
        rows_by_degree[degree].append(q)
    selected_labels = [2 * q - (D - 1) - degree
                       for q, degree in missing_rows]
    thresholds = sorted(set(selected_labels + column_low_labels
                            + column_high_labels))
    suffix_margins = [
        sum(label >= h for label in selected_labels)
        - sum(label >= h for label in column_low_labels)
        for h in thresholds]
    prefix_margins = [
        sum(label <= h for label in selected_labels)
        - sum(label <= h for label in column_high_labels)
        for h in thresholds]
    intervals = sorted(zip(column_low_labels, column_high_labels))
    available_intervals = []
    interval_index = 0
    interval_greedy_ok = True
    for row_label in sorted(selected_labels):
        while (interval_index < len(intervals)
               and intervals[interval_index][0] <= row_label):
            low, high = intervals[interval_index]
            heapq.heappush(available_intervals, high)
            interval_index += 1
        if not available_intervals:
            interval_greedy_ok = False
            break
        high = heapq.heappop(available_intervals)
        if high < row_label:
            interval_greedy_ok = False
            break
    interval_greedy_ok = (interval_greedy_ok
                          and interval_index == len(intervals)
                          and not available_intervals)
    assert interval_greedy_ok
    return {"s": s, "minor_size": size, "prime": prime,
            "structural_matching": True,
            "schur_rank": rank,
            "terminal_extended_columns": terminal_extended_columns,
            "terminal_extended_rank": terminal_extended_rank,
            "terminal_packet_rank_increment": terminal_packet_rank_increment,
            "terminal_new_pivot_columns": terminal_new_pivot_columns,
            "terminal_new_pivot_slice_data": terminal_new_pivot_slice_data,
            "terminal_new_pivot_row_data": terminal_new_pivot_row_data,
            "terminal_new_pivot_minor_nonzero":
                terminal_new_pivot_minor_nonzero,
            "terminal_explicit_minor_nonzero":
                terminal_explicit_minor_nonzero,
            "terminal_explicit_minor_values":
                terminal_explicit_minor_values,
            "terminal_augmented_closed_determinant_nonzero":
                terminal_augmented_closed_determinant_nonzero,
            "terminal_augmented_row_data": terminal_augmented_row_data,
            "schur_low_label_support_violations": support_violations,
            "schur_diagonal_changes": diagonal_changes,
            "schur_diagonal_rank_defects": diagonal_rank_defects,
            "earliest_deadline_matching": greedy_matching_ok,
            "earliest_deadline_determinant_nonzero": bool(greedy_determinant),
            "earliest_deadline_rows_sha256": hashlib.sha256(
                repr(greedy_rows).encode("ascii")).hexdigest()[:16]
                if greedy_rows else None,
            "terminal_first_matching": terminal_first_matching_ok,
            "terminal_first_triangle_size": len(terminal_row_for_column),
            "terminal_first_determinant_nonzero":
                bool(terminal_first_determinant),
            "odd_closed_matching": odd_closed_matching_ok,
            "odd_closed_determinant_nonzero":
                bool(odd_closed_determinant) if s % 2 else None,
            "even_closed_matching": even_closed_matching_ok,
            "even_closed_determinant_nonzero":
                bool(even_closed_determinant) if s % 2 == 0 else None,
            "earliest_deadline_degree_slices": [
                (degree, min(qs), max(qs), len(qs))
                for degree, qs in sorted(greedy_rows_by_degree.items())],
            "schur_determinant": schur_determinant,
            "combined_determinant_nonzero": True,
            "determinant": determinant,
            "selected_row_label_span":
                (min(row_label_histogram), max(row_label_histogram)),
            "selected_rows_sha256": hashlib.sha256(
                repr(missing_rows).encode("ascii")).hexdigest()[:16],
            "main_ferrers_formula_verified": main_formula_verified,
            "main_formula_symmetric_difference":
                main_formula_symmetric_difference,
            "main_formula_only_expected": main_formula_only_expected,
            "main_formula_only_actual": main_formula_only_actual,
            "minimum_suffix_hall_margin": min(suffix_margins),
            "minimum_prefix_hall_margin": min(prefix_margins),
            "interval_greedy_perfect_matching": interval_greedy_ok,
            "selected_row_label_histogram":
                sorted(row_label_histogram.items()),
            "selected_degree_slices": [
                (degree, min(qs), max(qs), len(qs))
                for degree, qs in sorted(rows_by_degree.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument("--terminal-packet", action="store_true")
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime, args.terminal_packet), flush=True)
