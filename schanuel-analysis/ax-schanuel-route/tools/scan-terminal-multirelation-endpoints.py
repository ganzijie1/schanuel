#!/usr/bin/env python3
"""Scan endpoint contents of overlength terminal relation packets.

For F=[B|C] of full row rank, the image of an endpoint coordinate on the
integer relation lattice ker_Z(F) has positive generator

    delta_R(F without endpoint) / delta_R(F),

where delta_R is the gcd of the maximal minors.  This is computed by Smith
normal form and compared with the separate rank criterion over F_p.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "terminal_relation_explore", HERE / "explore-terminal-prefix-recurrence.py"
)
EXPLORE = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(EXPLORE)
MIXED = EXPLORE.MIXED


def primes_through(n):
    sieve = [True] * (n + 1)
    answer = []
    for q in range(2, n + 1):
        if not sieve[q]:
            continue
        answer.append(q)
        for multiple in range(q * q, n + 1, q):
            sieve[multiple] = False
    return answer


def D_smooth(value, D):
    if value == 0:
        return False
    remainder = abs(value)
    for q in primes_through(D):
        while remainder % q == 0:
            remainder //= q
    return remainder == 1


def determinantal_divisor(matrix):
    rank = matrix.rank()
    if rank == 0:
        return 1, 0
    smith = matrix.snf()
    value = 1
    for i in range(rank):
        value *= abs(int(smith[i, i]))
    return value, rank


def rank_mod(columns, p):
    if not columns:
        return 0
    return EXPLORE.rank_mod(list(map(list, zip(*columns))), p)


def packet_record(D, p, R, prefix, packet, column):
    labels = prefix + tuple(packet)
    columns = [column[label] for label in labels]
    matrix = fmpz_mat(list(map(list, zip(*columns))))
    delta, rank = determinantal_divisor(matrix)
    answer = {
        "start": packet[0],
        "end": packet[-1],
        "length": len(packet),
        "rank": rank,
        "relation_rank": len(labels) - rank,
    }
    endpoint_data = []
    for local in (0, len(packet) - 1):
        absolute = len(prefix) + local
        removed = columns[:absolute] + columns[absolute + 1:]
        removed_matrix = fmpz_mat(list(map(list, zip(*removed))))
        removed_delta, removed_rank = determinantal_divisor(removed_matrix)
        if removed_rank != rank:
            content = 0
        else:
            assert removed_delta % delta == 0
            content = removed_delta // delta
        endpoint_data.append({
            "content": content,
            "A_unit": D_smooth(content, D),
            "mod_p_surjective": rank_mod(removed, p) == rank_mod(columns, p),
        })
    answer["left"], answer["right"] = endpoint_data
    answer["A_bireversible"] = all(x["A_unit"] for x in endpoint_data)
    answer["mod_p_bireversible"] = all(
        x["mod_p_surjective"] for x in endpoint_data
    )
    return answer


def scan_degree(D):
    h = MIXED.BOCK.ceil_two_thirds(D) + 1
    T = MIXED.BOCK.analyzer.tau(D) - h
    primes = MIXED.BOCK.primes_between(D, T)
    data = {}
    patterns = []
    for p in primes:
        labels, rows, _forced = MIXED.newton_high_rows(D, p)
        leading, _reduced, _pivots = MIXED.shifted_popov(labels, rows, p)
        data[p] = (labels, rows, tuple(leading))
        patterns.append(tuple(leading))
    if not patterns:
        return {"D": D, "h": h, "T": T, "primes": []}

    prefix = EXPLORE.common_prefix(patterns)
    R = len(patterns[0])
    s = R - len(prefix)
    prime_records = []
    for p, (labels, rows, leading) in data.items():
        index = {label: j for j, label in enumerate(labels)}
        total = sum(leading[-1])
        diagonal = sorted(
            (label for label in labels if sum(label) == total),
            key=lambda label: -label[1],
        )
        column = {
            label: [int(row[index[label]]) for row in rows]
            for label in prefix + tuple(diagonal)
        }
        overlengths = []
        for t in range(1, max(1, len(diagonal) - s + 1)):
            length = s + t
            if length > len(diagonal):
                break
            packets = [
                packet_record(
                    D, p, R, prefix,
                    diagonal[start:start + length], column,
                )
                for start in range(len(diagonal) - length + 1)
            ]
            overlengths.append({
                "t": t,
                "length": length,
                "packets": packets,
                "all_A": all(x["A_bireversible"] for x in packets),
                "all_mod_p": all(x["mod_p_bireversible"] for x in packets),
            })
        first_A = next((x["t"] for x in overlengths if x["all_A"]), None)
        first_mod_p = next(
            (x["t"] for x in overlengths if x["all_mod_p"]), None
        )
        first_joint = next(
            (x["t"] for x in overlengths if x["all_A"] and x["all_mod_p"]),
            None,
        )
        prime_records.append({
            "p": p,
            "total": total,
            "diagonal_length": len(diagonal),
            "first_A": first_A,
            "first_mod_p": first_mod_p,
            "first_joint": first_joint,
            "overlengths": overlengths,
        })
    return {
        "D": D, "h": h, "T": T, "R": R,
        "prefix_length": len(prefix), "quotient_dimension": s,
        "primes": prime_records,
    }


def compact(record):
    primes = record["primes"]
    if not primes:
        return f"D={record['D']} no-primes"
    joint = [x["first_joint"] for x in primes]
    finite = [x for x in joint if x is not None]
    failures = sum(x is None for x in joint)
    max_t = max(finite) if finite else None
    return (
        f"D={record['D']} R={record['R']} k={record['prefix_length']} "
        f"s={record['quotient_dimension']} primes={len(primes)} "
        f"max-min-t={max_t} failures={failures}"
    )


def main():
    parser = ArgumentParser()
    parser.add_argument("--min-D", type=int, default=5)
    parser.add_argument("--max-D", type=int, default=30)
    parser.add_argument("--jsonl")
    parser.add_argument("--show-failures", action="store_true")
    args = parser.parse_args()
    output = None if args.jsonl is None else Path(args.jsonl)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("", encoding="utf-8")
    for D in range(args.min_D, args.max_D + 1):
        record = scan_degree(D)
        print(compact(record), flush=True)
        if args.show_failures:
            for prime in record["primes"]:
                if prime["first_joint"] is None:
                    print(
                        f"  p={prime['p']} diagonal={prime['diagonal_length']} "
                        f"first_A={prime['first_A']} "
                        f"first_mod_p={prime['first_mod_p']}",
                        flush=True,
                    )
        if output is not None:
            with output.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(record) + "\n")


if __name__ == "__main__":
    main()
