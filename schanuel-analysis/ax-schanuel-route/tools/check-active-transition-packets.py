#!/usr/bin/env python3
"""Audit the intrinsic packet decomposition of the active closed chart.

The packet sizes are chart-theoretic.  Optional probe checks only compare
the canonical finite representative with this independently defined
partition; they are not used to define its dimensions.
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


BOUNDARY = load("check-general-stable-boundary-symbol.py",
                "transition_boundary")


def closed_chart(s: int):
    answer = []
    for v in range(s + 1):
        q = s - v
        n = 2 * q + 1
        answer.extend((a, 0, v) for a in range(n + 1))
        for r in range(1, q + 1):
            answer.extend(((n - r, r, v), (n - r - 1, r, v)))
    return tuple(answer)


def packets(s: int):
    """Return the intrinsic ordered partition of C_s^sharp."""
    result = []
    # The arm square: layer j has 2j+1 columns.
    for j in range(s):
        result.append((f"square_{j}", tuple(sorted(
            c for c in closed_chart(s)
            if c[1] > 0 and c[0] + 2 * c[2] == s + j))))

    # The outer arm and its even Bernstein partner in every q>0 block.
    result.append(("transition_2s", tuple(sorted(
        c for c in closed_chart(s)
        if (lambda a, r, v, q=s-c[2]:
            q >= 1 and a == 2*q and r in (0, 1))(*c)))))

    # The odd top Bernstein column, plus the two low columns in v>0 blocks.
    result.append(("transition_3s", tuple(sorted(
        c for c in closed_chart(s)
        if ((c[1] == 0 and c[2] < s and c[0] == 2*(s-c[2])+1)
            or (c[1] == 0 and c[2] >= 1 and c[0] in (0, 1)))))))

    # Remaining middle Bernstein pairs.
    for j in range(1, s):
        result.append((f"bernstein_pair_{j}", tuple(sorted(
            (a, 0, v) for v in range(s-j) for a in (2*j, 2*j+1)))))
    return result


def symbol_value(kind, deficit: int, t_value: int, prime: int):
    # For a fixed w-degree d, no t-degree above d can occur.
    return sum(BOUNDARY.coefficient(kind, deficit, q, prime)
               * pow(t_value, q, prime)
               for q in range(deficit + 1)) % prime


def candidate_minor(columns, s: int, prime: int, t_value: int,
                    prescribed_rows=None):
    R = 2 * (s + 1) ** 2
    rows = list(range(2, R))
    full = [[symbol_value(c, d, t_value, prime) for c in columns]
            for d in rows]
    if prescribed_rows is None:
        chosen = []
        rank = 0
        for i in range(len(rows)):
            trial = nmod_mat([full[k] for k in chosen + [i]], prime).rank()
            if trial > rank:
                chosen.append(i)
                rank = trial
            if rank == len(columns):
                break
        assert rank == len(columns)
        prescribed_rows = tuple(rows[i] for i in chosen)
    square = [[symbol_value(c, d, t_value, prime) for c in columns]
              for d in prescribed_rows]
    rank = nmod_mat(square, prime).rank()
    assert rank == len(columns)
    return tuple(prescribed_rows)


def audit(s: int, primes=(1_000_003, 1_000_033), t_value=2):
    chart = set(closed_chart(s))
    active = chart - {(0, 0, 0), (1, 0, 0)}
    decomposition = packets(s)
    flat = [c for _, packet in decomposition for c in packet]
    assert len(flat) == len(set(flat))
    assert set(flat) == active
    expected = ([2*j+1 for j in range(s)] + [2*s, 3*s]
                + [2*(s-j) for j in range(1, s)])
    assert [len(packet) for _, packet in decomposition] == expected

    cumulative = []
    reports = []
    for name, packet in decomposition:
        cumulative.extend(packet)
        rows = candidate_minor(cumulative, s, primes[0], t_value)
        for prime in primes[1:]:
            candidate_minor(cumulative, s, prime, t_value, rows)
        reports.append({
            "name": name,
            "size": len(packet),
            "cumulative": len(cumulative),
            "columns": packet,
            "candidate_minor_rows": rows,
        })
    assert len(cumulative) == 2*(s+1)**2 - 2
    return reports


def probe_audit(s: int, primes):
    profile = load("check-d2-principal-backflow-profile.py",
                   f"transition_profile_{s}")
    expected_layers = []
    cumulative = set()
    for _, packet in packets(s):
        cumulative.update(packet)
        expected_layers.append(frozenset(cumulative))
    for prime in primes:
        report = profile.audit(s, prime)[min(1, s-1)]
        labels = [tuple(x) for x in report["probe_support_labels"]]
        actual = []
        for u in range(s, 3*s+1):
            actual.append(frozenset(x[1:] for x in labels if x[0] == u))
        assert actual == expected_layers, (s, prime)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--probe", action="store_true")
    args = parser.parse_args()
    for s in args.pages:
        report = audit(s, tuple(args.primes))
        print({"s": s, "packets": report}, flush=True)
        if args.probe:
            probe_audit(s, tuple(args.primes))
    print("PASS: intrinsic active packets partition C_s^sharp and every "
          "cumulative packet has the displayed two-prime symbol minor")
    if args.probe:
        print("PASS: canonical finite probes have the same nested layers "
              "over both primes")
