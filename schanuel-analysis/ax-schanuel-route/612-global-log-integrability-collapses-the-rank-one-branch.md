# Global logarithmic integrability collapses the rank-one branch

## Status

`UNCONDITIONAL SUBBRANCH ELIMINATION`. In the rank-one quotient case of Note
596, suppose the normalized algebraic curve has additive and multiplicative
coordinates `z` and `y` and satisfies the global meromorphic identity

\[
 dz=d\log y.
\]

On the smooth projective normalization this forces both coordinates to be
constant. Thus global algebraic exactness cannot realize a nontrivial
rank-one equality curve; only local analytic primitives remain, and those do
not provide arithmetic descent.

## 1. Residue theorem

Let `C` be the normalization of an irreducible curve in `G_a x G_m`, with
`z in Qbar(C)` and `y in Qbar(C)^*`. Assume `dz=dlog y` as meromorphic
differentials on the smooth projective compactification `Cbar`.

At every point `P` of `Cbar`, the exact differential `dz` has residue zero,
whereas

\[
 \operatorname{res}_P(d\log y)=\operatorname{ord}_P(y)\in\mathbb Z.
\]

Therefore every order of `y` is zero. A rational function on a complete
smooth curve with no zeros or poles is constant, so `y` is constant. The
identity then gives `dz=0`, hence `z` is constant and the image curve is a
point.

## 2. Consequence for the equality-surface dichotomy

In Case A of Note 596, the rank-one quotient has `z=r dot u` and
`y=e^z` only at the selected exponential point. If this is strengthened to
the global algebraic identity `dz=dlog y` on the quotient curve, the residue
theorem collapses the quotient to a point. This contradicts both the generic
rank-one quotient and rational independence of the selected additive data.

Thus the following subbranch is eliminated without numerical Schanuel input:

> a nontrivial rank-one equality curve whose logarithmic residual is globally
> algebraically exact.

The remaining Case A curves have a genuine nonzero differential

\[
 \omega=dz-d\log y,
\]

or satisfy the identity only on a local analytic lift. Local integrability is
automatic on a disc and carries no arithmetic information.

## 3. Finite-cover and torsion refinement

The same argument applies after a finite algebraic cover. If the periods of
`omega` are all in `2 pi i Q`, then `exp(z)/y` has finite monodromy and becomes
constant after a finite cover; the pulled-back identity again forces `y` and
`z` to be constant. Finite torsion monodromy therefore does not create a
nontrivial algebraic rank-one equality curve.

This does not eliminate the case in which exactly one character is torsion at
the selected point while the complementary logarithm is non-torsion. That is
the relative logarithm problem RLI-curve and remains open.

## 4. Relation to the K2/normal-function route

The global identity is stronger than the local logarithmic-integrability
hypothesis used for the conditional mixed-K2 bridge. It removes the
holomorphic-remainder gate, but the residue theorem then removes the entire
nontrivial curve. The surviving possibilities have a genuine differential or
a branch-framed local primitive, exactly the cases audited in Notes 583--588.

## Verdict

`PROVED`: global algebraic exactness `dz=dlog y` collapses a rank-one
exponential quotient to a point, including after finite torsion covers.

`OPEN`: the genuinely relative RLI-curve case with nonzero differential, and
the strictly rotund Case B of Note 596.

