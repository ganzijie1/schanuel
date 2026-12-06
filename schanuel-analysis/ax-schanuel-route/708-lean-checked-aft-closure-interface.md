# 708. Lean-checked finite AFT closure interface

The file `lean_checks/AFTImplicationCheck.lean` now checks the exact finite
logical bridge used by the Ax--Schanuel route.

For natural dimensions `d` and `w`, it proves

```text
d <= w  and  w < d  -> False.
```

The first inequality is the output of the pointed-AJR/AFT closure package;
the second is the radial Ax--Schanuel gap at a minimal defect.  Thus, once the
arithmetic fixed-torsor package is genuinely constructed, the contradiction
step contains no hidden analytic or algebraic inference.

The same file proves the abstract constant-terminal lemma:

```text
(c != 0 -> P) and not P -> c = 0.
```

Here `P` is intentionally abstract.  In the intended application `P` is the
transcendence conclusion supplied by Lindemann--Weierstrass, while `not P` is
algebraicity of the exponential value.  Mathlib does not provide a generic
complex `Irrational` predicate matching this interface, so introducing one
would obscure rather than verify the mathematics.

## Current boundary

The Lean file validates only the finite implication.  It does not construct
the missing arithmetic evaluation functional or the selected-point return
square for a nonconstant isolated terminal fibre.  That remains the exact
open AFT(q0) step identified in Notes 686 and 691.

## Verification

With the pinned Mathlib manifest:

```text
lake env lean AFTImplicationCheck.lean
lake env lean FerrersCasimirCheck.lean
lake env lean AsymHilbertBurchCheck.lean
```

All three commands complete successfully.
