#!/usr/bin/env python3
"""Check closure of terminal rows under odd coordinate substitutions."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)


def exceptions(L: int):
    rows, _data = _MODULE.selected_rows(L)
    row_set = set(rows)
    failures = []
    for q, n in rows:
        for first in range(q // 2 + 1):
            for second in range((q - 2 * first) // 2 + 1):
                lower = (q - 2 * first - 2 * second, n - 2 * first + 2 * second)
                if lower not in row_set:
                    failures.append(((q, n), lower, first, second))
    return rows, failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=range(1, 11))
    args = parser.parse_args()
    for degree in args.degrees:
        rows, failures = exceptions(degree)
        print(
            f"L={degree} rows={len(rows)} failures={len(failures)} "
            f"first={failures[:5]}",
            flush=True,
        )

