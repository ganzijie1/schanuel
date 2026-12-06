#!/usr/bin/env python3
"""Exact audit of natural-looking line selectors in the L=1 exit kernel."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import fmpq_mat


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COFACTOR = load("check-cofactor-to-exit-chain-map.py", "cofactor_for_selectors")


def column(mat, j):
    return fmpq_mat(mat.nrows(), 1, [mat[i, j] for i in range(mat.nrows())])


def horizontal(left, right):
    out = fmpq_mat(left.nrows(), left.ncols() + right.ncols())
    for i in range(left.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def coordinate_submatrix(mat, indices):
    return fmpq_mat(
        mat.nrows(), len(indices),
        [mat[i, j] for i in range(mat.nrows()) for j in indices],
    )


def filtered_kernel(mat, labels, weight, cutoff):
    indices = [i for i, label in enumerate(labels) if weight(label) <= cutoff]
    restricted = coordinate_submatrix(mat, indices)
    basis = COFACTOR.nullspace_basis(restricted)
    embedded = fmpq_mat(len(labels), basis.ncols())
    for local_i, global_i in enumerate(indices):
        for j in range(basis.ncols()):
            embedded[global_i, j] = basis[local_i, j]
    assert mat * embedded == fmpq_mat(mat.nrows(), basis.ncols())
    return embedded


def filtration_profile(mat, labels, weight):
    return [
        (cutoff, filtered_kernel(mat, labels, weight, cutoff).ncols())
        for cutoff in sorted({weight(label) for label in labels})
    ]


def support(vector):
    return sum(vector[i, 0] != 0 for i in range(vector.nrows()))


def minimum_support_lines(kernel):
    """Enumerate every projective parameter at which support can drop."""
    assert kernel.ncols() == 2
    u, v = column(kernel, 0), column(kernel, 1)
    candidates = [("infinity", v)]
    ratios = {
        -u[i, 0] / v[i, 0]
        for i in range(kernel.nrows()) if v[i, 0] != 0
    }
    for ratio in ratios:
        candidates.append((str(ratio), u + ratio * v))
    least = min(support(vector) for _, vector in candidates)
    minimizers = [(parameter, vector) for parameter, vector in candidates
                  if support(vector) == least]
    return least, minimizers


def zero_extend(vector, old_labels, new_labels):
    lookup = {label: i for i, label in enumerate(new_labels)}
    result = fmpq_mat(len(new_labels), 1)
    assert all(label in lookup for label in old_labels)
    for i, label in enumerate(old_labels):
        result[lookup[label], 0] = vector[i, 0]
    return result


def truncate(vector, old_labels, new_labels):
    lookup = {label: i for i, label in enumerate(old_labels)}
    assert all(label in lookup for label in new_labels)
    return fmpq_mat(len(new_labels), 1,
                    [vector[lookup[label], 0] for label in new_labels])


def audit():
    _, labels1, _, amplitude1 = COFACTOR.build(1)
    _, labels2, _, amplitude2 = COFACTOR.build(2)
    kernel1 = COFACTOR.nullspace_basis(amplitude1)
    kernel2 = COFACTOR.nullspace_basis(amplitude2)
    assert kernel1.ncols() == 2 and kernel2.ncols() == 1

    reflection = COFACTOR.reflection_matrix(labels1)
    assert reflection * kernel1 == -kernel1

    jet_weight = lambda label: label[2] + label[3]
    total_weight = lambda label: sum(label)
    jet_profile = filtration_profile(amplitude1, labels1, jet_weight)
    total_profile = filtration_profile(amplitude1, labels1, total_weight)
    assert jet_profile == [(0, 0), (1, 0), (2, 0), (3, 1), (4, 2)]
    assert total_profile == [(0, 0), (1, 0), (2, 0), (3, 0), (4, 1), (5, 2)]

    jet_line = filtered_kernel(amplitude1, labels1, jet_weight, 3)
    total_line = filtered_kernel(amplitude1, labels1, total_weight, 4)
    assert horizontal(jet_line, total_line).rank() == 1
    assert support(jet_line) == 10

    least_support, minimizers = minimum_support_lines(kernel1)
    assert least_support == 4 and len(minimizers) == 1
    sparse_line = minimizers[0][1]
    assert horizontal(jet_line, sparse_line).rank() == 2

    extended_jet = zero_extend(jet_line, labels1, labels2)
    extended_sparse = zero_extend(sparse_line, labels1, labels2)
    truncated_l2 = truncate(column(kernel2, 0), labels2, labels1)
    extension_residuals = {
        "jet": support(amplitude2 * extended_jet),
        "sparse": support(amplitude2 * extended_sparse),
    }
    assert extension_residuals == {"jet": 140, "sparse": 106}
    assert support(amplitude1 * truncated_l2) > 0

    # Parity alone has automorphism group GL_2(Q): reflection is -I.  The
    # swap and shear below have no common invariant rational line.
    swap = fmpq_mat(2, 2, [0, 1, 1, 0])
    shear = fmpq_mat(2, 2, [1, 1, 0, 1])
    parity = -fmpq_mat(2, 2, [1, 0, 0, 1])
    assert swap * parity == parity * swap
    assert shear * parity == parity * shear
    # shear's only eigenline is <e1>, and swap does not preserve it.
    e1 = fmpq_mat(2, 1, [1, 0])
    assert horizontal(e1, shear * e1).rank() == 1
    assert horizontal(e1, swap * e1).rank() == 2

    return {
        "L1_dimension": 2,
        "reflection_on_H": "-identity",
        "jet_filtration_dimensions": jet_profile,
        "face_plus_jet_filtration_dimensions": total_profile,
        "filtered_line_support": support(jet_line),
        "minimum_support": least_support,
        "minimum_support_line_unique": True,
        "selectors_define_distinct_lines": True,
        "L1_to_L2_zero_extension_residual_support": extension_residuals,
        "L2_to_L1_truncation_is_cycle": False,
        "parity_only_has_invariant_line": False,
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: L=1 line selectors and naturality obstruction audited exactly")
