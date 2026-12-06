#!/usr/bin/env python3
"""Audit one exact paired Cauchy--Binet minor of the mixed e+pi packet."""

from __future__ import annotations

import argparse
import importlib.util
import math
from pathlib import Path

from flint import arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "explore-note2086-moving-tail-actual-ratios.py"
spec = importlib.util.spec_from_file_location("note2086", SOURCE)
note2086 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(note2086)


def beta_logdet(features, n: int, b: int, q: int) -> float:
    value = 0.0
    for i, left in enumerate(features):
        for right in features[i + 1:]:
            value += math.log(right - left)
        value += math.lgamma(left + b + 1)
        value -= math.lgamma(left + b + q + n + 1)
    value += sum(math.lgamma(q + a + 1) for a in range(n))
    return value


def beta_exchange_delta(selected, old: int, new: int,
                        n: int, b: int, q: int) -> float:
    """Exact-form logarithmic change under one feature exchange.

    Only the one-body term at ``old`` and the Vandermonde pairs incident
    with it change.  This is algebraically identical to recomputing
    ``beta_logdet`` but costs O(n), which matters at the 96-row scale.
    """
    delta = (
        math.lgamma(new + b + 1)
        - math.lgamma(new + b + q + n + 1)
        - math.lgamma(old + b + 1)
        + math.lgamma(old + b + q + n + 1)
    )
    for other in selected:
        if other != old:
            delta += math.log(abs(new - other)) - math.log(abs(old - other))
    return delta


def improve_beta_subset(n: int, length: int, b: int, q: int):
    # Several deterministic starts; pair exchange reaches the same maximizer.
    starts = []
    starts.append(tuple(round(i * length / (n - 1)) for i in range(n)))
    starts.append(tuple(range(n)))
    starts.append(tuple(range(length - n + 1, length + 1)))
    best = None
    universe = set(range(length + 1))
    for start in starts:
        selected = set(start)
        while len(selected) < n:
            selected.add(min(universe - selected))
        while len(selected) > n:
            selected.remove(max(selected))
        current = beta_logdet(sorted(selected), n, b, q)
        changed = True
        while changed:
            changed = False
            candidate_best = current
            candidate_set = None
            omitted = universe - selected
            for old in tuple(selected):
                for new in omitted:
                    score = current + beta_exchange_delta(
                        selected, old, new, n, b, q
                    )
                    if score > candidate_best + 1e-11:
                        candidate_best = score
                        candidate_set = (selected - {old}) | {new}
            if candidate_set is not None:
                selected = candidate_set
                current = candidate_best
                changed = True
        record = (current, tuple(sorted(selected)))
        if best is None or record[0] > best[0]:
            best = record
    assert best is not None
    return best


def phase(length: int, first: float, second: float):
    m1 = round(first * length)
    m2 = round(second * length)
    return [1 if m < m1 or m >= m2 else -1 for m in range(length)], m1, m2


def endpoint_value(packet, channel: str, r: int, m: int, sval: arb):
    if channel == "p":
        return sval * packet._arb_fraction(packet.pa_exact[r][m]) \
            - packet._arb_fraction(packet.pb_exact[r][m])
    return sval * packet._arb_fraction(packet.da_exact[r][m]) \
        - packet._arb_fraction(packet.db_exact[r][m])


def row_minor(packet, features, signs):
    sval = arb(1).exp() + arb.pi()
    columns = []
    for a in range(packet.length + 1):
        column = []
        for r in range(packet.n):
            if a == 0:
                entry = endpoint_value(packet, "p", r, 0, sval)
            elif a == packet.length:
                entry = signs[-1] * endpoint_value(
                    packet, "d", r, packet.length - 1, sval
                )
            else:
                entry = endpoint_value(packet, "p", r, a, sval)
                entry += signs[a - 1] * endpoint_value(
                    packet, "d", r, a - 1, sval
                )
            column.append(entry)
        columns.append(column)
    return row_minor_from_columns(packet, features, columns), columns


def matrix_from_columns(packet, features, columns):
    return arb_mat([[columns[a][r] for a in features]
                    for r in range(packet.n)])


def row_minor_from_columns(packet, features, columns):
    determinant = matrix_from_columns(packet, features, columns).det()
    if not determinant.is_finite() or determinant.contains(0):
        return None
    return abs(determinant).log()


def optimize_paired(packet, features, columns, beta_score, max_steps):
    selected = list(features)
    universe = set(range(packet.length + 1))
    row_log = row_minor_from_columns(packet, selected, columns)
    if row_log is None:
        return selected, beta_score, None, 0
    steps = 0
    while steps < max_steps:
        inverse = matrix_from_columns(packet, selected, columns).inv()
        current = float(row_log) + beta_score
        best = None
        omitted = sorted(universe - set(selected))
        for position, old in enumerate(selected):
            for new in omitted:
                factor = sum((inverse[position, r] * columns[new][r]
                              for r in range(packet.n)), arb(0))
                if factor.contains(0):
                    continue
                trial = sorted((set(selected) - {old}) | {new})
                trial_beta = beta_score + beta_exchange_delta(
                    selected, old, new, packet.n, packet.b, packet.q
                )
                trial_row = row_log + abs(factor).log()
                trial_total = float(trial_row) + trial_beta
                if trial_total > current + 1e-9 and (
                    best is None or trial_total > best[0]
                ):
                    best = (trial_total, trial, trial_beta)
        if best is None:
            break
        _, selected, beta_score = best
        row_log = row_minor_from_columns(packet, selected, columns)
        if row_log is None:
            raise RuntimeError("accepted exchange lost determinant certification")
        steps += 1
        print({"exchange_step": steps,
               "paired_logdet_per_n2": (float(row_log) + beta_score)
               / packet.n**2,
               "omitted": sorted(universe - set(selected))}, flush=True)
    return selected, beta_score, row_log, steps


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument("--bits", type=int, default=2048)
    parser.add_argument("--phase", default="0.4:0.9")
    parser.add_argument("--optimize-paired", action="store_true")
    parser.add_argument("--max-steps", type=int, default=30)
    args = parser.parse_args()
    ctx.prec = args.bits
    packet = note2086.Packet(args.scale, exact_only=True)
    beta_score, features = improve_beta_subset(
        packet.n, packet.length, packet.b, packet.q
    )
    first, second = map(float, args.phase.split(":"))
    signs, m1, m2 = phase(packet.length, first, second)
    row_score, columns = row_minor(packet, features, signs)
    if args.optimize_paired:
        features, beta_score, row_score, steps = optimize_paired(
            packet, features, columns, beta_score, args.max_steps
        )
    else:
        steps = 0
    omitted = sorted(set(range(packet.length + 1)) - set(features))
    print({"scale": args.scale, "n": packet.n, "length": packet.length,
           "cuts": (m1, m2), "features": features, "omitted": omitted,
           "exchange_steps": steps,
           "beta_logdet_per_n2": beta_score / packet.n**2,
           "row_certified": row_score is not None})
    if row_score is not None:
        print({"row_logdet_per_n2": str(row_score / packet.n**2),
               "paired_logdet_per_n2": str(
                   row_score / packet.n**2 + beta_score / packet.n**2
               )})


if __name__ == "__main__":
    main()
