#!/usr/bin/env python3
"""Checks the beta energy, obstacle equation, and numerical phase zones."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "beta_equilibrium", HERE / "solve-note2105-beta-equilibrium.py"
)
solver = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(solver)

gamma, v, beta = sp.symbols("gamma v beta", positive=True)
f = lambda t: t * sp.log(t) - t

# All n^2 log n coefficients in the exact beta alternant cancel.
assert sp.simplify(sp.Rational(1, 2) - (gamma + 1)
                   + (gamma + sp.Rational(1, 2))) == 0

# The differentiated external field is the claimed logarithmic force.
external = f(v + beta) - f(v + beta + gamma + 1)
assert sp.simplify(sp.diff(external, v)
                   - sp.log((v + beta) / (v + beta + gamma + 1))) == 0

# The obstacle solution has two saturated edge zones and one free bulk.
lam = 59 / 48
grid, rho, potential, result = solver.solve(120, lam, 7 / 48, 4 / 48)
width = lam / 120
assert result.success
assert abs(width * rho.sum() - 1) < 1e-10
assert rho.max() > 1 - 1e-10
assert rho.min() > 0.5
free = (rho > 1e-5) & (rho < 1 - 1e-5)
assert free.any()
assert potential[free].max() - potential[free].min() < 2e-4
free_indices = free.nonzero()[0]
left = grid[free_indices[0]]
right = grid[free_indices[-1]]
assert 0.45 < left < 0.55
assert 1.05 < right < 1.18

print("PASS: Note 2105 beta functional, KKT force, and two obstacle boundaries")
