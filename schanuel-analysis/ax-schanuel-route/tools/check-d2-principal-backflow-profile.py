#!/usr/bin/env python3
"""Profile finite d=2 single-point probes as corrected terminal logarithms.

This is a diagnostic for the Note 1094 principal-part span.  It takes the
canonical finite probe recovered by check-d2-single-point-probe.py, subtracts
the terminal Hermite logarithm normalized by b_m(B-1), and groups the
remaining backflow correction by source node, chart type, initial
(q,d)-bidegree, and initial deficit slope.

The selected probe is an RREF-dependent representative of the principal-part
span.  Stable support across primes is evidence about this representative,
not a closed all-page principal-part formula.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter, defaultdict
from pathlib import Path

from sympy import ZZ
from sympy.polys.modulargcd import _integer_rational_reconstruction


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SINGLE = load("check-d2-single-point-probe.py", "d2_profile_single")
SHELL = SINGLE.SHELL


def signed(value: int, prime: int) -> int:
    value %= prime
    return value if value <= prime // 2 else value - prime


def rational_candidate(value: int, prime: int):
    candidate = _integer_rational_reconstruction(int(value) % prime,
                                                 prime, ZZ)
    return None if candidate is None else str(candidate)


def crt_pair(value0: int, modulus0: int, value1: int, modulus1: int):
    step = ((value1 - value0) * pow(modulus0, -1, modulus1)) % modulus1
    return (value0 + modulus0 * step) % (modulus0 * modulus1)


def coefficient_map(report, field: str):
    return {tuple(item["source"]): item["coefficient_mod_p"]
            for item in report[field]}


def reconstruct_pair(old_prime, old_map, new_prime, new_map):
    assert set(old_map) == set(new_map)
    modulus = old_prime * new_prime
    answer = {}
    for label in sorted(old_map):
        residue = crt_pair(old_map[label], old_prime,
                           new_map[label], new_prime)
        answer[label] = rational_candidate(residue, modulus)
    recovered = {label: value for label, value in answer.items()
                 if value is not None}
    min_u = min(label[0] for label in answer)
    max_u = max(label[0] for label in answer)
    return {
        "combined_modulus": modulus,
        "recovered_count": len(recovered),
        "total_count": len(answer),
        "leading_layers": [
            {"u": source_u,
             "entries": [
                 {"chart": list(label[1:]), "coefficient": answer[label]}
                 for label in sorted(answer) if label[0] == source_u
             ]}
            for source_u in range(min_u, min_u + 3)
        ],
        "trailing_layer": {
            "u": max_u,
            "entries": [
                {"chart": list(label[1:]), "coefficient": answer[label]}
                for label in sorted(answer) if label[0] == max_u
            ],
        },
    }


def normalized_terminal_log(s: int, level: int, prime: int):
    B = s * s + 3 * s + 1
    multiplier = SHELL.BOUNDARY.source_stirling_multiplier(
        B - 1, level, prime)
    assert multiplier
    scale = pow(int(multiplier), -1, prime)
    answer = {}
    for v in range(1, s + 1):
        coefficient = pow(v, -1, prime)
        if v % 2 == 0:
            coefficient = -coefficient
        answer[(B - 1, 0, 0, v)] = coefficient * scale % prime
    return answer


def selected_probe(report, prime: int):
    entries = report["sparsest_canonical_annihilator"]["actual_source_support"]
    return {tuple(item["source"]): item["coefficient"] % prime
            for item in entries}


def subtract(left, right, prime: int):
    answer = dict(left)
    for label, value in right.items():
        answer[label] = (answer.get(label, 0) - value) % prime
        if not answer[label]:
            del answer[label]
    return answer


def compact_counter(counter):
    return [[key, counter[key]] for key in sorted(counter)]


def profile_vector(vector, prime: int):
    by_u = Counter()
    by_v = Counter()
    by_chart = Counter()
    by_q0 = Counter()
    by_d0 = Counter()
    by_slope = Counter()
    by_bidegree = Counter()
    layer_coefficients = defaultdict(list)
    for (u, a, r, v), coefficient in vector.items():
        # The lowest monomial of g_(a,r,v) has
        # t-degree r+v and w-degree a+r+2v.
        q0 = u + r + v
        d0 = a + r + 2 * v
        slope = d0 - q0
        by_u[u] += 1
        by_v[v] += 1
        by_chart[(a, r, v)] += 1
        by_q0[q0] += 1
        by_d0[d0] += 1
        by_slope[slope] += 1
        by_bidegree[(q0, d0)] += 1
        layer_coefficients[(q0, d0)].append(signed(coefficient, prime))
    labels = sorted(vector)
    return {
        "support_size": len(vector),
        "u_range": [min((x[0] for x in labels), default=None),
                    max((x[0] for x in labels), default=None)],
        "q0_range": [min(by_q0, default=None), max(by_q0, default=None)],
        "d0_range": [min(by_d0, default=None), max(by_d0, default=None)],
        "slope_range": [min(by_slope, default=None),
                         max(by_slope, default=None)],
        "by_u": compact_counter(by_u),
        "by_v": compact_counter(by_v),
        "by_q0": compact_counter(by_q0),
        "by_d0": compact_counter(by_d0),
        "by_slope": compact_counter(by_slope),
        "chart_support_size": len(by_chart),
        "bidegree_support_size": len(by_bidegree),
        "largest_bidegree_layers": [
            {"q0_d0": list(layer), "count": len(values)}
            for layer, values in sorted(
                layer_coefficients.items(),
                key=lambda item: (-len(item[1]), item[0]))[:12]
        ],
    }


def audit(s: int, prime: int):
    reports = SINGLE.audit_page(s, prime)
    _raw, _rows, source_labels = SHELL.page_data(s, 0, prime)
    all_chart_types = {tuple(label[1:]) for label in source_labels}
    answer = []
    for report in reports:
        level = report["level"]
        probe = selected_probe(report, prime)
        terminal = normalized_terminal_log(s, level, prime)
        correction = subtract(probe, terminal, prime)
        used_chart_types = {label[1:] for label in probe}
        min_u = min(label[0] for label in probe)
        max_u = max(label[0] for label in probe)
        leading_layers = []
        for source_u in range(min_u, min_u + 3):
            leading_layers.append({
                "u": source_u,
                "entries": [
                    {"chart": list(label[1:]),
                     "signed_residue": signed(probe[label], prime),
                     "rational_candidate": rational_candidate(
                         probe[label], prime)}
                    for label in sorted(probe) if label[0] == source_u
                ],
            })
        trailing_layer = {
            "u": max_u,
            "entries": [
                {"chart": list(label[1:]),
                 "signed_residue": signed(probe[label], prime),
                 "rational_candidate": rational_candidate(
                     probe[label], prime)}
                for label in sorted(probe) if label[0] == max_u
            ],
        }
        answer.append({
            "s": s,
            "level": level,
            "prime": prime,
            "target": list(report["target"]),
            "probe": profile_vector(probe, prime),
            "terminal_log_support_size": len(terminal),
            "omitted_chart_types": [
                list(kind) for kind in sorted(
                    all_chart_types - used_chart_types)
            ],
            "leading_source_layers": leading_layers,
            "trailing_source_layer": trailing_layer,
            "backflow_correction": profile_vector(correction, prime),
            "probe_support_labels": sorted([list(x) for x in probe]),
            "correction_support_labels": sorted([list(x) for x in correction]),
            "probe_coefficients": [
                {"source": list(label),
                 "coefficient_mod_p": int(probe[label]),
                 "signed_residue": signed(probe[label], prime),
                 "rational_candidate": rational_candidate(
                     probe[label], prime)}
                for label in sorted(probe)
            ],
            "correction_coefficients": [
                {"source": list(label),
                 "coefficient_mod_p": int(correction[label]),
                 "signed_residue": signed(correction[label], prime),
                 "rational_candidate": rational_candidate(
                     correction[label], prime)}
                for label in sorted(correction)
            ],
        })
    return answer


def support_signature(report):
    return (tuple(tuple(x) for x in report["probe_support_labels"]),
            tuple(tuple(x) for x in report["correction_support_labels"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3, 4])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--include-labels", action="store_true")
    parser.add_argument("--include-coefficients", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()

    all_reports = {}
    coefficient_history = {}
    for prime in args.primes:
        for s in args.pages:
            for report in audit(s, prime):
                key = (s, report["level"])
                signature = support_signature(report)
                previous = all_reports.get(key)
                report["support_stable_against_previous_prime"] = (
                    None if previous is None else signature == previous)
                all_reports[key] = signature
                probe_map = coefficient_map(report, "probe_coefficients")
                correction_map = coefficient_map(
                    report, "correction_coefficients")
                old_coefficients = coefficient_history.get(key)
                report["crt_reconstruction"] = None
                if old_coefficients is not None:
                    old_prime, old_probe, old_correction = old_coefficients
                    report["crt_reconstruction"] = {
                        "probe": reconstruct_pair(
                            old_prime, old_probe, prime, probe_map),
                        "correction": reconstruct_pair(
                            old_prime, old_correction,
                            prime, correction_map),
                    }
                coefficient_history[key] = (
                    prime, probe_map, correction_map)
                if not args.include_labels:
                    del report["probe_support_labels"]
                    del report["correction_support_labels"]
                if not args.include_coefficients:
                    del report["probe_coefficients"]
                    del report["correction_coefficients"]
                if args.summary:
                    probe = report["probe"]
                    correction = report["backflow_correction"]
                    print(json.dumps({
                        "s": s,
                        "level": report["level"],
                        "prime": prime,
                        "stable": report[
                            "support_stable_against_previous_prime"],
                        "probe_support": probe["support_size"],
                        "probe_u_range": probe["u_range"],
                        "probe_q0_range": probe["q0_range"],
                        "probe_chart_support": probe["chart_support_size"],
                        "omitted_chart_types": report[
                            "omitted_chart_types"],
                        "leading_source_layers": report[
                            "leading_source_layers"],
                        "trailing_source_layer": report[
                            "trailing_source_layer"],
                        "crt_reconstruction": report[
                            "crt_reconstruction"],
                        "probe_by_u": probe["by_u"],
                        "correction_support": correction["support_size"],
                        "correction_u_range": correction["u_range"],
                    }, sort_keys=True), flush=True)
                else:
                    print(json.dumps(report, sort_keys=True), flush=True)
    print("PASS: finite principal-span backflow profiles extracted")
    print("WARNING: RREF representatives are not closed principal-part formulas")
