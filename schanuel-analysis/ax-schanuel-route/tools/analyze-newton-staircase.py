#!/usr/bin/env python3
"""Combinatorics of the Newton signed-grid terminal matrix."""

from __future__ import annotations

import argparse
import importlib.util
import math
from collections import Counter, deque
from pathlib import Path

from flint import nmod_mat


_SPEC = importlib.util.spec_from_file_location(
    "terminal_parity_formula", Path(__file__).with_name("terminal-parity-formula.py")
)
assert _SPEC is not None and _SPEC.loader is not None
_TERMINAL = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_TERMINAL)
terminal_data = _TERMINAL.terminal_data


def selected_rows(L: int):
    data = terminal_data(L)
    rows: list[tuple[int, int]] = []
    block = 2 * L + 1
    for q in range(data["jets"]):
        relation_block = q // block
        depth = (3 * relation_block + 1) // 2
        left = -L - q + depth
        right = L + q - depth
        rows.extend((q, n) for n in range(left, right + 1))

    base = data["terminal_left"]
    trace = data["trace_kernel"]
    if trace > 0 and base % 2:
        base += 1
    elif trace < 0 and base % 2 == 0:
        base += 1
    terminal_right = L + data["jets"] - (
        3 * (data["jets"] // block) + 1
    ) // 2
    comb = (
        [n for n in range(base, terminal_right + 1) if n % 2 == 0][
            : data["even_quota"]
        ]
        + [n for n in range(base, terminal_right + 1) if n % 2][
            : data["odd_quota"]
        ]
    )
    rows.extend((data["jets"], n) for n in sorted(comb))
    return rows, data


def columns(L: int):
    return [
        (e, r, u, v)
        for e in range(-L, L + 1)
        for r in range(L - abs(e) + 1)
        for u in range(2 * L + 1)
        for v in range(2 * L + 1)
    ]


def graph(L: int, hahn_walks: bool):
    rows, data = selected_rows(L)
    row_index = {label: index for index, label in enumerate(rows)}
    cols = columns(L)
    adjacency = []
    edge_h = {}
    for column_index, (e, r, k, ell) in enumerate(cols):
        edges = []
        for label, target in row_index.items():
            q, n = label
            for h in range(abs(e) + r + 1):
                if q < r + h:
                    continue
                spectral_order = q - r - h
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if hahn_walks:
                    reachable = (
                        u >= k
                        and (u - k) % 2 == 0
                        and v >= ell
                        and (v - ell) % 2 == 0
                    )
                else:
                    reachable = u == k and v == ell
                if reachable:
                    edges.append(target)
                    edge_h[column_index, target] = h
                    break
        # The same row can be reached through more than one unit coefficient.
        if edges:
            edges = sorted(set(edges), key=lambda row: (edge_h[column_index, row], row))
        adjacency.append(edges)
    return cols, rows, adjacency, edge_h, data


def hopcroft_karp(adjacency, row_count: int):
    column_count = len(adjacency)
    match_c = [-1] * column_count
    match_r = [-1] * row_count
    distance = [0] * column_count

    def bfs():
        queue = deque()
        found = False
        for column in range(column_count):
            if match_c[column] < 0:
                distance[column] = 0
                queue.append(column)
            else:
                distance[column] = -1
        while queue:
            column = queue.popleft()
            for row in adjacency[column]:
                other = match_r[row]
                if other < 0:
                    found = True
                elif distance[other] < 0:
                    distance[other] = distance[column] + 1
                    queue.append(other)
        return found

    def dfs(column: int):
        for row in adjacency[column]:
            other = match_r[row]
            if other < 0 or (
                distance[other] == distance[column] + 1 and dfs(other)
            ):
                match_c[column] = row
                match_r[row] = column
                return True
        distance[column] = -1
        return False

    while bfs():
        for column in range(column_count):
            if match_c[column] < 0:
                dfs(column)
    return match_c, match_r


def has_alternating_cycle(adjacency, match_c, match_r):
    directed = [[] for _ in adjacency]
    for column, rows in enumerate(adjacency):
        for row in rows:
            other = match_r[row]
            if other >= 0 and other != column:
                directed[column].append(other)
    color = [0] * len(directed)

    def visit(vertex):
        color[vertex] = 1
        for neighbor in directed[vertex]:
            if color[neighbor] == 1 or (color[neighbor] == 0 and visit(neighbor)):
                return True
        color[vertex] = 2
        return False

    return any(color[v] == 0 and visit(v) for v in range(len(directed)))


def hahn_power_coefficients(L: int, maximum: int, prime: int):
    """Coefficients of X^m in the monic centered-Hahn basis modulo prime."""
    N = 2 * L
    coefficients = [[0] * (N + 1) for _ in range(maximum + 1)]
    coefficients[0][0] = 1
    betas = [0] * (N + 1)
    for n in range(1, N + 1):
        numerator = n * n * ((N + 1) ** 2 - n * n)
        denominator = 4 * (4 * n * n - 1)
        betas[n] = numerator * pow(denominator, -1, prime) % prime
    for power in range(maximum):
        for degree, value in enumerate(coefficients[power]):
            if not value:
                continue
            if degree < N:
                coefficients[power + 1][degree + 1] += value
            if degree:
                coefficients[power + 1][degree - 1] += value * betas[degree]
        coefficients[power + 1] = [value % prime for value in coefficients[power + 1]]
    return coefficients


def tanh_power_coefficients(N: int, maximum: int, prime: int):
    """Coefficients [x^m] tanh(x/2)^k modulo prime."""
    tanh = [0] * (maximum + 1)
    inverse_two = pow(2, -1, prime)
    for degree in range(maximum):
        square = sum(
            tanh[first] * tanh[degree - first]
            for first in range(degree + 1)
        ) % prime
        numerator = (1 if degree == 0 else 0) - square
        tanh[degree + 1] = numerator * inverse_two * pow(degree + 1, -1, prime) % prime

    coefficients = [[0] * (N + 1) for _ in range(maximum + 1)]
    coefficients[0][0] = 1
    current = [0] * (maximum + 1)
    current[0] = 1
    for power in range(1, N + 1):
        following = [0] * (maximum + 1)
        for first, first_value in enumerate(current):
            if not first_value:
                continue
            for second in range(1, maximum - first + 1, 2):
                if tanh[second]:
                    following[first + second] += first_value * tanh[second]
        current = [value % prime for value in following]
        for degree, value in enumerate(current):
            coefficients[degree][power] = value
    return coefficients


def unit_coefficients(e: int, r: int):
    """Coefficients of (1+t)^|e| (2+t)^r."""
    values = [0] * (abs(e) + r + 1)
    for first in range(abs(e) + 1):
        for second in range(r + 1):
            values[first + second] += (
                math.comb(abs(e), first)
                * math.comb(r, second)
                * 2 ** (r - second)
            )
    return values


def transformed_matrix(L: int, prime: int):
    rows, _data = selected_rows(L)
    cols = columns(L)
    maximum = max(q for q, _n in rows)
    powers = hahn_power_coefficients(L, maximum, prime)
    inverse_factorials = [pow(math.factorial(n), -1, prime) for n in range(maximum + 1)]
    matrix = nmod_mat(len(rows), len(cols), prime)
    for column, (e, r, k, ell) in enumerate(cols):
        units = unit_coefficients(e, r)
        for row, (q, n) in enumerate(rows):
            value = 0
            for h, unit in enumerate(units):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                value += (
                    unit
                    * powers[u][k]
                    * powers[v][ell]
                    * inverse_factorials[u]
                    * inverse_factorials[v]
                )
            if value % prime:
                matrix[row, column] = value % prime
    return rows, cols, matrix


def transformed_matrix_rank(L: int, prime: int):
    _rows, _cols, matrix = transformed_matrix(L, prime)
    return matrix.rank()


def tanh_transformed_matrix_rank(
    L: int,
    prime: int,
    pure_amplitude: bool = False,
    amplitude_cutoff: int | None = None,
):
    rows, _data = selected_rows(L)
    cols = columns(L)
    maximum = max(q for q, _n in rows)
    coefficients = tanh_power_coefficients(2 * L, maximum, prime)
    matrix = nmod_mat(len(rows), len(cols), prime)
    for column, (e, r, k, ell) in enumerate(cols):
        units = [1] if pure_amplitude else unit_coefficients(e, r)
        if amplitude_cutoff is not None:
            units = units[: amplitude_cutoff + 1]
        for row, (q, n) in enumerate(rows):
            value = 0
            for h, unit in enumerate(units):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                value += unit * coefficients[u][k] * coefficients[v][ell]
            if value % prime:
                matrix[row, column] = value % prime
    return matrix.rank()


def flag_profile(L: int):
    rows, data = selected_rows(L)
    cols = columns(L)
    max_order = max(q for q, _n in rows)
    column_weights = Counter(r + k + ell for e, r, k, ell in cols)
    row_orders = Counter(q for q, _n in rows)
    cumulative_columns = 0
    cumulative_rows = 0
    slack = []
    for order in range(max_order + 1):
        cumulative_columns += column_weights[order]
        cumulative_rows += row_orders[order]
        slack.append(cumulative_columns - cumulative_rows)
    return {
        "degree": L,
        "terminal_order": data["jets"],
        "flag_min_slack": min(slack),
        "flag_max_slack": max(slack),
        "flag_equality_orders": [order for order, value in enumerate(slack) if value == 0],
    }


def collision_profile(L: int, limit: int = 12):
    groups = {}
    for column in columns(L):
        e, r, k, ell = column
        groups.setdefault((r + k + ell, e + k - ell), []).append(column)
    rows, data = selected_rows(L)
    row_set = set(rows)
    ordered = sorted(groups.items(), key=lambda item: (-len(item[1]), item[0]))
    return {
        "degree": L,
        "terminal_order": data["jets"],
        "collision_class_count": len(groups),
        "max_collision_size": len(ordered[0][1]),
        "classes_with_selected_leading_row": sum(label in row_set for label in groups),
        "largest_classes": [
            {
                "label": label,
                "size": len(group),
                "selected_leading_row": label in row_set,
                "pairs": [(column[2], column[3]) for column in group]
                if len(group) <= 20
                else None,
            }
            for label, group in ordered[:limit]
        ],
    }


def analyze(
    L: int,
    hahn_walks: bool,
    matrix_rank: bool,
    tanh_rank: bool,
    pure_tanh_rank: bool,
    tanh_amplitude_cutoff: int | None,
    prime: int,
):
    cols, rows, adjacency, edge_h, data = graph(L, hahn_walks)
    match_c, match_r = hopcroft_karp(adjacency, len(rows))
    matched = sum(row >= 0 for row in match_c)
    h_profile = Counter(
        edge_h[column, row] for column, row in enumerate(match_c) if row >= 0
    )
    leading_collisions = Counter()
    for column, edges in enumerate(adjacency):
        for row in edges:
            if edge_h[column, row] == 0:
                leading_collisions[row] += 1
    max_order = max(q for q, _n in rows)
    column_weights = Counter(r + k + ell for e, r, k, ell in cols)
    row_orders = Counter(q for q, _n in rows)
    cumulative_columns = 0
    cumulative_rows = 0
    flag_slack = []
    for order in range(max_order + 1):
        cumulative_columns += column_weights[order]
        cumulative_rows += row_orders[order]
        flag_slack.append(cumulative_columns - cumulative_rows)
    result = {
        "degree": L,
        "model": "Hahn walks" if hahn_walks else "unreduced leading terms",
        "terminal_order": data["jets"],
        "columns": len(cols),
        "rows": len(rows),
        "edges": sum(map(len, adjacency)),
        "matching_size": matched,
        "perfect_matching": matched == len(cols) == len(rows),
        "matching_h_profile": dict(sorted(h_profile.items())),
        "h0_distinct_rows": len(leading_collisions),
        "h0_max_collision": max(leading_collisions.values(), default=0),
        "flag_min_slack": min(flag_slack),
        "flag_max_slack": max(flag_slack),
        "flag_equality_orders": [
            order for order, slack in enumerate(flag_slack) if slack == 0
        ],
        "alternating_cycle": has_alternating_cycle(adjacency, match_c, match_r)
        if matched == len(cols) == len(rows)
        else None,
    }
    if matrix_rank:
        result["transformed_matrix_rank"] = transformed_matrix_rank(L, prime)
        result["prime"] = prime
    if tanh_rank:
        result["tanh_transformed_matrix_rank"] = tanh_transformed_matrix_rank(L, prime)
        result["prime"] = prime
    if pure_tanh_rank:
        result["pure_tanh_matrix_rank"] = tanh_transformed_matrix_rank(
            L, prime, pure_amplitude=True
        )
        result["prime"] = prime
    if tanh_amplitude_cutoff is not None:
        result[f"tanh_amplitude_cutoff_{tanh_amplitude_cutoff}_rank"] = (
            tanh_transformed_matrix_rank(
                L, prime, amplitude_cutoff=tanh_amplitude_cutoff
            )
        )
        result["prime"] = prime
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--hahn-walks", action="store_true")
    parser.add_argument("--matrix-rank", action="store_true")
    parser.add_argument("--tanh-rank", action="store_true")
    parser.add_argument("--pure-tanh-rank", action="store_true")
    parser.add_argument("--tanh-amplitude-cutoff", type=int)
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--flag-only", action="store_true")
    parser.add_argument("--collision-only", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        if args.flag_only:
            result = flag_profile(degree)
        elif args.collision_only:
            result = collision_profile(degree)
        else:
            result = analyze(
                degree,
                args.hahn_walks,
                args.matrix_rank,
                args.tanh_rank,
                args.pure_tanh_rank,
                args.tanh_amplitude_cutoff,
                args.prime,
            )
        print(result, flush=True)
