# Note 1972. Stability and Hankel total positivity do not control the compound orientation

## 1. The exterior multiplier formulation

For a polynomial

\[
 P(z)=\sum_{k=0}^n a_kz^k
\]

and a diagonal multiplier (T_gamma(z^k)=gamma_kz^k), Andreief gives

\[
 H_d(T_\gamma P)=
 \sum_{|I|=d}\Delta(I)^2
 \prod_{k\in I}a_k\gamma_k.                                \tag{1.1}
\]

Thus the action on the (d)-particle sum is the exterior diagonal action

\[
 e_{k_1}\wedge\cdots\wedge e_{k_d}
 \longmapsto
 \left(\prod_{i=1}^d\gamma_{k_i}\right)
 e_{k_1}\wedge\cdots\wedge e_{k_d}.                        \tag{1.2}
\]

For the Compound Legendre--Laguerre problem,

\[
 a_k=(-1)^k\binom nk^2,qquad
 \gamma_k=K_k^{\rm fall}\left(1-{k\over c}\right),
 \qquad K\ge n,\quad c>n.                                  \tag{1.3}
\]

Ordinary Polya--Schur theory proves that (T_gamma) preserves positive
real-rootedness.  Polarization turns this into preservation of multiaffine
real stability.  But (1.1) evaluates one signed Plucker functional on the
exterior image; stability does not prescribe the sign of that functional.

## 2. An exact counterexample inside the target multiplier chamber

The failure is not caused by choosing the wrong multiplier.  Take

\[
 P(z)=(z-304)(z-30)(z-42)(z-217)
\]

and apply the target-shaped degree-four multiplier

\[
 \gamma_k=100_k^{\rm fall}\left(1-{k\over101}\right).
\]

Here (K=100\ge4) and (c=101>4).  The input has four simple positive
roots.  The falling-factor and Euler symbols are strict finite multiplier
sequences, so the output also has four simple positive roots.  Explicitly,

\[
 T_\gamma P(z)=
 {1\over101}\left(
 9128611800z^4-56382202800z^3+102655674000z^2
 -54061560000z+8395087680\right),                           \tag{2.1}
\]

where the constant in the parenthesis is (101\cdot83119680=8395087680).
Nevertheless

\[
 H_2(T_\gamma P)=
 -{393550437085534512000\over10201}<0,
\]

\[
 \boxed{H_4(T_\gamma P)=
 -{1334730488012437198977529348932403200000000
 \over104060401}<0.}                                      \tag{2.2}
\]

The desired fourth-order orientation is positive.  Therefore none of the
following data suffices, separately or together:

1. real stability of the input and output polarizations;
2. (PF_infinity), equivalently total positivity of their coefficient
   Toeplitz matrices after the usual sign reflection;
3. the fact that the multiplier itself is the exact
   Laguerre--Euler multiplier from the target chamber.

Any Borcea--Branden or total-positivity proof must use the special
Legendre input (binom(n,k)^2), not just the stability-preserving operator.

## 3. Why the two coefficientwise Hankel-TP frameworks do not apply

The universal cumulant lifting theorem of Bao-Xuan Zhu
(arXiv:2611.01172) assumes Stieltjes or Hamburger moment positivity of
shifted cumulants.  Its coefficientwise determinant formulas ultimately
integrate nonnegative Vandermonde-square polynomials against nonnegative
jump measures.  Our raw Euler moment sequence already has (H_2<0), so it
is neither a Stieltjes nor a Hamburger moment sequence.

Multiplying the (j)-th moment by (i^j) changes an even leading determinant
by exactly

\[
 i^{d(d-1)}=(-1)^{d/2},                                    \tag{3.1}
\]

which formally removes the desired sign.  But it moves the support from
the real lattice (k) to the imaginary lattice (ik); the resulting moments
are complex and do not satisfy the real Hamburger hypotheses.  Hence the
cumulant theorem cannot be applied after this rotation either.

