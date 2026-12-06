#!/usr/bin/env python3
"""Classify boundary patterns at D=44,45 and certify the D=45,p=59 resonance.

The JSONL inputs are complete all-prime caches produced by
scan-mixed-popov-terminal-schur-block.py.  This is a finite exact regression,
not an all-D theorem.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SPEC = spec_from_file_location(
    "terminal_resonance_mixed",
    HERE / "check-mixed-frobenius-krylov-popov.py",
)
MIXED = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MIXED)


def records(D: int):
    path = ROOT / "artifacts" / "terminal-popov-cache" / f"mixed-popov-D{D}-direct.jsonl"
    answer = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        answer[int(record["p"])] = tuple(map(tuple, record["leading"]))
    h = MIXED.BOCK.ceil_two_thirds(D) + 1
    T = MIXED.BOCK.analyzer.tau(D) - h
    primes = MIXED.BOCK.primes_between(D, T)
    assert sorted(answer) == primes
    return h, T, answer


def pattern_classification(D: int):
    h, T, profiles = records(D)
    tau = MIXED.BOCK.analyzer.tau(D)
    R = MIXED.BOCK.analyzer.target_rank(D, h)
    multiplicities = {}
    for pattern in profiles.values():
        multiplicities[pattern] = multiplicities.get(pattern, 0) + 1
    generic = max(multiplicities, key=multiplicities.get)
    exceptional = {p for p, pattern in profiles.items() if pattern != generic}
    boundary = {
        p
        for p in profiles
        if any(T <= p * r <= tau for r in range(1, R + 1))
    }
    return profiles, generic, exceptional, boundary


def selected_determinant(D: int, p: int, columns):
    labels, rows, _ = MIXED.newton_high_rows(D, p)
    index = {label: j for j, label in enumerate(labels)}
    matrix = nmod_mat(
        [[row[index[column]] for column in columns] for row in rows], p
    )
    return matrix.rank(), int(matrix.det())


def main() -> None:
    profiles44, generic44, exceptional44, boundary44 = pattern_classification(44)
    assert len(set(profiles44.values())) == 6
    assert exceptional44 == boundary44 == {47, 103, 131, 173, 263}

    profiles45, generic45, exceptional45, boundary45 = pattern_classification(45)
    assert len(set(profiles45.values())) == 8
    assert boundary45 == {61, 109, 137, 181, 269, 271}
    assert exceptional45 == boundary45 | {59}
    assert profiles45[59][:-1] == generic45[:-1]
    assert profiles45[59][-1] == (545, 4)
    assert generic45[-1] == (544, 5)

    common = list(generic45[:-1])
    generic_rank, generic_det = selected_determinant(45, 59, common + [(544, 5)])
    rescue_rank, rescue_det = selected_determinant(45, 59, common + [(545, 4)])
    assert (generic_rank, generic_det) == (10, 0)
    assert (rescue_rank, rescue_det) == (11, 21)

    print("PASS: D=44 exceptional patterns are exactly its five boundary primes")
    print("PASS: D=45 has six boundary primes and the unique hidden resonance p=59")
    print("PASS: at D=45,p=59 the generic last minor vanishes and the rescue determinant is 21 mod 59")


if __name__ == "__main__":
    main()
