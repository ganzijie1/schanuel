#!/usr/bin/env python3
"""Lightweight modular audit of the v=s local beta_k recursion.

This keeps only the relative common-image relation and the successive
Ferrers restrictions.  It avoids materialising the exact rational matrix,
which is the bottleneck in the corresponding Q audit.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import nmod_mat

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("modp", HERE / "check-local-surjectivity-modp.py")
assert SPEC is not None and SPEC.loader is not None
MODP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODP)


def select_cols(a, indices, p):
    out = nmod_mat(a.nrows(), len(indices), p)
    for i in range(a.nrows()):
        for j, old in enumerate(indices):
            out[i, j] = a[i, old]
    return out


def select_rows(a, indices, p):
    out = nmod_mat(len(indices), a.ncols(), p)
    for i, old in enumerate(indices):
        for j in range(a.ncols()):
            out[i, j] = a[old, j]
    return out


def hstack(a, b, p):
    out = nmod_mat(a.nrows(), a.ncols() + b.ncols(), p)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            out[i, j] = a[i, j]
        for j in range(b.ncols()):
            out[i, a.ncols() + j] = b[i, j]
    return out


def neg(a, p):
    out = nmod_mat(a.nrows(), a.ncols(), p)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            out[i, j] = -a[i, j]
    return out


def pivots(rref, rank):
    answer = []
    for i in range(rank):
        answer.append(next(j for j in range(rref.ncols()) if rref[i, j]))
    return answer


def stages(s, v, B):
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    return [[(B - 2 * groups + 2 * (k - 1) + eps,
              2 * v + deficit)
             for eps in (0, 1)
             for deficit in range(2 * min(k, height))]
            for k in range(1, groups + 1)]


def predecessor_defect(s, v, B):
    """Rows pulled into the old flag by one saturated radial shift."""
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    first_q = B - 2 * groups
    defect = [(first_q - 2 + eps, 2 * v + deficit)
              for eps in (0, 1) for deficit in (0, 1)]
    for i in range(2, height + 1):
        previous_q = first_q + 2 * (i - 2)
        defect.extend((previous_q + eps, 2 * v + deficit)
                      for eps in (0, 1)
                      for deficit in (2 * (i - 1), 2 * (i - 1) + 1))
    return defect


def audit(s, p, v=None, cap_audit=False, defect_audit=False):
    if v is None:
        v = s
    B, _chart, labels, rows, matrix = MODP.modular_matrix(s, p)
    row_index = {row: i for i, row in enumerate(rows)}
    prev_i = [i for i, label in enumerate(labels) if label[3] < v]
    cur_i = [i for i, label in enumerate(labels) if label[3] == v]
    relation = hstack(select_cols(matrix, prev_i, p),
                      neg(select_cols(matrix, cur_i, p), p), p)
    surviving, _nullity = relation.nullspace()
    projection = nmod_mat(len(prev_i), relation.ncols(), p)
    for i in range(len(prev_i)):
        projection[i, i] = 1
    common = select_cols(matrix, prev_i, p) * projection
    initial_common_basis = common * surviving
    reports = []
    earlier = []
    previous_section = None
    joined_labels = ([labels[i] for i in prev_i]
                     + [labels[i] for i in cur_i])
    joined_index = {label: i for i, label in enumerate(joined_labels)}
    height = 2 * (s - v) + 1
    transported_from_saturation = None
    for k, stage in enumerate(stages(s, v, B), 1):
        indices = [row_index[row] for row in stage]
        beta = select_rows(common * surviving, indices, p)
        reduced, rank = beta.rref()
        cap_free_rank = None
        cap_constraint_rank = None
        predecessor_defect_rank = None
        defect_zero_stage_rank = None
        lower_q_leakage_rank = None
        lower_q_surviving_rank = None
        low_prefix_rank = None
        head_rank = None
        if cap_audit:
            cap_rows = [i for i, label in enumerate(joined_labels)
                        if label[0] >= B - 2]
            cap_constraint = select_rows(surviving, cap_rows, p)
            cap_constraint_rank = cap_constraint.rank()
            cap_free_surviving = surviving * cap_constraint.nullspace()[0]
            cap_free_beta = select_rows(common * cap_free_surviving,
                                        indices, p)
            cap_free_rank = cap_free_beta.rank()
        if defect_audit and k == height:
            defect_rows = predecessor_defect(s, v, B)
            defect_indices = [row_index[row] for row in defect_rows]
            defect_map = select_rows(common * surviving,
                                     defect_indices, p)
            predecessor_defect_rank = defect_map.rank()
            defect_zero_surviving = surviving * defect_map.nullspace()[0]
            defect_zero_beta = select_rows(common * defect_zero_surviving,
                                           indices, p)
            defect_zero_stage_rank = defect_zero_beta.rank()
            first_stage_q = min(row[0] for row in stage)
            lower_q_indices = [i for i, row in enumerate(rows)
                               if row[0] < first_stage_q]
            lower_q_surviving_rank = select_rows(
                common * surviving, lower_q_indices, p).rank()
            head_indices = [row_index[row]
                            for old_stage in stages(s, v, B)[:height - 1]
                            for row in old_stage]
            low_prefix_rank = select_rows(
                initial_common_basis, lower_q_indices, p).rank()
            head_rank = select_rows(
                initial_common_basis, head_indices, p).rank()
        if rank:
            piv = pivots(reduced, rank)
            block = select_cols(beta, piv, p)
            det = int(block.det())
            section = select_cols(surviving, piv, p) * block.inv()
            active_u = [joined_labels[i][0]
                        for i in range(section.nrows())
                        if any(section[i, j]
                               for j in range(section.ncols()))]
            source_u_span = ((min(active_u), max(active_u))
                             if active_u else None)
        else:
            piv, det, source_u_span = [], 0, None
        if defect_audit and k == height and rank:
            first_stage_q = min(row[0] for row in stage)
            lower_q_indices = [i for i, row in enumerate(rows)
                               if row[0] < first_stage_q]
            lower_q_leakage_rank = select_rows(
                common * section, lower_q_indices, p).rank()
        transport = None
        if previous_section is not None and k > height:
            shifted = nmod_mat(previous_section.nrows(),
                               previous_section.ncols(), p)
            dropped = 0
            for i, (u, a, r, level) in enumerate(joined_labels):
                if not any(previous_section[i, j]
                           for j in range(previous_section.ncols())):
                    continue
                target = joined_index.get((u + 2, a, r, level))
                if target is None:
                    dropped += 1
                    continue
                for j in range(previous_section.ncols()):
                    shifted[target, j] = previous_section[i, j]
            shifted_image = common * shifted
            old_restriction = select_rows(shifted_image, earlier, p)
            new_restriction = select_rows(shifted_image, indices, p)
            transport = {
                "dropped_source_rows": dropped,
                "relation_defect_rank": (relation * shifted).rank(),
                "earlier_leakage_rank": old_restriction.rank(),
                "new_stage_rank": new_restriction.rank(),
            }
        iterated_transport = None
        if transported_from_saturation is not None and k > height:
            shifted = nmod_mat(transported_from_saturation.nrows(),
                               transported_from_saturation.ncols(), p)
            for i, (u, a, r, level) in enumerate(joined_labels):
                target = joined_index.get((u + 2, a, r, level))
                if target is None:
                    continue
                for j in range(transported_from_saturation.ncols()):
                    shifted[target, j] = transported_from_saturation[i, j]
            shifted_image = common * shifted
            iterated_transport = {
                "relation_defect_rank": (relation * shifted).rank(),
                "earlier_leakage_rank":
                    select_rows(shifted_image, earlier, p).rank(),
                "new_stage_rank":
                    select_rows(shifted_image, indices, p).rank(),
            }
            transported_from_saturation = shifted
        reports.append({"k": k, "rows": len(stage),
                        "rank": rank,
                        "obstruction_cokernel": len(stage) - rank,
                        "pivot_det": det,
                        "source_u_span": source_u_span,
                        "cap_constraint_rank": cap_constraint_rank,
                        "cap_free_rank": cap_free_rank,
                        "predecessor_defect_rank": predecessor_defect_rank,
                        "defect_zero_stage_rank": defect_zero_stage_rank,
                        "lower_q_leakage_rank": lower_q_leakage_rank,
                        "lower_q_surviving_rank": lower_q_surviving_rank,
                        "low_prefix_rank": low_prefix_rank,
                        "head_rank": head_rank,
                        "transport_from_previous": transport,
                        "iterated_transport_from_saturation":
                            iterated_transport})
        if rank != len(stage):
            break
        surviving = surviving * beta.nullspace()[0]
        earlier.extend(indices)
        previous_section = section if rank else None
        if k == height and rank:
            transported_from_saturation = section
    return {"s": s, "v": v, "stages": len(reports),
            "all_full": all(x["obstruction_cokernel"] == 0 for x in reports),
            "all_unit": all(abs(x["pivot_det"]) % p == 1 for x in reports),
            "reports": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["4:4"])
    parser.add_argument("--prime", type=int, default=1000003)
    parser.add_argument("--cap-audit", action="store_true")
    parser.add_argument("--defect-audit", action="store_true")
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        print(audit(s, args.prime, v, args.cap_audit,
                    args.defect_audit), flush=True)