The branched continued-fraction theorem of Petreolle--Sokal--Zhu
(arXiv:1807.03271) proves coefficientwise Hankel total positivity from a
production matrix with nonnegative path weights, and proves the general
hypergeometric implication in the denominator-free ({}_rF_0) case.  Our
object, including the final Euler factor, is a terminating ({}_4F_2), and the Hankel index is the Euler-jet
order at (z=1), not the coefficient index of a contiguous-ratio series.
The parity twist in (1.1) would make the direct path weights signed.
Therefore no specialization of the cited production matrix presently
matches our moment sequence.

These are hypothesis failures, not merely missing changes of notation.

## 4. A stronger coefficientwise conjecture emerges after translation

Put

\[
 K=n+u,\qquad c=n+v
\]

and clear the Euler denominators:

\[
 \mathcal S_{n,d}(u,v)=
 (-1)^{d/2}(n+v)^dH_d.                                     \tag{4.1}
\]

Cauchy--Binet gives an entirely integral coefficient formula:

\[
 \boxed{
 \mathcal S_{n,d}(u,v)=
 \sum_{|I|=d}(-1)^{\sum I+d/2}\Delta(I)^2
 \prod_{k\in I}\binom nk^2
 \prod_{k\in I}(n+u)_k^{\rm fall}
 \prod_{k\in I}(n+v-k).}                                  \tag{4.2}
\]

Each product following the sign has nonnegative coefficients in (u,v).
The whole problem is now one precise parity cancellation between
(d)-subsets.

Fast exact convolution verifies that every nonzero coefficient of
(mathcal S_{n,d}) is strictly positive in the ranges

\[
\begin{array}{c|c}
d&n\text{ checked}\\ \hline
4&4\le n\le15\\
6&6\le n\le13\\
8&8\le n\le11\\
10&10\le n\le11.
\end{array}                                                 \tag{4.3}
\]

The analogous coefficientwise statement is false for (d=2): negative
translated coefficients occur from (n=4), although the numerical
reverse-Turan inequality is positive throughout the chamber by Note 1969.
This separates the proved curvature case from the genuinely compound
case.

That apparent strengthening is false.  For (d=4), all nonzero
coefficients remain positive through (n=20), but at (n=21) exact
Cauchy--Binet expansion gives exactly two negative coefficients:

\[
 [u^{71}v]\mathcal S_{21,4}
 =-821565965071443452942390400000,
\]

\[
 [u^{72}v]\mathcal S_{21,4}
 =-23850877995559037016236160000.                 \tag{4.4}
\]

These values agree with an independent 24-permutation moment-determinant
calculation.  Hence coefficientwise positivity, even before
normalization, cannot prove Note 1971 in general.  The required statement
is only positivity of the total value for (u,v\ge0), where coefficients
of different degrees may compensate.

## 5. Rook/LGV content and the exact missing involution

The positive amplitude in (4.2) has a concrete rook interpretation:

\[
 \binom nk K_k^{\rm fall}
\]

counts placements of (k) nonattacking rooks on an (n\times K) board, and
the remaining factor (binom nk) marks an additional choice of (k) rows.
The Vandermonde square is the usual two-family nonintersection factor.
Thus (4.2) has all ingredients of an LGV model except for
((-1)^{\sum I+d/2}).

Because of (4.4), no sign-reversing involution with positive unmatched
objects can exist separately inside every fixed monomial (u^av^b).
Standard LGV also does not supply cross-degree compensation because its
path network begins only after the parity-twisted subset has been chosen.
The missing theorem must compare different (u)-degrees, for example
through a positive-basis expansion valid on (u\ge0), a value-level
recurrence, or an integral representation with positive total mass.
Stability, ordinary total positivity, and monomialwise compound
positivity are all rigorously excluded.

Run

    python tools/check-note1972-stability-compound-no-go.py
