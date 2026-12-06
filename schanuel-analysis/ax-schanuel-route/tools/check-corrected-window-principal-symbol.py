#!/usr/bin/env python3
"""Compare leading symbols of the L=1 and L=2 exit-kernel classes.

The optional L=3 calculation is modular, but full column rank after a good
reduction is also a certificate of full column rank over Q.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COFACTOR = load("check-cofactor-to-exit-chain-map.py", "cofactor_for_symbol")
SELECTORS = load("check-l1-exit-line-selectors.py", "selectors_for_symbol")
FULL = load("check-full-log-circuit-exit-complex.py", "full_for_symbol")


def entries(vector, labels):
    return {label: vector[i, 0] for i, label in enumerate(labels)
            if vector[i, 0] != 0}


def leading_symbol(vector, labels, weight):
    data = entries(vector, labels)
    order = min(weight(label) for label in data)
    return order, {label: value for label, value in data.items()
                   if weight(label) == order}


def restrict(symbol, allowed_labels):
    allowed = set(allowed_labels)
    return {label: value for label, value in symbol.items() if label in allowed}


def proportional(left, right):
    assert left and set(left) == set(right)
    label = next(iter(left))
    ratio = right[label] / left[label]
    assert all(right[key] == ratio * left[key] for key in left)
    return ratio


def modular_amplitude_rank(L, prime):
    B = 2 * L + 1
    row_labels = FULL.central_labels(L)
    faces = [(i, j) for i in range(L + 1) for j in range(L + 1)
             if (i, j) != (L, L)]
    column_labels = [face + (a, b) for face in faces
                     for a in range(B) for b in range(B)]
    amplitude = nmod_mat(len(row_labels), len(column_labels), prime)
    for i, row_label in enumerate(row_labels):
        for j, column_label in enumerate(column_labels):
            amplitude[i, j] = FULL.mod_fraction(
                FULL.newton_entry(row_label, column_label), prime
            )
    return {
        "prime": prime,
        "rows": len(row_labels),
        "columns": len(column_labels),
        "rank": amplitude.rank(),
        "nullity": len(column_labels) - amplitude.rank(),
    }


def audit(probe_l3=True):
    _, labels1, _, amplitude1 = COFACTOR.build(1)
    _, labels2, _, amplitude2 = COFACTOR.build(2)
    kernel1 = COFACTOR.nullspace_basis(amplitude1)
    kernel2 = COFACTOR.nullspace_basis(amplitude2)
    assert kernel1.ncols() == 2 and kernel2.ncols() == 1

    filtered1 = SELECTORS.filtered_kernel(
        amplitude1, labels1, lambda label: label[2] + label[3], 3
    )
    _, support_minimizers = SELECTORS.minimum_support_lines(kernel1)
    assert len(support_minimizers) == 1
    sparse1 = support_minimizers[0][1]
    class2 = SELECTORS.column(kernel2, 0)

    total_weight = lambda label: sum(label)
    jet_weight = lambda label: label[2] + label[3]
    f_total_order, f_total = leading_symbol(filtered1, labels1, total_weight)
    s_total_order, s_total = leading_symbol(sparse1, labels1, total_weight)
    l2_total_order, l2_total = leading_symbol(class2, labels2, total_weight)
    assert f_total_order == l2_total_order == 2
    assert s_total_order == 4
    total_ratio = proportional(f_total, l2_total)
    assert total_ratio == 708

    f_jet_order, f_jet = leading_symbol(filtered1, labels1, jet_weight)
    l2_jet_order, l2_jet = leading_symbol(class2, labels2, jet_weight)
    assert f_jet_order == l2_jet_order == 1
    jet_old_ratio = proportional(f_jet, restrict(l2_jet, labels1))
    assert jet_old_ratio == 708
    assert len(l2_jet) == 4 and len(restrict(l2_jet, labels1)) == 2

    report = {
        "L1_filtered_total_leading_order": f_total_order,
        "L2_total_leading_order": l2_total_order,
        "L2_over_L1_leading_ratio": str(total_ratio),
        "common_total_leading_support": sorted(f_total),
        "L1_sparse_total_leading_order": s_total_order,
        "pure_jet_L2_leading_terms": len(l2_jet),
        "pure_jet_terms_in_old_window": len(restrict(l2_jet, labels1)),
        "principal_symbol_continues_L1_to_L2": True,
    }
    if probe_l3:
        probes = [modular_amplitude_rank(3, prime)
                  for prime in (1_000_003, 1_000_033)]
        assert all(item["rows"] == 761 and item["columns"] == 735
                   for item in probes)
        assert all(item["rank"] == 735 and item["nullity"] == 0
                   for item in probes)
        report["L3_modular_probes"] = probes
        report["L3_rational_kernel_is_zero"] = True
        report["stable_nonzero_transport_through_L3"] = False
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-L3", action="store_true")
    args = parser.parse_args()
    print(audit(not args.skip_L3))
    print("PASS: corrected-window principal symbol and L=3 obstruction audited")
