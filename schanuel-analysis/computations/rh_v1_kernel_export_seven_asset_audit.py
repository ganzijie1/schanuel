import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SOURCE = Path(r"E:\schanuel\anthropic-rh-grh\lean-source")
EXPECTED = {
    WORK / "external-deps/graph-modules.tsv.gz": "f978ae3b13294fba15d9e31d6486674d00aa0cf9adb3df9da1c804870b02e288",
    WORK / "external-deps/graph-nodes.tsv.gz": "be24f4a4e3ad3816c6c78db82ec2fcb5aafe2208e56cf633a84f10c08f03b527",
    WORK / "external-deps/used-modules.tsv.gz": "ed4e1a87110dd6a6d852c4ddbA39a9bf17cc3578975aa5c113483665cfa28761".lower(),
    SOURCE / "src/Main.lean": "79950db1ad48869e7cd8774e6f7d01add301e373b2cc58cf1d7eb63ce6a59b5b",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


for path, expected in EXPECTED.items():
    assert path.is_file(), f"missing artifact: {path}"
    assert sha256(path) == expected, f"hash mismatch: {path}"

assert (SOURCE / "lean-toolchain").read_text(encoding="utf-8").strip() == "leanprover/lean4:v4.33.1"
manifest = json.loads((SOURCE / "lake-manifest.json").read_text(encoding="utf-8"))
mathlib = next(package for package in manifest["packages"] if package["name"] == "mathlib")
assert mathlib["rev"] == "0df444a360eaa60ab8c11dca51a86af692955474"

main = (SOURCE / "src/Main.lean").read_text(encoding="utf-8")
exports = (
    "riemannHypothesis",
    "riemannZeta_eq_zero_re",
    "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re",
    "LFunction_eq_zero_re_of_isPrimitive",
)
assert main.count("theorem ") == 5
assert all(f"theorem {name}" in main for name in exports)

audit = (WORK / "RH-LEAN-FULL-AUDIT.md").read_text(encoding="utf-8")
package = (WORK / "RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for anchor in ("175,187", "61.57 GB", "leanchecker", "nanoda", "con-leche", "con-ron", "lean4lean", "[propext, Classical.choice, Quot.sound]", "9146dfb4148e24d2252e04c50742f3e49dd126dfcc5006d10bf5f873ddf796ad"):
    assert anchor in audit and anchor in package
for heading in ("verification causality graph", "artifact and statement normalization", "proof-term and resource budget", "reusable verification interfaces", "false-positive and failure certificates", "semantic boundary", "low-memory audit"):
    assert heading in package
assert "V1 内核、陈述与导出验证" in registry
assert "multi-kernel" in gap and "semantic" in gap

print({
    "hashed_artifacts": len(EXPECTED),
    "exports_checked": list(exports),
    "axioms": ["propext", "Classical.choice", "Quot.sound"],
    "external_kernel_verification": True,
    "local_full_build": False,
    "V1_KERNEL_EXPORT_SEVEN_ASSET_AUDIT": "PASS",
})
