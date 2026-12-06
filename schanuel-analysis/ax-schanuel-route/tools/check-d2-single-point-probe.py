#!/usr/bin/env python3
"""Recover a single-point probe for the deficit-two wall row.

All computations are exact over the displayed prime field.  For page s,
the lower Toeplitz rectangle P has a right-kernel basis X.  Note 1094
identifies span(X) with the principal parts

    pi_B(t^(B+k) G(t)^(-1) e_i).

At level m put V_m = C_hat_m X.  A pivot minor containing the wall row
r_m=(B+m,2) is selected.  The corresponding inverse-minor column produces
y with V_m y = e_(r_m).  The actual source probe is X y.

This is a finite modular diagnostic, not an all-page closed formula.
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


ACTUAL = load("check-actual-triangular-jet-modp.py", "d2_probe_actual")
SHELL = ACTUAL.SHELL


def signed(value, prime: int) -> int:
    value = int(value)
    return value if value <= prime // 2 else value - prime


def row_slice(matrix, indices, prime: int):
    return nmod_mat([[matrix[i, j] for j in range(matrix.ncols())]
                     for i in indices], prime)


def kernel_basis(matrix, prime: int):
    full, nullity = matrix.nullspace()
    return nmod_mat([[full[i, j] for j in range(nullity)]
                     for i in range(matrix.ncols())], prime)


def pivots(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def first_support_labels(columns, labels):
    answer = []
    for j in columns:
        support = [i for i in range(len(labels)) if columns.matrix[i, j]]
        answer.append(labels[support[0]] if support else None)
    return answer


def audit_page(s: int, prime: int):
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R

    raw0, row_labels, source_labels = SHELL.page_data(s, 0, prime)
    lower = SHELL.row_slice(raw0, 0, lower_count)
    X = kernel_basis(lower, prime)
    F = s * (s + 1) * (3 * s * s + 8 * s + 7) // 3
    assert X.ncols() == F
    assert lower * X == nmod_mat(lower_count, F, prime)
    boundary_labels = row_labels[lower_count:]

    # Canonical nullspace columns are labelled by their first actual source
    # coordinate.  They are a computational basis of the principal-part
    # span, not yet a closed identification with individual (i,k) labels.
    X_first = []
    for j in range(F):
        support = [i for i in range(X.nrows()) if X[i, j]]
        X_first.append(source_labels[support[0]] if support else None)

    reports = []
    for level in range(s):
        raw, rows_again, sources_again = SHELL.page_data(s, level, prime)
        assert rows_again == row_labels and sources_again == source_labels
        boundary = ACTUAL.normalized_boundary(
            raw, s, level, lower_count, prime)
        V = boundary * X
        target = boundary_labels.index((B + level, 2, "old"))

        # First search for the strongest possible formula: one actual source
        # coordinate which already lies in ker(P) and evaluates only at the
        # requested wall row.
        singleton_probes = []
        for source_column in range(lower.ncols()):
            if any(lower[i, source_column] for i in range(lower.nrows())):
                continue
            support = [i for i in range(boundary.nrows())
                       if boundary[i, source_column]]
            if support == [target]:
                singleton_probes.append({
                    "source": source_labels[source_column],
                    "coefficient_to_normalize": signed(
                        pow(int(boundary[target, source_column]), -1, prime),
                        prime),
                })

        # Canonical nullspace of all wall rows except the target.  Any
        # column detected nontrivially by the target is already a valid
        # single-point principal-span probe; select the one with smallest
        # actual source support.
        other_indices = [i for i in range(V.nrows()) if i != target]
        annihilators = kernel_basis(row_slice(V, other_indices, prime), prime)
        sparse_candidates = []
        for candidate in range(annihilators.ncols()):
            value = sum(int(V[target, j]) * int(annihilators[j, candidate])
                        for j in range(V.ncols())) % prime
            if not value:
                continue
            scale = pow(int(value), -1, prime)
            coefficient_support = [j for j in range(F)
                                   if annihilators[j, candidate]]
            actual = X * nmod_mat(
                [[annihilators[j, candidate] * scale] for j in range(F)],
                prime)
            actual_support = [j for j in range(actual.nrows()) if actual[j, 0]]
            sparse_candidates.append((len(actual_support), candidate, scale,
                                      coefficient_support, actual,
                                      actual_support))
        assert sparse_candidates
        sparse_candidates.sort(key=lambda item: (item[0], len(item[3]), item[1]))
        (_size, sparse_index, sparse_scale, sparse_coefficient_support,
         sparse_actual, sparse_actual_support) = sparse_candidates[0]

        # Pivot columns of V^T are independent rows of V.  A coloop row
        # occurs in every row basis, hence the target must occur here.
        independent_rows = pivots(V.transpose())
        assert target in independent_rows
        independent_rows = [i for i in independent_rows if i != target] + [target]
        basis_rows = row_slice(V, independent_rows, prime)
        probe_columns = pivots(basis_rows)
        minor = nmod_mat(basis_rows.nrows(), basis_rows.nrows(), prime)
        for i in range(basis_rows.nrows()):
            for j, column_index in enumerate(probe_columns):
                minor[i, j] = basis_rows[i, column_index]
        inverse = minor.inv()
        target_position = len(independent_rows) - 1
        coefficients = [inverse[j, target_position]
                        for j in range(len(probe_columns))]

        y = nmod_mat(F, 1, prime)
        for j, column_index in enumerate(probe_columns):
            y[column_index, 0] = coefficients[j]
        delta = V * y
        assert all(delta[i, 0] == (1 if i == target else 0)
                   for i in range(V.nrows()))
        source_probe = X * y
        y_support = [j for j in range(F) if y[j, 0]]
        source_support = [j for j in range(source_probe.nrows())
                          if source_probe[j, 0]]
        reports.append({
            "s": s,
            "level": level,
            "distance": s - level,
            "prime": prime,
            "target": boundary_labels[target],
            "dimensions": {
                "P": [lower.nrows(), lower.ncols()],
                "X": [X.nrows(), X.ncols()],
                "V_m": [V.nrows(), V.ncols()],
                "pivot_minor": [minor.nrows(), minor.ncols()],
            },
            "principal_span_dimension": F,
            "singleton_actual_source_probes": singleton_probes,
            "sparsest_canonical_annihilator": {
                "annihilator_column": sparse_index,
                "principal_span_support_size": len(sparse_coefficient_support),
                "principal_span_support": [
                    {"kernel_column": j, "kernel_first_source": X_first[j],
                     "coefficient": signed(
                         annihilators[j, sparse_index] * sparse_scale, prime)}
                    for j in sparse_coefficient_support],
                "actual_source_support_size": len(sparse_actual_support),
                "actual_source_support": [
                    {"source": source_labels[j],
                     "coefficient": signed(sparse_actual[j, 0], prime)}
                    for j in sparse_actual_support],
            },
            "inverse_minor_column_support_size": len(y_support),
            "inverse_minor_column_support": [
                {"kernel_column": j,
                 "kernel_first_source": X_first[j],
                 "coefficient": signed(y[j, 0], prime)}
                for j in y_support],
            "actual_source_probe_support_size": len(source_support),
            "actual_source_probe_support": [
                {"source": source_labels[j],
                 "coefficient": signed(source_probe[j, 0], prime)}
                for j in source_support],
            "principal_part_match": (
                "X spans ker(P), hence equals the Note 1094 principal-part "
                "span; individual canonical-nullspace columns are not yet "
                "identified with closed (i,k) labels"),
            "single_point_identity": True,
        })
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    parser.add_argument("--primes", nargs="+", type=int, default=[1_000_003])
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    for prime in args.primes:
        for s in args.pages:
            for report in audit_page(s, prime):
                if args.compact:
                    print({
                        "s": report["s"], "level": report["level"],
                        "target": report["target"],
                        "singleton_actual_source_probes":
                            report["singleton_actual_source_probes"],
                        "inverse_minor_column_support_size":
                            report["inverse_minor_column_support_size"],
                        "actual_source_probe_support_size":
                            report["actual_source_probe_support_size"],
                        "sparsest_canonical_annihilator_support_sizes": (
                            report["sparsest_canonical_annihilator"]
                            ["principal_span_support_size"],
                            report["sparsest_canonical_annihilator"]
                            ["actual_source_support_size"]),
                    }, flush=True)
                else:
                    print(report, flush=True)
    print("PASS: modular d=2 single-point probes recovered from pivot minors")
    print("WARNING: finite modular probes are not an all-page formula")
