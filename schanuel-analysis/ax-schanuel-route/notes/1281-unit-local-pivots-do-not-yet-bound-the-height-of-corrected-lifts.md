# Unit local pivots do not yet bound the height of corrected lifts

## 1. The strong integral feature already present

The proof of all-height RGL is not merely generic nonvanishing.  Its local
diagonal pieces have unit structure:

1. the low rational sectors use triangular spine minors with diagonal one;
2. the saturated rational chart is unimodular after deleting its two
   anchor degrees;
3. the chart flag blocks `G_(q,m)` are products of integer unit blocks;
4. the cap/Koszul row is solved through the `S`-unit with constant term one;
5. every positive Hermite excess is strictly later in the activation order.

Consequently the associated-graded Ferrers determinant is a unit, up to the
explicit parity and power-of-two normalizations.  This is substantially
stronger than an unspecified nonzero rational minor.

## 2. Why this is not yet a height theorem

The actual corrected packet lift is obtained by finite back substitution.
At an interior cap state it uses

\[
 U_S^{-1}=(1+tw)\frac{t}{e^t-1}.                   \tag{2.1}
\]

Thus its coefficients contain the Bernoulli series

\[
 \frac{t}{e^t-1}=\sum_{n\ge0}B_n\frac{t^n}{n!}.   \tag{2.2}
\]

A lower-unitriangular rational matrix can have determinant one while its
inverse has very large numerator and denominator height.  Therefore

\[
 \det D_k=\pm1                                      \tag{2.3}
\]

does not imply that the corrected source columns defining `D_k` have small
height.  Philippon's `sigma(N)` charges the generators themselves, not only
their determinant.

This is the same distinction as between a primitive determinant line and a
short basis of the underlying lattice.

## 3. One useful coefficient bound

For a truncation at ordinary `t`-degree `M`, the common denominator of the
coefficients in (2.2) divides

\[
 M!\prod_{p\le M+1}p.                              \tag{3.1}
\]

Indeed the von Staudt--Clausen denominator of `B_n` is the product of primes
with `p-1` dividing `n`; the extra `n!` is absorbed by `M!`.  Hence the
logarithmic denominator of one truncated `U_S^{-1}` is

\[
 O(M\log M).                                       \tag{3.2}
\]

This is acceptable for one inversion.  It is not yet the height of the
complete lift: repeated substitutions, convolutions, source-wall
translations, and the number of activation states must all be counted.

## 4. Two valid ways to close the height interface

### A. Primitive raw-minor construction

Construct the global Padé generators before rational elimination and show
that one square local-elimination minor of their *raw integral coefficient
matrix* is `+/-1` (or has controlled content).  Rational row operations may
be used to prove this identity only if their determinant/content is tracked
exactly.  This would avoid bounding every corrected inverse column.

### B. Short corrected section

Keep the explicit RGL right inverse, but prove a bound

\[
 h(\Theta_{k,\lambda})\le H(s,v,k)                 \tag{4.1}
\]

for every corrected lift, with the total Padé generator height
`sigma(D)` still satisfying

\[
 S(D)>C(\sigma(D)+\delta(D))\delta(D)^k.           \tag{4.2}
\]

The estimate must use the acyclic activation graph.  Multiplying a worst
coefficient bound by the total number of states is generally too crude;
one needs either bounded path multiplicity, a generating-function majorant,
or fraction-free back substitution.

## 5. Exact next local-arithmetic lemma

The missing statement between RGL and Note 1280 is:

> **PRIMITIVE-RGL-LIFT.**  In the same normalization used by the rational
> Padé auxiliary ideal, the corrected all-height packet admits either a raw
> primitive minor or a right inverse whose numerator/denominator height is
> small enough for the strict Philippon inequality.

The existing local theorem proves rank and unit associated-graded pivots.
`PRIMITIVE-RGL-LIFT` is an arithmetic strengthening; it is not a consequence
of rank alone.
