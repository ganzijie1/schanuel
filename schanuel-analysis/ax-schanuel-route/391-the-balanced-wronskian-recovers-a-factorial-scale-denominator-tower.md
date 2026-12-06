# The balanced Wronskian recovers a factorial-scale denominator tower

## Cancelling the weight principal symbol

For two homogeneous theta polynomials (P=X^rp(\lambda)) and
(R=X^rs(\lambda)) of the same weight, form the balanced bracket

\[
\mathcal W(P,R)=\frac{P\Theta R-R\Theta P}{3F}.
\]

The connection and weight terms cancel identically, leaving

\[
\boxed{
\mathcal W(P,R)
=X^{2r-2}(p s'-s p').
}

Unlike the one-column operator of Note 388, this expression has no factor
linear in (r).  It is the first theta construction in the current route
which removes the factorial derivative symbol before iterating weights.

Take the two canonically adjacent Eisenstein columns

\[
P=\widetilde G_k,
\qquad R=(2X-Y)\widetilde G_{k-2}.
\]

Note 378 shows that their boundary classes are proportional, while their
difference transverse to the cusp quotient contains the arithmetic
Eisenstein correction.  The Wronskian kills the common boundary direction
and measures precisely this transverse part.

## Exact computed content

For every even weight (8\le k\le78), exact polynomial calculation gives

\[
\boxed{
\operatorname{content}\mathcal W
(\widetilde G_k,(2X-Y)\widetilde G_{k-2})
=\operatorname{den}_{\rm odd}(B_{k-4}).
}

By von Staudt--Clausen, the right side is

\[
\prod_{\substack{p\text{ odd prime}\\p-1\mid k-4}}p.
\]

For example, at (k=40) the content is

\[
3\cdot5\cdot7\cdot13\cdot19\cdot37=959595.
\]

The identity through weight 78 is verified in
`check-balanced-eisenstein-wronskian.py`.  As in Note 379, the all-weight
identity remains a conjectural integral Rankin--Cohen formula; the finite
calculation is not promoted to a universal theorem.

## Why denominators can still accumulate at factorial scale

Suppose the displayed content formula holds for all even weights, and set
(n=k-4\).  Multiplying the odd Bernoulli denominators over even
(n\le N) gives

\[
\prod_{\substack{n\le N\\2\mid n}}
\operatorname{den}_{\rm odd}(B_n)
=\prod_{3\le p\le N+1}
p^{\lfloor N/(p-1)\rfloor}.
\]

Consequently the prime number theorem gives

\[
\log\prod_{2\mid n\le N}
\operatorname{den}_{\rm odd}(B_n)
=N\log N+O(N).
\]

Thus an individually sparse von Staudt denominator becomes a factorial-
scale resource when each prime layer is retained at every compatible
weight.  This is exactly the multilevel mechanism suggested by the recent
GRH theta arguments: the gains are small at one level but independent
across the tower.

This asymptotic conclusion is conditional only on extending the observed
content identity to all weights.  The prime-counting calculation itself
is standard and exact up to its stated asymptotic.

## The remaining height obstruction

The primitive Wronskian still contains the large Eisenstein numerator
heights.  At the target (\lambda=-1/2), computations show that its
logarithmic value and coefficient height grow on the order of the combined
heights of (\widetilde G_k) and (\widetilde G_{k-2}).  Dividing by the
von Staudt content does not remove these Bernoulli numerators.

Therefore the denominator product cannot yet be entered alone on the
finite side of a product formula.  A block determinant must cancel the
common Eisenstein heights between adjacent columns while retaining the
transverse Wronskian contents.

**FINITE-RANGE THEOREM.** The balanced adjacent-weight Wronskians have
exact odd Bernoulli-denominator content for every computed weight through
78, after the linear weight symbol has been cancelled identically.

**OPEN IDENTITY.** Prove the content formula for all even (k\ge8) from
an integral Rankin--Cohen or q-expansion formula.

**LIVE TARGET.** Assemble consecutive pairs into a block Wronskian or
Pluecker determinant in which the large boundary Eisenstein coordinates
cancel by Note 378.  The desired residual should retain
(\prod\operatorname{den}_{\rm odd}(B_{k-4})) but have only exponential,
not (K^2\log K), archimedean height.
