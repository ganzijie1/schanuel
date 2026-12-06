"""Compute the conformal-radius bound supplied by roots of 1+2z^3."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np


MODULE_PATH = Path(__file__).with_name("compute-four-puncture-radius.py")
SPEC = importlib.util.spec_from_file_location("four_puncture", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


radius = 2 ** (-1 / 3)
a = radius * np.exp(1j * np.pi / 3)
b = -radius
c = radius * np.exp(5j * np.pi / 3)
lam = (c - a) / (b - a)
target = -a / (b - a)
base = (1 + lam) / 2
rho = (3 + 1j * np.sqrt(3)) / 6

_, _, singular_values, form, residual = MODULE.invariant_form_data(
    lam, rho, 0.14, 2e-11, 2e-13
)
fundamental = MODULE.integrate_segment(
    np.eye(2, dtype=complex),
    lambda s: base + s * (target - base),
    lambda s: target - base,
    lam,
    rho,
    2e-11,
    2e-13,
)
values = fundamental[0, :]
wronskian = np.linalg.det(fundamental)
quadratic_value = (values @ form @ values.conj().T).real
radius_t = abs(quadratic_value) / (
    np.sqrt(-np.linalg.det(form).real) * abs(wronskian)
)
radius_z = abs(b - a) * radius_t
log_radius_z = np.log(radius_z)

assert residual < 1e-10
assert abs(radius_z - 1.8684376937054694) < 1e-9
assert log_radius_z < 0.7

print(f"smallest invariant singular value: {singular_values[-1]:.3e}")
print(f"cubic-letter conformal radius: {radius_z:.12f}")
print(f"cubic-letter log radius: {log_radius_z:.12f}")
print("both (1,3) and (2,3) product-only costs exceed this upper bound")
