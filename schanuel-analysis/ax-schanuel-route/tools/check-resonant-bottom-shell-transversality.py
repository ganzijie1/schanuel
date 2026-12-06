#!/usr/bin/env python3
"""Probe the resonant bottom shell in the saturated Hermite matrix.

For p | T and r0=T/p, split the high Ferrers columns into q+v>T and
q+v=T.  Rows r<r0 are divided by p; row r0 is the first undivided row.
The script records exact finite-field ranks of the resulting blocks.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BOCK = load("resonant_shell_bock", "check-periodic-hermite-first-bockstein-rank.py")
AN = BOCK.analyzer


def submatrix(matrix, rows, columns):
    return type(matrix)(
        [[int(matrix[i, j]) for j in columns] for i in rows],
        matrix.modulus(),
    )


def resonant_records(through: int):
    records = []
    for D in range(4, through + 1):
        h = BOCK.ceil_two_thirds(D) + 1
        tau = AN.tau(D)
        T = tau - h
        R = AN.target_rank(D, h)
        for p in BOCK.primes_between(D, T):
            if T % p:
                continue
            r0 = T // p
            if not 1 <= r0 <= R:
                continue
            high, matrix, forced = BOCK.saturated_matrix(D, h, p)
            assert forced[:r0 - 1] == [True] * (r0 - 1)
            assert not forced[r0 - 1]
            strict = [j for j, (q, v) in enumerate(high) if q + v > T]
            shell = [j for j, (q, v) in enumerate(high) if q + v == T]
            edge = high.index((T, 0))
            old_rows = list(range(r0 - 1))
            through_r0 = list(range(r0))
            all_columns = strict + shell
            old_strict = submatrix(matrix, old_rows, strict).rank()
            old_all = submatrix(matrix, old_rows, all_columns).rank()
            new_strict = submatrix(matrix, through_r0, strict).rank()
            new_all = submatrix(matrix, through_r0, all_columns).rank()
            # Rank increment supplied only after adjoining the bottom shell.
            shell_only_increment = new_all - max(old_all, new_strict)
            expected_edge = ((-1) ** r0 * pow(factorial(r0), -1, p)) % p
            first_undivided_support = [
                high[j] for j in range(len(high)) if int(matrix[r0 - 1, j]) % p
            ]
            first_undivided_edge_value = int(matrix[r0 - 1, edge]) % p
            pure_edge = (
                first_undivided_support == [(T, 0)]
                and first_undivided_edge_value == expected_edge
            )
            residual_rows = [i for i in range(R) if i != r0 - 1]
            residual_columns = [j for j in range(len(high)) if j != edge]
            residual_rank = submatrix(matrix, residual_rows, residual_columns).rank()
            record = {
                "D": D,
                "h": h,
                "T": T,
                "R": R,
                "p": p,
                "r0": r0,
                "strict_cols": len(strict),
                "shell_cols": len(shell),
                "old_strict": old_strict,
                "old_all": old_all,
                "new_strict": new_strict,
                "new_all": new_all,
                "shell_only_increment": shell_only_increment,
                "pure_edge": pure_edge,
                "edge_value": first_undivided_edge_value,
                "expected_edge": expected_edge,
                "residual_rank": residual_rank,
            }
            records.append(record)
            print(record, flush=True)
    return records


def main():
    parser = ArgumentParser()
    parser.add_argument("--through", type=int, default=36)
    args = parser.parse_args()
    records = resonant_records(args.through)
    first_old_failure = next(
        (r for r in records if r["old_all"] != r["r0"] - 1), None
    )
    first_new_failure = next(
        (r for r in records if r["new_all"] != r["r0"]), None
    )
    first_not_shell_only = next(
        (r for r in records if r["shell_only_increment"] != 1), None
    )
    first_edge_failure = next((r for r in records if not r["pure_edge"]), None)
    first_residual_failure = next(
        (r for r in records if r["residual_rank"] != r["R"] - 1), None
    )
    print("FIRST_OLD_FAILURE", first_old_failure)
    print("FIRST_NEW_FAILURE", first_new_failure)
    print("FIRST_NOT_SHELL_ONLY", first_not_shell_only)
    print("FIRST_EDGE_FAILURE", first_edge_failure)
    print("FIRST_RESIDUAL_FAILURE", first_residual_failure)
    assert first_old_failure is None
    assert first_new_failure is None
    assert first_not_shell_only is None
    assert first_edge_failure is None
    assert first_residual_failure is None
    print(f"PASS_RESONANT_CASES={len(records)} THROUGH_D={args.through}")


if __name__ == "__main__":
    main()
