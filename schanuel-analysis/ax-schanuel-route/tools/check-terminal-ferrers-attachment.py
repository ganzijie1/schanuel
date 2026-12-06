#!/usr/bin/env python3
"""Check the Ferrers critical-state attachment to the terminal shell.

The first part is an exact integer check of the uniform formulas.  The
second part uses the existing actual Hermite matrices in degrees two and
three to verify the terminal boundary rank independently.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent


def mu(c: int, H: int) -> int:
    return min(H, max(H - c - 1, (H + c) // 2))


def r(c: int, H: int) -> int:
    return mu(c, H) + 1


def survivor_c(H: int) -> int:
    if H <= 3:
        return 0
    return H - 1 - 2 * ((H - 1) // 3)


def survivor_r(H: int) -> int:
    return r(survivor_c(H), H)


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def delta(L: int) -> int:
    return 3 * L + (L & 1)


def selected_shell_size(L: int, q: int) -> int:
    B = 2 * L + 1
    block = q // B
    return B + 2 * q - 3 * block - (block & 1)


def expected_active_H(L: int) -> list[int]:
    if L % 2 == 0:
        return list(range(3 * (L // 2)))
    return list(range(3 * (L // 2) + 2))


def check_uniform(L: int):
    B = 2 * L + 1
    Q = terminal_order(L)
    remainder = Q - L * B
    assert 0 < remainder < B

    # Verify the closed critical-order formulas beyond the special low layers.
    for H in range(4, 12 * L + 1):
        k, residue = divmod(H - 1, 3)
        if residue == 0:       # H=3k+1
            predicted = 2 * k + 1
        elif residue == 1:     # H=3k+2
            predicted = 2 * k + 2
        else:                  # H=3k+3
            predicted = 2 * k + 3
        assert survivor_r(H) == predicted, (L, H, survivor_r(H), predicted)

    active = [H for H in range(12 * L + 1) if survivor_r(H) <= L]
    assert active == expected_active_H(L), (L, active, expected_active_H(L))
    assert 2 * len(active) == delta(L)

    # Every terminal shift is nonnegative and every active survivor is interior.
    shifts = []
    lower_pivots = []
    upper_pivots = []
    for H in active:
        rr = survivor_r(H)
        shift = Q - rr * B
        assert shift >= 0
        assert shift + rr * B == Q
        assert survivor_c(H) < L - 1
        shifts.append(shift)
        lower_pivots.append(H - L - Q)
        upper_pivots.append(L + Q - H)

    assert len(set(lower_pivots)) == len(active)
    assert len(set(upper_pivots)) == len(active)
    assert set(lower_pivots).isdisjoint(upper_pivots)

    # Any genuine capped state has operator order above the terminal block.
    capped = [
        H for H in range(4, 12 * L + 1)
        if survivor_c(H) >= L - 1
    ]
    assert capped
    assert min(survivor_r(H) for H in capped) > L
    assert all(Q - survivor_r(H) * B < 0 for H in capped)

    raw_shell = B + 2 * Q
    selected = selected_shell_size(L, Q)
    assert Q // B == L
    assert raw_shell - selected == delta(L)
    return {
        "L": L,
        "Q": Q,
        "remainder": remainder,
        "active_states_per_chart": len(active),
        "boundary_rank": 2 * len(active),
        "max_active_H": active[-1],
        "first_capped_H": capped[0],
    }


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def matrix_from_terminal_columns(columns, Q: int, prime: int):
    from flint import nmod_mat

    terminal_labels = sorted({label for column in columns for label in column
                              if label[0] == Q})
    label_index = {label: i for i, label in enumerate(terminal_labels)}
    matrix = nmod_mat(len(terminal_labels), len(columns), prime)
    for j, column in enumerate(columns):
        for label, value in column.items():
            if label[0] != Q:
                continue
            matrix[label_index[label], j] = (
                (value.numerator % prime)
                * pow(value.denominator % prime, -1, prime)
            ) % prime
    return matrix, terminal_labels


def ferrers_terminal_columns(L: int):
    edge = load("check-ferrers-weyl-edge-syzygies.py", f"attach_edge_{L}")
    Q = terminal_order(L)
    B = 2 * L + 1
    columns = []
    for H in expected_active_H(L):
        c = survivor_c(H)
        rr = survivor_r(H)
        lower = edge.ferrers_relation(L, c, H, Q - rr * B)
        columns.extend((lower, edge.BASE.reflect(lower)))
    return columns


def actual_ferrers_check(L: int, prime: int):
    """Check literal survivor columns and compare to the old minimal basis."""
    from flint import nmod_mat

    Q = terminal_order(L)
    ferrers = ferrers_terminal_columns(L)
    ferrers_matrix, ferrers_labels = matrix_from_terminal_columns(
        ferrers, Q, prime
    )
    assert len(ferrers) == delta(L)
    assert ferrers_matrix.rank() == delta(L)

    result = {
        "L": L,
        "prime": prime,
        "terminal_order": Q,
        "ferrers_survivors": len(ferrers),
        "terminal_restriction_rank": ferrers_matrix.rank(),
    }
    if L not in (2, 3):
        return result

    generators = load("check-minimal-42-chart-generators.py", f"attach_gen_{L}_{prime}")
    _old_columns, old_names = generators.candidates(L, Q, "odd")
    old_name_set = set(old_names)
    all_columns, all_names = generators.candidates(L, Q + 1, "odd")
    pairs = [(column, name) for column, name in zip(all_columns, all_names)
             if name not in old_name_set]
    assert len(pairs) == delta(L), (L, len(pairs), delta(L))
    minimal = [column for column, _name in pairs]

    combined = ferrers + minimal
    combined_matrix, _labels = matrix_from_terminal_columns(combined, Q, prime)
    assert combined_matrix.rank() == delta(L)
    result["minimal_columns"] = len(minimal)
    result["combined_rank"] = combined_matrix.rank()
    return result


if __name__ == "__main__":
    samples = []
    for degree in range(2, 201):
        result = check_uniform(degree)
        if degree <= 8 or degree in (20, 50, 100, 200):
            samples.append(result)
    print({"uniform_cases": 199, "samples": samples})

    actual = []
    for p in (1_000_003, 1_000_033):
        for degree in (2, 3, 4, 5):
            actual.append(actual_ferrers_check(degree, p))
    print({"actual_Hermite_checks": actual})
    print("PASS: terminal attachment uses interior Ferrers states, never capped states")
