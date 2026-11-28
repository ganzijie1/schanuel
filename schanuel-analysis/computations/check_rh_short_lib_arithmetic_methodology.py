from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RH-SHORT-LIB-ARITHMETIC-METHODOLOGY.md"
SUPPLIER_MAP = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.json"
MANIFEST = ROOT / "RH-SHORT-MODULE-MANIFEST.json"
SOURCE = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh\src")
DOMAINS = {
    "Analytic", "ClassField", "CM", "Cyclotomic", "GaloisRep",
    "PadicComparison", "PadicHodge", "Shimura",
}


def lean_code(text: str) -> str:
    out: list[str] = []
    i = 0
    block_depth = 0
    in_string = False
    while i < len(text):
        pair = text[i:i + 2]
        if block_depth:
            if pair == "/-":
                block_depth += 1
                i += 2
            elif pair == "-/":
                block_depth -= 1
                i += 2
            else:
                i += 1
            continue
        if not in_string and pair == "/-":
            block_depth = 1
            i += 2
            continue
        if not in_string and pair == "--":
            newline = text.find("\n", i + 2)
            i = len(text) if newline < 0 else newline
            continue
        char = text[i]
        if char == '"' and (i == 0 or text[i - 1] != "\\"):
            in_string = not in_string
        out.append(char)
        i += 1
    return "".join(out)


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    supplier = json.loads(SUPPLIER_MAP.read_text(encoding="utf-8"))
    manifest_data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    manifest = {record["module"]: record for record in manifest_data["records"]}
    selected = [record for record in supplier["records"] if record["domain"] in DOMAINS]
    expected = {record["module"] for record in selected}
    covered = set(re.findall(r"^\| `(Lib\.(?:Analytic|ClassField|CM|Cyclotomic|GaloisRep|PadicComparison|PadicHodge|Shimura)\.[^`]+)` \|", text, re.MULTILINE))
    assert len(selected) == 189, f"inventory changed: {len(selected)}"
    assert sum(record["lines"] for record in selected) == 117104
    assert covered == expected, f"coverage mismatch: missing={sorted(expected-covered)}, extra={sorted(covered-expected)}"

    direct = [record for record in selected if record["direct_new_consumers"]]
    assert len(direct) == 38, f"direct-import count changed: {len(direct)}"
    for record in selected:
        full_row = re.search(rf"^\| `{re.escape(record['module'])}` \|.*$", text, re.MULTILINE)
        assert full_row, f"missing row: {record['module']}"
        row_pattern = rf"^\| `{re.escape(record['module'])}` \|.*\| {re.escape(record['title'])} \| {record['lines']} \| (direct|transitive) \|"
        match = re.search(row_pattern, text, re.MULTILINE)
        assert match, f"missing or malformed row: {record['module']}"
        expected_status = "direct" if record["direct_new_consumers"] else "transitive"
        assert match.group(1) == expected_status, f"status mismatch: {record['module']}"
        for consumer in record["direct_new_consumers"]:
            assert f"`{consumer}`" in full_row.group(0), f"missing consumer {consumer} for {record['module']}"
            consumer_path = SOURCE / (consumer.replace(".", "/") + ".lean")
            assert consumer_path.exists(), f"missing consumer source: {consumer_path}"

    # Every interface name printed in a direct row must be exported by that supplier
    # and occur in at least one of its direct consumer source files.
    for record in direct:
        row = re.search(rf"^\| `{re.escape(record['module'])}` \|.*$", text, re.MULTILINE).group(0)
        exported = {decl["name"] for decl in manifest[record["module"]]["declarations"]}
        consumers_text = "\n".join(
            lean_code((SOURCE / (consumer.replace(".", "/") + ".lean")).read_text(encoding="utf-8"))
            for consumer in record["direct_new_consumers"]
        )
        interface_cell = row.split("| direct |", 1)[1]
        names = re.findall(r"`([^`]+)`", interface_cell)
        names = [name for name in names if name not in set(record["direct_new_consumers"])]
        for name in names:
            assert name in exported, f"unexported interface {name} in {record['module']}"
            short = name.rsplit(".", 1)[-1]
            assert re.search(rf"(?<![A-Za-z0-9_']){re.escape(short)}(?![A-Za-z0-9_'])", consumers_text), (
                f"interface lacks lexical consumer evidence: {record['module']}::{name}"
            )

    guards = [
        "typed transport across realizations",
        "seed nonvanishing",
        "identity preservation",
        "uniform local-global control",
        "quantitative height",
        "active consumer",
        "not a proof of Schanuel's conjecture",
        "189/189 modules",
    ]
    for guard in guards:
        assert guard in text, f"missing semantic guard: {guard}"

    print("PASS: 189 arithmetic Lib modules, 38 direct imports, exact interface evidence and Schanuel guards verified")


if __name__ == "__main__":
    main()
