# Adelic capacity framework for the determinant-line anomaly

## 1. Real conditioning is not the arithmetic invariant

For a basepoint-free packet, the adjacent primitive Plucker quotient defines
a metric on a coefficient-projective line of algebraic class `O(-1)`:

```text
log covol Q(P)=log||pl_prim B(P)||-log||pl_prim A(P)||.
```

The archimedean term contains the inverse Schur-complement gap.  Primitive
normalization at all finite places and the global projective height contribute
the exact term `-h(P)`.  A small real gap alone therefore does not imply a
large arithmetic certificate quotient.

In the model curve with `(A,B)=(3,1)`, numerical minimization gives normalized
real gap about `4.080368978e-4`.  Rational approximations to that direction
with coefficient scales from `10^3` to `10^8` have exact covolumes

```text
0.13095, 0.01300, 0.01132, 0.00242, 0.000245, 0.0000245.
```

The coefficient-height penalty dominates the real near-degeneracy.

## 2. Adelic Green function

Define

```text
g_N([P])=log covol Q_N(P)+h(P).                 (1)
```

The basepoint-free degree calculation removes the algebraic `O(-1)` part, so
`g_N` is the metric anomaly of an adelically metrized trivial line.  The
desired theorem is

```text
sup_[P in P(L)(Q)] g_N([P])
 <= O_G(h_entry+A polylog N).                  (2)
```

This supremum is naturally an adelic capacity or first-successive-minimum
quantity.  It couples the archimedean Schur complement to every primitive
finite-place Plucker content.

## 3. Determinant-of-cohomology route

The curve Macaulay map is a two-term metrized complex.  Its adjacent
determinant quotient is the line in (1).  Algebraically its coefficient-space
class cancels; arithmetically its metric is a determinant-of-cohomology
anomaly.  A possible proof of (2) would:

- express the anomaly as a Deligne pairing on the fixed curve;
- apply arithmetic Riemann--Roch after cancellation of rank terms;
- bound analytic torsion and bad-reduction terms by
  `O_G(A log A+h_entry)`;
- identify finite primitive contents with the integral-model metric.

The expected cancellation resembles a ratio of adjacent Toeplitz
determinants: bulk terms proportional to target rank cancel, leaving a
boundary or one-line term.

## 4. Required checks

A complete proof still needs:

1. a regular projective model of `G` and a uniform multiplier cutoff without
   basepoints, including infinity;
2. compatible archimedean and integral metrics on the Macaulay complex;
3. an exact all-place identification with the primitive-Plucker quotient;
4. an arithmetic Riemann--Roch or capacity bound linear, not multiplicative,
   in `A` and `h_entry`;
5. control of singular fibers by constants depending only on `G`.

Item 4 is open in the present derivation.  This framework shows that `(DLA)`
is a global adelic-capacity problem, not merely a real singular-value bound.

`QUILLEN-ELEMENTARY-MODIFICATION-AUDIT.md` checks the closest existing
analytic tool.  High-power analytic torsion has the correct `A log A` scale
on a curve, but applies only after a metrized elementary-modification
comparison whose Bott--Chern anomaly is itself the remaining structured
estimate.
