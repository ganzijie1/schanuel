"""Finite all-alpha samples for the terminal single-center anchor."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def load_radial_module():
    path = Path(__file__).with_name("check-logproduct-radial-anchor.py")
    spec = importlib.util.spec_from_file_location("terminal_anchor_radial", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def terminal_order(degree: int) -> int:
    return (8 * degree * degree + 11 * degree + 4) // 4


def main() -> None:
    radial = load_radial_module()
    for prime in (1_000_003, 1_000_033):
        for degree, values in (
            (1, (1, 2, 3, 5, 7)),
            (2, (1, 2, 3, 5, 7)),
            (3, (1, 2)),
        ):
            jets = terminal_order(degree)
            for a_value in values:
                report = radial.check_case(
                    degree, 1, jets, prime=prime, a_value=a_value
                )
                assert report["kernel"] > 0
                assert report["anchor_independent"]
                faces = report["anchor_residual_witness"][
                    "amplitude_face_histogram"
                ]
                assert all(tuple(face) == (degree, degree)
                           for face, _count in faces)
                print(report, flush=True)
    print("PASS: sampled nonzero alpha values retain the terminal anchor")


if __name__ == "__main__":
    main()
