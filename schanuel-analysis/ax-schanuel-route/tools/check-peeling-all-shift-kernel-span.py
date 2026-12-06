#!/usr/bin/env python3
"""Show that shifted smaller relation kernels do not generate peeling lifts."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "peeling", HERE / "check-peeling-terminal-embedding-modp.py")
assert SPEC is not None and SPEC.loader is not None
PEEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PEEL)
VS = PEEL.VS


def audit(s, v, g, prime):
    small = PEEL.relation_data(s - 1, v - 1, g, prime)
    large = PEEL.relation_data(s, v, 2 * s + g, prime)
    delta = large["b"] - small["b"]
    large_index = {label: i for i, label in enumerate(large["joined_labels"])}
    embedded_blocks = []
    for shift in range(delta + 1):
        embedding = nmod_mat(len(large["joined_labels"]),
                             len(small["joined_labels"]), prime)
        for j, (u, a, r, level) in enumerate(small["joined_labels"]):
            embedding[large_index[(u + shift, a, r, level + 1)], j] = 1
        embedded_blocks.append(embedding * small["kernel"])
    embedded = embedded_blocks[0]
    for block in embedded_blocks[1:]:
        embedded = VS.hstack(embedded, block, prime)

    suspended_types = {(a, r, level + 1)
                       for _u, a, r, level in small["joined_labels"]}
    guard_indices = [i for i, (_u, a, r, level)
                     in enumerate(large["joined_labels"])
                     if (a, r, level) not in suspended_types]
    guard = VS.select_cols(large["relation"], guard_indices, prime)
    defect = large["relation"] * embedded
    joint_kernel = VS.hstack(guard, defect, prime).nullspace()[0]
    parameters = nmod_mat(defect.ncols(), joint_kernel.ncols(), prime)
    for i in range(defect.ncols()):
        for j in range(joint_kernel.ncols()):
            parameters[i, j] = joint_kernel[guard.ncols() + i, j]
    generated_trace = large["low_map"] * embedded * parameters
    full_trace = large["low_map"] * large["kernel"]
    return {
        "larger": (s, v),
        "smaller": (s - 1, v - 1),
        "g": g,
        "source_shifts": delta + 1,
        "generated_trace_rank": generated_trace.rank(),
        "full_trace_rank": full_trace.rank(),
        "strictly_insufficient": generated_trace.rank() < full_trace.rank(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("triples", nargs="*", default=["3:2:0", "3:2:1", "3:2:2"])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for triple in args.triples:
        print(audit(*map(int, triple.split(":")), args.prime), flush=True)

