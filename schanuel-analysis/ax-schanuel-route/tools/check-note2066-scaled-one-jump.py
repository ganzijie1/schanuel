#!/usr/bin/env python3
"""Recheck the exact first square scale from Note 2066."""

import importlib.util
from pathlib import Path


path = Path(__file__).with_name("explore-note2065-scaled-one-jump.py")
spec = importlib.util.spec_from_file_location("scaled_packet", path)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)
packet = module.packet

expected = {
    1: (48, 63314),
    4: (192, 102457),
}

for N, result in expected.items():
    assert packet(N) == result

print("Note 2066 checks passed: exact N=1 and N=4 scaled packets are nonsingular.")

