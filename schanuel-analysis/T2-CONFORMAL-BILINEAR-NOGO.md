# T2 conformal bilinear-form no-go certificate

Date: 2026-11-25

## 1. Question

Let `M_e` be the corrected, raw-solve-calibrated ten-dimensional T2 mode
transfer from `T2-CORRECTED-MODE-SPECTRAL-AUDIT.md`.  A natural way to
amortize a long product would be to find a nondegenerate bilinear form `J`
and a nonzero scalar `lambda` such that

```text
M_e^T J M_e = lambda J.                               (1)
```

This note gives an exact obstruction.  It applies to symmetric,
alternating, and unrestricted bilinear forms alike.

## 2. Spectral necessity

If an invertible `n x n` matrix `M` satisfies (1), then `M` is similar to
`lambda M^(-T)`.  Hence its spectrum, with multiplicity, is stable under

```text
r -> lambda/r.
```

For even `n` and the monic characteristic polynomial

```text
q(x)=sum_(k=0)^n a_k x^k,
```

this forces the exact reciprocal identities

```text
a_(n-j) lambda^(n-j) = det(M) a_j,    0 <= j <= n.   (2)
```

When `a_1 a_(n-1) != 0`, the `j=n-1` equation uniquely forces

```text
lambda = det(M) a_(n-1)/a_1.                         (3)
```

Thus one failed identity in (2) is a certificate that no nondegenerate
bilinear form satisfying (1) exists.

## 3. Exact calibrated failures

The checker constructs `M_e` only after the exact raw `20 x 20` calibration
used by the corrected spectral audit.  For each of

```text
e = 6, 8, 12,
```

all coefficients and determinants are computed over `Q`.  In every case,
substitution of the uniquely forced scalar (3) already makes the `j=0`
identity nonzero.  In particular:

> The corrected transfer `M_6` preserves no nondegenerate bilinear form up
> to scalar.  The same independent obstruction occurs for `M_8` and
> `M_12`.

One calibrated member is enough to rule out a common fixed nondegenerate
conformal bilinear form for the family.  The three samples also show that
the obstruction is not confined to the first legal mode.

## 4. Methodological consequence

The single-step T2 route cannot be closed by declaring the corrected mode
transfer orthogonal, symplectic, or conformally self-dual after a fixed
change of basis.  Together with the proper-cone and signed-gauge
obstructions, this removes three common automatic-stability mechanisms:

```text
fixed pointed cone,
fixed entry-sign gauge,
fixed nondegenerate conformal bilinear form.
```

The surviving targets are genuinely nonautonomous: a parameter-varying
metric or pairing, a degenerate pairing on the actual cap-generated
subquotient, a longer packet with an exterior-power potential, or direct
endpoint cancellation in the saturated determinant line.

## 5. Scope

This certificate does **not** rule out:

1. forms `J_e` that vary with the mode and satisfy a transport equation;
2. degenerate forms on a proper invariant quotient or subspace;
3. a bilinear form preserved only by a multi-step product;
4. singular-value, exterior-power, or Schur-complement estimates without
   exact conformal invariance.

It is therefore a route-pruning theorem, not a balanced-inverse theorem and
not a Schanuel proof.

## 6. Reproducer

`computations/t2_conformal_bilinear_nogo.py` verifies (2)--(3) in exact
rational arithmetic for the three calibrated transfers and prints the
first nonzero residual in each case.
