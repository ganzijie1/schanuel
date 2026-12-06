"""Terminal kernel versus the top amplitude face."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def load_radial_module():
    path = Path(__file__).with_name("check-logproduct-radial-anchor.py")
    spec = importlib.util.spec_from_file_location("top_face_radial", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    radial = load_radial_module()
    expected_non_top_defect = {1: 2, 2: 1, 3: 0, 4: 0}
    for degree in range(1, 5):
        report = radial.check_top_face_case(degree)
        defect = report["non_top_columns"] - report["non_top_rank"]
        assert defect == expected_non_top_defect[degree]
        assert report["anchor_gain"] == 1
        print(report, flush=True)
    print("PASS: terminal top-face kernel profile through L=4")


if __name__ == "__main__":
    main()
