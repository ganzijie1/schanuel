# 724. Lean audit boundary for the current closure chain

This note records exactly what the local Lean checks establish.  It is a
claim-boundary document, not an assertion that Schanuel's conjecture has
been formalized.

## 1. Machine-checked algebraic implications

The following files compile against the pinned local Mathlib checkout.

| File | Checked implication |
| --- | --- |
| `SpecializationCollapseCheck.lean` | On a nonzero algebraic exponential fibre, `dz = 0` and `dz-z db=0` force `db=0`. |
| `GridInterpolationCheck.lean` | A degree-less-than-`d` polynomial vanishing on a characteristic-zero grid of size `d` is zero. |
| `BivariateGridInterpolationCheck.lean` | The corresponding rectangular two-variable grid implication follows by coefficient induction. |
| `KummerBranchRootCountCheck.lean` | A degree-at-most-`d` polynomial vanishing at `c+k tau`, `0<=k<=d`, with `tau != 0`, is zero. |
| `LogMonodromyGridCheck.lean` | A bounded-bidegree polynomial vanishing on a full affine grid of two independent nonzero Tate translations is zero. |
| `AFTImplicationCheck.lean` | The numerical dimension inequalities supplied by completed AFT/AJR and Ax-gap certificates are contradictory. |
| `FerrersCasimirCheck.lean` | The finite Ferrers/Casimir polynomial identities encoded in that file. |
| `AsymHilbertBurchCheck.lean` | The asymmetric Hilbert--Burch syzygy and maximal-minor identities encoded in that file. |

Thus the terminal deduction

```text
KGC(d)  =>  d+1 distinct roots  =>  P=0
```

is machine checked once `KGC(d)` is supplied as a hypothesis.

## 2. Conditional interfaces, not machine-checked constructions

Lean does **not** currently construct or verify any of the following:

1. the minimal defect-one circuit extracted from a Schanuel counterexample;
2. the application of Ax's differential theorem to that circuit;
3. the nonconstant generic cofactor line and its specialization properties;
4. irreducibility of the selected `X^ell-q` inside the full coefficient
   field used by the circuit;
5. a complex--etale comparison carrying the selected logarithmic zero to
   `d+1` conjugate Kummer branches while fixing the coefficients of `P`;
6. the full-circuit coupling and return square required by `KGC(d)` or AJR.

Items 5 and 6 are not merely missing formalization.  They are the current
unproved mathematical target.  The Python certificate checkers only reject
incomplete bookkeeping records; they do not prove that such records exist.

## 3. Dependency graph

```text
minimal defect circuit
        |
        v
generic cofactor line + terminal algebraic element c
        |
        v
one irreducible Kummer packet at ell>d
        |
        v
KGC(d): full-circuit complex--etale branch propagation       [OPEN]
        |
        v
d+1 distinct roots of P                                     [Lean hypothesis]
        |
        v
P=0, contradicting minimality                               [Lean checked]
```

The only legitimate next mathematical step is therefore to construct or
disprove the `KGC(d)` comparison object.  More interpolation determinants
cannot fill this gap: root counting after propagation is already complete.

## 4. Reproducible check

From `lean_checks`, run Lean on the eight files listed above.  On the current
checkout all eight return exit code zero.  The two bivariate files emit a
Mathlib deprecation warning for `Polynomial.ext`; it does not affect the
proof result.

## Status

- `THEOREM`: the finite root-count and dimension-inequality implications are
  machine checked.
- `REDUCTION`: `KGC(d)` would close the terminal polynomial branch.
- `TARGET`: construct full-circuit complex--etale branch propagation.
- `BARRIER`: neither a certificate schema nor a successful Lean implication
  supplies the missing comparison object.
