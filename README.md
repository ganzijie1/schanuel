# Schanuel conjecture research archive

This repository contains an active, reproducible research program toward
Schanuel's conjecture. It combines audits of Riemann-hypothesis proof
methodology, transcendence theory, arithmetic algebraic geometry, Hermitian
lattice methods, confluent interpolation, and exact computer algebra.

**Current status: Schanuel's conjecture is not proved.** The repository
records proved intermediate lemmas, explicit counterexamples to overly broad
candidate inequalities, open proof gates, and exact checkers. Claims marked
`PROVED` apply only to the scope stated in their individual reports.

## Start here

- `schanuel-analysis/SCHANUEL-TOOLCHAIN-READINESS.md`: cumulative theorem and
  obstruction ledger.
- `schanuel-analysis/SCHANUEL-PROOF-ASSEMBLY-GATES.md`: proof-chain gates.
- `schanuel-analysis/SCHANUEL-MISSING-INEQUALITY-CLASSIFICATION-2026-11-28.md`:
  classification of the remaining integer-height inequality.
- `schanuel-analysis/SCHANUEL-ACTIVE-FRONTIER-2026-11-28.md`: current
  same-object exterior route, exact missing theorem, exponent margin, and
  research probability assessment.
- `schanuel-analysis/INTEGER-HEIGHT-INEQUALITY-RESEARCH-MAP-2026-11-28.md`:
  current research map.
- `schanuel-analysis/INTEGER-HEIGHT-INEQUALITY-LITERATURE-ROUTING-2026-11-28.md`:
  literature and tool routing.
- `schanuel-analysis/computations/`: exact and numerical verification scripts.

## Reproducibility

Most checkers are standalone Python programs using SymPy. Run a checker from
the `schanuel-analysis` directory, for example:

```powershell
python computations/check_monic_cone_adjacent_metric_schur.py
```

Large local databases, logs, caches, downloaded papers, and third-party source
mirrors are intentionally excluded from Git. Reports cite the relevant primary
sources directly.
