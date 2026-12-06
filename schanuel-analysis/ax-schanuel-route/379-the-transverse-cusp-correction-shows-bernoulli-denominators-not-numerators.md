# The transverse cusp correction shows Bernoulli denominators, not numerators

## Definition of the correction

Note 378 gives

\[
N_{k+2}(2X-Y)\widetilde G_k
-N_k\widetilde G_{k+2}=F H_k,
\qquad F=XY(X-Y),
\]

for every tested even weight. Let

\[
c_k=\gcd(\text{coefficients of }H_k).
\]

The boundary part of the transition telescopes the Bernoulli numerators.
The integer \(c_k\) measures the finite content which remains in the
transverse cusp correction.

## Exact computation through weight 80

For every even \(6\leq k\leq78\), the exact polynomial computation gives

\[
\boxed{
c_k=\prod_{\substack{p\ {\rm odd\ prime}\\p-1\mid k-2}}p.
}
\]

By the von Staudt--Clausen theorem, the right-hand side is precisely the
odd part of the denominator of \(B_{k-2}\).

Examples are

\[
\begin{array}{c|c|c}
k&c_k&\text{factorization}\\ \hline
6&15&3\cdot5\\
8&21&3\cdot7\\
14&1365&3\cdot5\cdot7\cdot13\\
32&7161&3\cdot7\cdot11\cdot31\\
38&959595&3\cdot5\cdot7\cdot13\cdot19\cdot37.
\end{array}
\]

The identities, coefficient gcds, and Bernoulli denominators are verified
using exact rational arithmetic in
check-level4-cusp-correction-content.py.

**FINITE-RANGE THEOREM.** The displayed formula holds exactly for every
even \(k\) in the stated range. This is a finite symbolic theorem, not a
proof for all weights.

## Growth consequence if the pattern is general

The von Staudt product is indexed by divisors \(d\mid k-2\) for which
\(d+1\) is prime. Hence

\[
\log c_k
\leq\sum_{d\mid k-2}\log(d+1)
\leq\tau(k-2)\log(k-1).
\]

This is \(k^{o(1)}\), whereas

\[
\log N_k=k\log k+O(k).
\]

Thus, if the computed formula holds in all weights, the cusp correction
retains only a Bernoulli-denominator-sized content. It cannot replace the
factorial-scale numerator resource which telescopes on the boundary line.

## Interpretation

The standard theta transition separates the two classical Bernoulli
phenomena cleanly:

1. the large odd numerator \(N_k\) belongs to the special Eisenstein
   boundary vector and telescopes between adjacent weights;
2. the transverse cusp correction carries the small squarefree
   von Staudt denominator from weight \(k-2\).

Neither piece supplies the GRH-type stagewise numerator gain:

- the numerator is not independent from level to level;
- the transverse content is too small.

**CONJECTURAL GENERAL FORMULA.** For every even \(k\geq6\),

\[
\operatorname{content}(H_k)
=\operatorname{den}_{\rm odd}(B_{k-2}).
\]

A proof should follow from an integral Rankin--Cohen or Gauss--Manin
description of the transition \(2X-Y\), together with the
von Staudt--Clausen denominator theorem. That integral identity has not yet
been derived here.

**REVISED BARRIER.** Ordinary multiplication in the level-four theta ring
does not convert the Bernoulli numerators into independent cuspidal Smith
factors. A useful multilevel theta lift must use a genuinely different
transverse arithmetic quotient, not merely the cusp correction forced by
the polynomial ring.
