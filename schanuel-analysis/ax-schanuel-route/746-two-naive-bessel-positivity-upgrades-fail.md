# 746. Two naive Bessel positivity upgrades fail

Note 745 gives a correct shifted Bessel--Laplace representation.  Two
tempting ways to turn it immediately into an all-degree proof are false
already inside the certified degree-two block.  Recording these failures is
necessary before using total-positivity terminology more strongly.

## 1. Shifted densities are not pointwise sign regular

With respect to Lebesgue measure plus atoms at the nonpositive integers, the
five-column prefix

```text
(0,0),(0,1),(1,0),(0,2),(1,1)
```

has shifted-density minors of both signs.  A 100-digit scan in
`tools/scan_shifted_bessel_density_minors.py` finds, for example, opposite
signs for configurations of the following two interleaving types:

```text
atoms -2,-1,0 followed by two positive continuous points:       negative;
atoms -2,-1, one point in (-1,0), atom 0, one positive point:    positive.
```

The sign change has an elementary origin.  Eliminating the atom columns
leaves a two-by-two minor of `m_1(t)` and `m_1(t+1)`; moving a continuous row
across the atom at zero changes the row parity.  Thus the Andréief integrand
is not pointwise one-signed, even though the integrated Wronskian is nonzero.

This invalidates the sufficient condition (4.4) of Note 745 as a plausible
identity-level description of the actual mechanism.  Andréief remains a
correct representation, but its interleaving chambers must be combined
before positivity can appear.

## 2. The Taylor/Cauchy--Binet summands also have both signs

Expanding

```text
exp(i c/y+j y)=sum_(n>=0) (i c)^n/n! * exp(j y)y^(-n)             (2.1)
```

makes each fixed-`j` coefficient minor a positive generalized Vandermonde in
the integers `i`.  It is tempting to hope that the corresponding basis
Wronskians of `exp(jy)y^(-n)` all have one sign.

They do not.  For the full six-column degree-two triangle, group columns by
`j` with multiplicities `3,2,1`.  Nonzero coefficient minors force every
selected `n`-set to contain zero.  At `y=1`, the selections

```text
j=0: {0,1,2},  j=1: {0,1},  j=2: {0}
j=0: {0,1,2},  j=1: {0,3},  j=2: {0}
```

give basis Wronskians of opposite signs.  The first is

```text
8(y+2)(2y^3+18y^2+63y+90)/y^8 > 0,
```

whereas the second evaluates negatively at `y=1`.  Since both coefficient
minors are positive, the final reciprocal determinant again depends on
cancellation among Cauchy--Binet levels.

## 3. Revised structural target

The correct all-degree object must retain the complete convolution-semigroup
sum.  Viable formulations are:

1. a planar network whose path families already sum all atom/continuous
   interleavings with their permutation signs;
2. a multiple-orthogonal or Toda tau determinant for the translated measures
   `nu_(i,j)` with a chamber-specific disconjugacy theorem; or
3. direct Crum-ratio monotonicity after the full lower-triangle transform.

Unshifted Bessel total positivity remains useful input, but neither
pointwise shifted-density TP nor termwise Taylor positivity proves the
Ferrers theorem.

## Status

- `NO-GO`: shifted density minors are not pointwise sign regular.
- `NO-GO`: Taylor/Cauchy--Binet basis Wronskians do not have a common sign.
- `TARGET`: prove positivity only after the full convolution/tau summation,
  or find a counterexample showing that the fixed chamber must shrink with
  degree.

