#!/usr/bin/env python3
"""Principal U/V exit cone for the penultimate amplitude face.

The exit monomials are observed on the actual two-parity central Ferrers
rows.  This is a finite diagnostic, not the exact logarithmic cone.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
PRIME = 1_000_003
ACTUAL = {1: 2, 2: 1, 3: 0, 4: 0, 5: 3, 6: 0}


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOX = load("check-amplitude-circuit-ferrers-complex.py", "exit_box")
TOWER = load("check-multilevel-amplitude-tower.py", "exit_tower")


def multiply(left, right):
    answer = {}
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            key = (a + c, b + d)
            answer[key] = answer.get(key, 0) + x * y
    return {key: value for key, value in answer.items() if value}


def central_labels(L):
    B = 2 * L + 1
    Q = (8 * L * L + 11 * L + 4) // 4
    labels = []
    for q in range(Q):
        c = (3 * (q // B) + 1) // 2
        labels.extend((q, n) for n in range(-L - q + c, L + q - c + 1))
    return labels


def vertical(first, second):
    result = nmod_mat(first.nrows() + second.nrows(), first.ncols(), PRIME)
    for i in range(first.nrows()):
        for j in range(first.ncols()):
            result[i, j] = first[i, j]
    for i in range(second.nrows()):
        for j in range(second.ncols()):
            result[first.nrows() + i, j] = second[i, j]
    return result


def audit(L):
    B = 2 * L + 1
    target = (L, L - 1)
    relations = [relation for relation in BOX.relations(L, B, False)
                 if max(relation) <= target and target in relation]
    shifted = []
    exit_set = set()
    for relation in relations:
        for p in range(B):
            for q in range(B):
                monomial = {(p, q): 1}
                target_product = multiply(relation[target], monomial)
                target_box = {key: value for key, value in target_product.items()
                              if key[0] < B and key[1] < B}
                exits = []
                for face, coefficient in relation.items():
                    for (a, b), value in multiply(coefficient, monomial).items():
                        if a >= B or b >= B:
                            label = face + (a, b)
                            exits.append((label, value))
                            exit_set.add(label)
                shifted.append((target_box, exits))

    exit_labels = sorted(exit_set)
    exit_lookup = {label: index for index, label in enumerate(exit_labels)}
    observation = TOWER.newton_matrix(
        central_labels(L), exit_labels, PRIME
    )
    exit_coefficients = nmod_mat(len(exit_labels), len(shifted), PRIME)
    target_map = nmod_mat(B * B, len(shifted), PRIME)
    for column, (target_box, exits) in enumerate(shifted):
        for (a, b), value in target_box.items():
            target_map[a * B + b, column] = BOX.modular(value)
        for label, value in exits:
            row = exit_lookup[label]
            exit_coefficients[row, column] = (
                int(exit_coefficients[row, column]) + BOX.modular(value)
            )
    exit_map = observation * exit_coefficients
    joint = vertical(exit_map, target_map)
    exit_rank = exit_map.rank()
    joint_rank = joint.rank()
    removable = joint_rank - exit_rank
    homology = B * B - removable
    return {
        "L": L,
        "reference_non_top_kernel_exact_except_L5_modular": ACTUAL.get(L),
        "principal_exit_H0": homology,
        "target_relations": len(relations),
        "relation_shifts": len(shifted),
        "exit_monomials": len(exit_labels),
        "observed_exit_rank": exit_rank,
        "joint_rank": joint_rank,
    }


def main(max_L):
    profile = []
    for L in range(1, max_L + 1):
        report = audit(L)
        profile.append(report["principal_exit_H0"])
        print(report, flush=True)
    if max_L >= 6:
        assert profile[:6] == [5, 6, 2, 2, 2, 2]
    print("PASS: principal monomial-exit cone audited on central Ferrers rows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-L", type=int, default=6)
    args = parser.parse_args()
    main(args.max_L)
