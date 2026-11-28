# Anchored-mass dilution barrier

## Purpose

The RH height audit leaves an obvious possible repair: replace the missing
atom at the prescribed complex Khovanskii point by a small archimedean
neighborhood and use its positive Moriwaki measure.  This note shows that the
repair cannot meet the Roy budget if it uses only continuity or derivative
bounds.

## Local dilution lemma

Let `U` be a neighborhood of `xi in C^d`, let `mu` have locally bounded
density with respect to `2d`-dimensional Lebesgue measure, and let `g` be a
complex-valued differentiable function on `U`.  Suppose

```text
|g(xi)| = delta,
sup_U ||Dg|| <= B.
```

For every radius `r` on which the ball is contained in `U`, the mean-value
bound gives

```text
|g(z)| <= delta + B r  for z in B(xi,r).
```

Thus the largest radius certified by these data alone on which
`|g(z)| <= 2 delta` is

```text
r <= delta/B.
```

If the local density is bounded by `M`, the mass controlled in this way is at
most

```text
w = mu(B(xi,r)) <= M c_d (delta/B)^(2d).       (1)
```

The statement is intentionally one-sided: a particular function can stay
small on a larger set, but no such conclusion follows from its point value and
a derivative upper bound alone.

## Product-formula consequence

Suppose a global arithmetic object `A` has an archimedean realization `g` and
a product-formula/height comparison of the schematic form

```text
0 = integral log|A|_v dnu(v),
integral_(v outside B) log^+|A|_v dnu(v) <= H(A).
```

If the only controlled archimedean contribution is a neighborhood of mass
`w`, the strongest Liouville-shaped estimate obtainable from it has scale

```text
-log delta <= H(A)/w + lower-order terms.      (2)
```

For a Roy-small jet

```text
delta = exp(-N^u)
```

and any derivative bound `B >= 1`, (1) gives

```text
w <= M c_d exp(-2d N^u).
```

Consequently the right side of (2) pays at least an `exp(2d N^u)` dilution
factor before coefficient heights, resultants, denominators, or the remaining
places are counted.  It cannot yield the required lower bound

```text
delta >= exp(-C N^(u-epsilon)).
```

The failure is stronger if `B` grows with `N`.

## What the lemma rules out

The following package is insufficient for `AnchoredCertificatePropagation`:

1. local isolation from the nonzero exponential Jacobian;
2. a Cauchy, Lipschitz, or mean-value derivative bound;
3. replacing the fixed point by a shrinking ball;
4. applying a continuous archimedean height or equidistribution measure to
   that ball.

The same calculation applies to a finite vector of grid jets by taking `g` to
be the largest or a selected component and using the corresponding local
derivative bound.

## What remains possible

An admissible route must avoid shrinking-mass dilution.  At least one of the
following qualitatively stronger mechanisms is needed:

- a discrete algebraic specialization whose weight is bounded below
  independently of `N`;
- an exact norm, trace, determinant, or resultant that algebraically encodes
  evaluation at `xi` without integrating over a neighborhood;
- a propagation theorem forcing smallness on a fixed-positive-measure set by
  the exponential equations, not merely by continuity;
- a structured interpolation formula in which the coefficient of the
  prescribed evaluation is arithmetically controlled and does not decay at
  Roy scale.

For `(log 2,log 3)`, any one of these mechanisms must still pass the
non-circularity test: its existence and height bound cannot assume the
algebraic independence that the corrected D1-EAAC(2) is intended to prove.

## Research decision

Continuous Moriwaki mass near the fixed complex point is now a closed branch
unless additional rigidity supplies fixed-measure propagation.  Further work
should concentrate on discrete norms/resultants and coefficient-controlled
interpolation, with separate `deg_Z` and `deg_W` accounting.
