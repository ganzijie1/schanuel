#!/usr/bin/env python3
"""Certify the first terminal crossing and its Ferrers/kernel split.

For L=2,...,5 this script uses the actual centered Stirling--Hermite
matrix.  It constructs only the critical Ferrers survivors after the unit
contraction of Notes 1015--1017, rather than the redundant set of all
Ferrers vertices.  Thus the rank statements certify

    K_< = Ferrers_<,
    0 -> Ex_L -> K_T/(K_<+im beta_L) -> 0,

and keep the source quotient P_L on the other side of the terminal-shell
sequence.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "terminal_split_matrix")
FERRERS = load("check-ferrers-weyl-edge-syzygies.py", "terminal_split_ferrers")
BASE = FERRERS.BASE


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def survivor_c(H: int) -> int:
    if H <= 3:
        return 0
    return H - 1 - 2 * ((H - 1) // 3)


def survivor_r(H: int) -> int:
    return FERRERS.relation_power(survivor_c(H), H)


def mod_fraction(value, prime: int) -> int:
    return value.numerator % prime * pow(value.denominator % prime, -1, prime) % prime


def source_matrix(basis, sparse_rows, prime: int):
    source = nmod_mat(len(basis), len(sparse_rows), prime)
    for row_index, row in enumerate(sparse_rows):
        for source_index, value in row.items():
            source[source_index, row_index] = value
    return source


def critical_columns(L: int, cutoff: int):
    """Return the contracted Ferrers basis through orders q<cutoff."""
    B = 2 * L + 1
    columns = []
    names = []
    H = 0
    while True:
        rr = survivor_r(H)
        shifts = cutoff - rr * B
        if shifts <= 0 and H > 3:
            # The sequence r_*(H) is nondecreasing after the low layers.
            break
        if shifts > 0:
            c = survivor_c(H)
            assert c < L - 1, (L, cutoff, H, c, rr)
            for q in range(shifts):
                lower = FERRERS.ferrers_relation(L, c, H, q)
                columns.extend((lower, BASE.reflect(lower)))
                names.extend(((H, q, "lower"), (H, q, "upper")))
        H += 1
    return columns, names


def relation_matrix(columns, labels, prime: int):
    label_index = {label: index for index, label in enumerate(labels)}
    matrix = nmod_mat(len(labels), len(columns), prime)
    for column_index, column in enumerate(columns):
        for label, value in column.items():
            assert label in label_index, (column_index, label)
            matrix[label_index[label], column_index] = mod_fraction(value, prime)
    return matrix


def shell_restriction_matrix(columns, labels, shell: int, prime: int):
    shell_labels = [label for label in labels if label[0] == shell]
    label_index = {label: index for index, label in enumerate(shell_labels)}
    matrix = nmod_mat(len(shell_labels), len(columns), prime)
    for column_index, column in enumerate(columns):
        for label, value in column.items():
            if label[0] == shell:
                matrix[label_index[label], column_index] = mod_fraction(value, prime)
    return matrix


def check_case(L: int, prime: int = 1_000_003):
    Q = terminal_order(L)

    old_basis, old_labels, old_rows = ANALYZER.labeled_rows(L, Q, prime)
    full_basis, full_labels, full_rows = ANALYZER.labeled_rows(L, Q + 1, prime)
    assert old_basis == full_basis

    old_source = source_matrix(old_basis, old_rows, prime)
    full_source = source_matrix(full_basis, full_rows, prime)
    old_rank = old_source.rank()
    full_rank = full_source.rank()
    source_dimension = len(old_basis)
    assert full_rank == source_dimension

    old_nullity = len(old_labels) - old_rank
    full_nullity = len(full_labels) - full_rank
    shell_size = len(full_labels) - len(old_labels)
    pointed_carrier = source_dimension - old_rank
    new_kernel = full_nullity - old_nullity
    assert new_kernel == shell_size - pointed_carrier

    old_columns, old_names = critical_columns(L, Q)
    full_columns, full_names = critical_columns(L, Q + 1)
    old_name_set = set(old_names)
    beta_columns = [
        column for column, name in zip(full_columns, full_names)
        if name not in old_name_set
    ]
    beta_names = [name for name in full_names if name not in old_name_set]

    old_ferrers = relation_matrix(old_columns, old_labels, prime)
    full_ferrers = relation_matrix(full_columns, full_labels, prime)
    beta_terminal = shell_restriction_matrix(
        beta_columns, full_labels, Q, prime
    )
    assert old_source * old_ferrers == nmod_mat(source_dimension, len(old_columns), prime)
    assert full_source * full_ferrers == nmod_mat(source_dimension, len(full_columns), prime)

    old_ferrers_rank = old_ferrers.rank()
    full_ferrers_rank = full_ferrers.rank()
    beta_rank_mod_old = full_ferrers_rank - old_ferrers_rank
    assert old_ferrers_rank == old_nullity
    assert full_ferrers_rank == old_nullity + len(beta_columns)
    assert beta_terminal.rank() == len(beta_columns)

    delta = 3 * L + (L & 1)
    assert len(beta_columns) == delta
    assert beta_rank_mod_old == delta
    assert all(q == Q - survivor_r(H) * (2 * L + 1) for H, q, _ in beta_names)

    terminal_excess = full_nullity - full_ferrers_rank
    assert new_kernel == delta + terminal_excess

    return {
        "L": L,
        "prime": prime,
        "Q": Q,
        "cutoff_crossing": f"{Q}->{Q + 1}",
        "source_dimension": source_dimension,
        "old_rank": old_rank,
        "old_nullity": old_nullity,
        "preterminal_ferrers_rank": old_ferrers_rank,
        "terminal_shell": shell_size,
        "pointed_carrier_P": pointed_carrier,
        "new_kernel": new_kernel,
        "beta_rank": delta,
        "terminal_excess_Ex": terminal_excess,
        "full_nullity": full_nullity,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--two-primes", action="store_true",
        help="repeat the relatively expensive L=5 certificate modulo 1000033",
    )
    args = parser.parse_args()
    expected = {
        2: (17, 16, 6, 10),
        3: (23, 38, 10, 28),
        4: (13, 84, 12, 72),
        5: (116, 23, 16, 7),
    }
    primes = (1_000_003, 1_000_033) if args.two_primes else (1_000_003,)
    for prime in primes:
        for L in range(2, 6):
            result = check_case(L, prime)
            observed = (
                result["pointed_carrier_P"],
                result["new_kernel"],
                result["beta_rank"],
                result["terminal_excess_Ex"],
            )
            assert observed == expected[L], (result, expected[L])
            print(result, flush=True)
    print("PASS: preterminal Ferrers span and terminal beta/Ex/P split for L=2..5")
