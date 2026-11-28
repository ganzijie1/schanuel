"""Low-memory A6 join audit for selected R0--R4 load-bearing nodes.

The checker validates evidence already present in the workspace.  It does not
run Lean, infer dependency edges, or fill missing axiom/object-hash columns.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import subprocess
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA_PATH = WORK / "computations/rh_four_ledger_artifact_join_a6.json"
NODES_PATH = WORK / "external-deps/graph-nodes.tsv.gz"
MODULES_PATH = WORK / "external-deps/graph-modules.tsv.gz"
USED_PATH = WORK / "external-deps/used-modules.tsv.gz"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_head(repo: Path) -> str:
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=repo, text=True
    ).strip()


def selected_nodes(ids: set[int]) -> dict[int, tuple[str, int, str]]:
    found: dict[int, tuple[str, int, str]] = {}
    with gzip.open(NODES_PATH, "rt", encoding="utf-8") as handle:
        for line in handle:
            node_text, kind, module_text, name = line.rstrip("\n").split("\t", 3)
            node_id = int(node_text)
            if node_id in ids:
                found[node_id] = (kind, int(module_text), name)
                if len(found) == len(ids):
                    break
    return found


def selected_modules(ids: set[int]) -> dict[int, str]:
    found: dict[int, str] = {}
    with gzip.open(MODULES_PATH, "rt", encoding="utf-8") as handle:
        for line in handle:
            module_text, name = line.rstrip("\n").split("\t", 1)
            module_id = int(module_text)
            if module_id in ids:
                found[module_id] = name
                if len(found) == len(ids):
                    break
    return found


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    rows = data["rows"]
    version = data["version_hash"]
    source_root = Path(data["source_root"])
    canonical = data["canonical_release_key"]
    compiled_key = data["compiled_index_key"]

    assert data["completion_claim"] is False
    assert data["join_policy"]["same_artifact_key_required"] is True
    assert data["join_policy"]["same_name_substitution_forbidden"] is True
    assert data["join_policy"]["cross_version_borrowing_forbidden"] is True
    assert len(rows) == 10
    assert {row["checkpoint"] for row in rows} == {"R0", "R1", "R2", "R3", "R4"}

    assert git_head(source_root) == version["source_commit"]
    assert (source_root / "lean-toolchain").read_text(encoding="utf-8").strip() == version["lean_toolchain"]
    manifest = json.loads((source_root / "lake-manifest.json").read_text(encoding="utf-8"))
    mathlib = next(package for package in manifest["packages"] if package["name"] == "mathlib")
    assert mathlib["rev"] == version["mathlib_revision"]

    assert sha256(NODES_PATH) == version["graph_nodes_sha256"]
    assert sha256(MODULES_PATH) == version["graph_modules_sha256"]
    assert sha256(USED_PATH) == version["used_modules_sha256"]

    index_readme = (WORK / "external-deps/README.md").read_text(encoding="utf-8")
    assert "dependency-graph-1" in index_readme
    assert version["source_commit"] not in index_readme
    assert version["export_sha256"] not in index_readme
    assert "source=UNRECORDED" in compiled_key and "export=UNRECORDED" in compiled_key

    node_ids = {row["compiled"]["node_id"] for row in rows}
    module_ids = {row["compiled"]["module_id"] for row in rows}
    nodes = selected_nodes(node_ids)
    modules = selected_modules(module_ids)
    assert set(nodes) == node_ids
    assert set(modules) == module_ids

    axiom_closed = 0
    axiom_open = 0
    full_joins = 0
    missing_axiom = 0
    missing_object_hash = 0
    mismatched_compiled_key = 0

    for row in rows:
        source = row["source"]
        compiled = row["compiled"]
        axiom = row["axiom"]
        semantic = row["semantic"]

        source_path = source_root / source["path"]
        assert source_path.is_file(), source_path
        assert subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", source["path"]], cwd=source_root
        ).returncode == 0
        assert sha256(source_path) == source["file_sha256"]
        source_lines = source_path.read_text(encoding="utf-8").splitlines()
        declaration_line = source_lines[source["line"] - 1]
        short_name = source["fqn"].rsplit(".", 1)[-1]
        assert source["fqn"] in declaration_line or short_name in declaration_line
        if source["fqn"] not in declaration_line:
            namespace = source["fqn"].rsplit(".", 1)[0]
            assert f"namespace {namespace}" in "\n".join(source_lines[: source["line"] - 1])
        assert source["artifact_key"] == canonical
        assert semantic["artifact_key"] == canonical
        assert semantic["row_id"] and semantic["role"] and semantic["evidence"]

        kind, module_id, fqn = nodes[compiled["node_id"]]
        assert (kind, module_id, fqn) == (
            compiled["kind"], compiled["module_id"], source["fqn"]
        )
        assert modules[module_id] == compiled["module"] == source["module"]
        assert compiled["artifact_key"] == compiled_key

        reasons: list[str] = []
        if compiled["artifact_key"] != canonical:
            mismatched_compiled_key += 1
            reasons.append("compiled-key")
        if compiled["object_hash"] is None:
            missing_object_hash += 1
            reasons.append("compiled-object-hash")
        if axiom["exact_set"] is None:
            axiom_open += 1
            missing_axiom += 1
            reasons.append("axiom-set")
            assert axiom["artifact_key"] is None
            assert axiom["status"] == "OPEN_NO_EXACT_NODE_AXIOM_SET"
        else:
            axiom_closed += 1
            assert row["id"] == "R4-riemannHypothesis"
            assert axiom["exact_set"] == ["propext", "Classical.choice", "Quot.sound"]
            assert axiom["artifact_key"] == canonical
            assert axiom["status"] == "CLOSED_EXTERNAL_EXACT_EXPORT_AXIOM_SET"

        if not reasons:
            full_joins += 1
            assert row["join_status"] == "CLOSED"
        else:
            assert row["join_status"] == "OPEN"
            declared = " | ".join(row["missing_or_mismatched"])
            if "compiled-key" in reasons:
                assert "compiled.artifact_key" in declared
            if "compiled-object-hash" in reasons:
                assert "compiled.object_hash" in declared
            if "axiom-set" in reasons:
                assert "axiom.exact_set" in declared

    assert axiom_closed == 1
    assert axiom_open == 9
    assert full_joins == 0
    assert missing_axiom == 9
    assert missing_object_hash == 10
    assert mismatched_compiled_key == 10

    print(
        {
            "selected_nodes": len(rows),
            "checkpoints": ["R0", "R1", "R2", "R3", "R4"],
            "source_rows_verified": len(rows),
            "compiled_memberships_verified": len(nodes),
            "semantic_rows_verified": len(rows),
            "exact_axiom_sets": axiom_closed,
            "open_axiom_sets": axiom_open,
            "compiled_object_hashes_missing": missing_object_hash,
            "compiled_artifact_keys_unbound": mismatched_compiled_key,
            "fully_joined_rows": full_joins,
            "completion_claim": False,
            "A6_FOUR_LEDGER_ARTIFACT_JOIN_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
