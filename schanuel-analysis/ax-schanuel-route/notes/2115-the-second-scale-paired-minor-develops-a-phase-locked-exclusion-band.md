# Note 2115. The second-scale paired minor develops a phase-locked exclusion band

## 1. Exact object

Retain the exact adjacent-channel factorization of Note 2106,

\[
 C=UH,
 \qquad
 \det C=\sum_{|A|=n}\det U_{:,A}\det H_{A,:},       \tag{1.1}
\]

with the exact mixed functional at \(S=e+\pi\).  At scale \(N=2\),

\[
 (n,L,b,q,g)=(96,118,14,8,8),                       \tag{1.2}
\]

and use the common two-jump phase with cutoffs

\[
 (M_1,M_2)=(47,106),                                \tag{1.3}
\]

the rounded version of the densities \((0.4,0.9)\).

Starting from the beta-optimal feature set, maximize

\[
 \log|\det U_{:,A}|+\log|\det H_{A,:}|              \tag{1.4}
\]

by certified one-column exchanges.  The beta part is updated by the exact
logarithmic exchange identity

\[
 \Delta_{x\to y}=
 \phi(y)-\phi(x)+
 \sum_{z\in A\setminus\{x\}}
 \log { |y-z|\over |x-z|},                          \tag{1.5}
\]

where

\[
 \phi(t)=\log\Gamma(t+b+1)-
          \log\Gamma(t+b+q+n+1).                   \tag{1.6}
\]

Formula (1.5) is algebraically identical to recomputing the beta
alternant, but reduces every candidate exchange from quadratic to linear
work.  The row determinant and every accepted exchange are still certified
with 2048-bit Arb balls.

## 2. Stable one-exchange optimum

After 39 improving exchanges, no one-column exchange improves (1.4).  The
omitted features are

\[
\boxed{
48,49,50,51,52,53,55,56,57,58,59,60,62,63,64,65,
66,68,69,70,72,73,75.}                              \tag{2.1}
\]

There are exactly \(L+1-n=23\) omissions.  All of them lie in

\[
 [48,75],\qquad {48\over118}=0.4067\ldots,quad
 {75\over118}=0.6356\ldots,                         \tag{2.2}
\]

and the only retained features in that interval are

\[
 54,61,67,71,74.                                     \tag{2.3}
\]

Thus the coupled row minor changes the beta equilibrium into an almost
saturated exclusion band beginning immediately after the first signed
interface.  This is not the beta-only edge pattern and is not the scattered
first-scale omission set from Note 2106.

The certified rates are

\[
 {1\over n^2}\log|\det H_{A,:}|
 =-1.616379739921958\ldots,                          \tag{2.4}
\]

\[
 {1\over n^2}\log|\det U_{:,A}|
 =6.6926284982726649537\ldots,                       \tag{2.5}
\]

and hence

\[
 \boxed{\mathcal I_{\rm pair}^{(2)}
 =5.0762487583507070173\ldots.}                     \tag{2.6}
\]

The Arb radius in (2.5)--(2.6) is below \(2.2\cdot10^{-219}\).

## 3. A single locally optimal summand no longer saturates the determinant

An independent 4096-bit evaluation of the complete determinant at the
same phase gives

\[
 {1\over n^2}\log|\det C|
 =5.3401408664250208571\ldots.                       \tag{3.1}
\]

Therefore

\[
 \boxed{
 {1\over n^2}\log|\det C|-\mathcal I_{\rm pair}^{(2)}
 =0.2638921080743138398\ldots.}                     \tag{3.2}
\]

In the unnormalised logarithm this is \(2432.0296680\ldots\).  At scale
one the corresponding gap was only

\[
 0.001916033227640\ldots
 \quad\text{or}\quad4.4145405\ldots
 \text{ before division by }48^2.                   \tag{3.3}
\]

This comparison proves only that the particular beta-started
one-exchange optimum ceases to saturate the full determinant.  It does not
prove that (2.1) is the global maximal summand, nor does it distinguish a
cluster of same-sign near-maximizers from more delicate signed addition.

## 4. Revised analytic target

The PMRT target from Note 2106 must therefore have two layers.

1. Determine the global continuum supremum of the paired-minor action,
   including the phase-locked exclusion band seen in (2.1).
2. Determine the signed free energy of all feature measures near that
   supremum.  The complete determinant cannot presently be replaced by one
   locally optimized Cauchy--Binet term.

The exact mixed kernel route remains open, but its next theorem is sharper
than a pointwise saddle equation: it is a **signed paired-minor large
deviation principle**.  A useful phase law must make the resulting full
free energy negative after the denominator charge and the proved
\(2^{g^2}\) content credit.  Optimizing a single absolute minor is only the
first half of that calculation.

Run

```text
python tools/explore-note2106-paired-minor-rate.py --scale 2 --bits 2048 --phase 0.4:0.9 --optimize-paired --max-steps 100
python tools/explore-note2096-two-jump-scale-trend.py --scale 2 --bits 4096 --only 4:9
python tools/check-note2115-second-scale-paired-minor.py
```

