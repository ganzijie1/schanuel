"""Build a reproducible source-level index of the Alpoge--Claude Lean corpus.

This is the first layer of the audit.  It records the exact local import
closure and declaration headers without pretending to replace elaboration or
kernel checking.  A later compiled-environment pass will add proof-term
dependencies and axiom closures.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sqlite3
from collections import Counter, deque
from pathlib import Path


IMPORT_RE = re.compile(r"^\s*import\s+(.+?)\s*$")
NAMESPACE_RE = re.compile(r"^\s*namespace\s+([A-Za-z0-9_'.]+)\s*(?:--.*)?$")
END_RE = re.compile(r"^\s*end(?:\s+([A-Za-z0-9_'.]+))?\s*(?:--.*)?$")
DECL_RE = re.compile(
    r"^\s*(?:(?:private|protected|noncomputable)\s+)*"
    r"(theorem|lemma|def|abbrev|axiom|opaque|structure|class|inductive|instance)"
    r"(?:\s+([A-Za-z0-9_'.]+))?"
)
RISK_PATTERNS = {
    "sorry": re.compile(r"\bsorry\b|sorryAx"),
    "admit": re.compile(r"\badmit\b"),
    "axiom": re.compile(r"^\s*axiom\b", re.MULTILINE),
    "opaque": re.compile(r"^\s*opaque\b", re.MULTILINE),
    "unsafe": re.compile(r"\bunsafe\b"),
    "native_decide": re.compile(r"\bnative_decide\b"),
    "implemented_by": re.compile(r"\bimplemented_by\b|@\[extern\]"),
    "addDecl": re.compile(r"\baddDecl\b"),
}


def module_name(src: Path, path: Path) -> str:
    return ".".join(path.relative_to(src).with_suffix("").parts)


def imports_of(text: str) -> list[str]:
    imports: list[str] = []
    for line in text.splitlines():
        match = IMPORT_RE.match(line)
        if not match:
            continue
        payload = match.group(1).split("--", 1)[0]
        imports.extend(token for token in payload.split() if token)
    return imports


def declaration_header(lines: list[str], start: int) -> str:
    parts: list[str] = []
    nesting = 0
    for line in lines[start : start + 80]:
        stripped = line.strip()
        if stripped.startswith("--"):
            continue
        parts.append(stripped)
        nesting += sum(stripped.count(c) for c in "({[")
        nesting -= sum(stripped.count(c) for c in ")}]" )
        if nesting <= 0 and (":=" in stripped or stripped == "where" or stripped.endswith(" where")):
            break
        if len(" ".join(parts)) > 8000:
            break
    header = " ".join(parts)
    if ":=" in header:
        header = header.split(":=", 1)[0].rstrip()
    return header


def extract_declarations(module: str, text: str) -> list[tuple[str, str, int, str]]:
    lines = text.splitlines()
    namespaces: list[str] = []
    result: list[tuple[str, str, int, str]] = []
    anonymous_instances = 0
    for index, line in enumerate(lines):
        ns_match = NAMESPACE_RE.match(line)
        if ns_match:
            namespaces.extend(ns_match.group(1).split("."))
            continue
        end_match = END_RE.match(line)
        if end_match and namespaces:
            named = end_match.group(1)
            if named and named in namespaces:
                namespaces = namespaces[: namespaces.index(named)]
            else:
                namespaces.pop()
            continue
        decl_match = DECL_RE.match(line)
        if not decl_match:
            continue
        kind, short_name = decl_match.groups()
        if not short_name:
            anonymous_instances += 1
            short_name = f"<anonymous-instance-{anonymous_instances}>"
        if short_name.startswith("_root_."):
            full_name = short_name.removeprefix("_root_.")
        elif "." in short_name or not namespaces:
            full_name = short_name
        else:
            full_name = ".".join([*namespaces, short_name])
        result.append((kind, full_name, index + 1, declaration_header(lines, index)))
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--root", action="append", default=["Main", "Statements"])
    args = parser.parse_args()

    src = args.project.resolve() / "src"
    files = sorted(src.rglob("*.lean"))
    module_paths = {module_name(src, path): path for path in files}
    texts: dict[str, str] = {}
    import_map: dict[str, list[str]] = {}
    for module, path in module_paths.items():
        text = path.read_text(encoding="utf-8")
        texts[module] = text
        import_map[module] = imports_of(text)

    closure: set[str] = set()
    queue = deque(args.root)
    while queue:
        module = queue.popleft()
        if module in closure or module not in module_paths:
            continue
        closure.add(module)
        queue.extend(import_map[module])

    args.database.parent.mkdir(parents=True, exist_ok=True)
    if args.database.exists():
        args.database.unlink()
    connection = sqlite3.connect(args.database)
    connection.executescript(
        """
        create table modules (
          name text primary key, path text not null, in_main_closure integer not null,
          lines integer not null, bytes integer not null, sha256 text not null
        );
        create table imports (source text not null, target text not null,
          is_local integer not null, primary key (source, target));
        create table declarations (
          id integer primary key, module text not null, kind text not null,
          name text not null, line integer not null, header text not null
        );
        create table findings (
          module text not null, category text not null, count integer not null,
          primary key (module, category)
        );
        create index declarations_module_idx on declarations(module);
        create index declarations_name_idx on declarations(name);
        """
    )

    kind_counts: Counter[str] = Counter()
    closure_kind_counts: Counter[str] = Counter()
    for module, path in module_paths.items():
        text = texts[module]
        in_closure = int(module in closure)
        connection.execute(
            "insert into modules values (?, ?, ?, ?, ?, ?)",
            (
                module,
                str(path),
                in_closure,
                text.count("\n") + 1,
                len(text.encode("utf-8")),
                hashlib.sha256(text.encode("utf-8")).hexdigest(),
            ),
        )
        for target in import_map[module]:
            connection.execute(
                "insert or ignore into imports values (?, ?, ?)",
                (module, target, int(target in module_paths)),
            )
        for kind, name, line, header in extract_declarations(module, text):
            connection.execute(
                "insert into declarations(module, kind, name, line, header) values (?, ?, ?, ?, ?)",
                (module, kind, name, line, header),
            )
            kind_counts[kind] += 1
            if in_closure:
                closure_kind_counts[kind] += 1
        for category, pattern in RISK_PATTERNS.items():
            count = len(pattern.findall(text))
            if count:
                connection.execute(
                    "insert into findings values (?, ?, ?)",
                    (module, category, count),
                )

    connection.commit()
    closure_lines = connection.execute(
        "select coalesce(sum(lines), 0) from modules where in_main_closure = 1"
    ).fetchone()[0]
    local_edges = connection.execute(
        "select count(*) from imports where is_local = 1"
    ).fetchone()[0]
    closure_decls = connection.execute(
        "select count(*) from declarations d join modules m on d.module=m.name "
        "where m.in_main_closure=1"
    ).fetchone()[0]
    print(f"all_modules={len(module_paths)}")
    print(f"all_local_import_edges={local_edges}")
    print(f"main_import_closure_modules={len(closure)}")
    print(f"main_import_closure_lines={closure_lines}")
    print(f"main_import_closure_declarations={closure_decls}")
    print("all_declaration_kinds=" + repr(dict(sorted(kind_counts.items()))))
    print("closure_declaration_kinds=" + repr(dict(sorted(closure_kind_counts.items()))))
    print(f"database={args.database.resolve()}")
    connection.close()


if __name__ == "__main__":
    main()
