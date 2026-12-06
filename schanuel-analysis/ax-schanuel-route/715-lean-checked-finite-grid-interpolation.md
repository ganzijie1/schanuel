# 715. Lean-checked finite-grid interpolation

`lean_checks/GridInterpolationCheck.lean` proves the one-variable statement
needed by the AJR finite-grid bridge:

```text
degree(p) < d and p(i)=0 for every i=0,...,d-1  =>  p=0.
```

The proof uses Mathlib's root-counting theorem with the injective map
`Fin d -> K`, `i |-> (i : K)`, under `[Field K] [CharZero K]`.

This validates the algebraic interpolation step independently of the
arithmetic period construction.  The companion file
`lean_checks/BivariateGridInterpolationCheck.lean` now proves the two-variable
version for `Polynomial (Polynomial K)`: first apply root counting in the
outer variable at every first-coordinate grid point, then apply the
one-variable result to each coefficient polynomial.  Higher dimensions
follow the same coefficient induction.

## Boundary

This file proves only the implication from already-vanishing finite jets to an
affine/grid conclusion.  It does not provide the missing branch-labelled
arithmetic functional that would make those jets vanish at the selected
complex fibre.
