# Note 1930. The last particle can be eliminated with a uniform sign

## 1. Strict increase in the final node

Use the positive ensemble \(\mathcal A(R)\) of Note 1929, and fix

\[
 r_1<\cdots<r_{g-1}<r,
 \qquad g=4N,\quad L=59N.
\]

Then \(r\mapsto\mathcal A(r_1,\ldots,r_{g-1},r)\) is strictly increasing.
Indeed:

* the scalar weight satisfies
  \[
  {w_{r+1}\over w_r}
  =(r+7N+1){r+L\over r+L+1}>7N+1;
  \]
* every factor \(r-r_i\) in the Vandermonde is increasing;
* the row determinant is increasing in its final positive node.

For the last assertion, use the Cauchy--Binet expansion of Note 1929.
Each nonzero summand is a generalized rising-factorial alternant.  Dividing
it by the Vandermonde gives a factorial Schur polynomial with parameter
sequence \(0,-1,-2,\ldots\).  Its tableau formula has only positive,
coordinatewise increasing factors on the positive orthant.  Restoring the
Vandermonde proves the assertion term by term.

Consequently

\[
 {\mathcal A(R,r+1)\over\mathcal A(R,r)}>7N+1.       \tag{1.1}
\]

## 2. Reverse pairing removes one alternating variable

Put \(a_r=\mathcal A(R,r)\), where \(r_{g-1}<r\le L\).  Pair the sum from
its upper endpoint:

\[
 S(R)=\sum_{r=r_{g-1}+1}^L(-1)^{L-r}a_r.
\]

Every pair is \(a_u-a_{u-1}>0\), with at most one unpaired positive lower
term.  Hence

\[
 \boxed{S(R)>0,\qquad
 S(R)\ge a_L-a_{L-1}
 >\left(1-{1\over7N+1}\right)a_L.}                 \tag{2.1}
\]

Thus the last-node cancellation is solved for every \(N\), with a uniform
quantitative margin.  The original determinant becomes an alternating
sum over only \(g-1\) nodes, with positive effective amplitude \(S(R)\).

## 3. The precise remaining lemma

To iterate (2.1), one must prove that \(S(R)\), as a function of its last
remaining node \(r_{g-1}\), is again strictly increasing.  Positivity
alone is insufficient because moving \(r_{g-1}\) also moves the lower
limit in the eliminated tail.

At \(N=1\), exhaustive reverse nesting over all \(\binom{59}{4}\) states
has the following minimum adjacent ratios before successive eliminations:

\[
 35.96,\qquad17.66,\qquad7.55,\qquad4.11.           \tag{3.1}
\]

Every state at every level is positive.  This is strong evidence for the
needed preservation theorem, but (3.1) is a diagnostic, not its proof.
The next target is therefore exact and local:

> Reverse alternating tail summation preserves increasing fibers for the
> factorial-Schur ensemble (3.1) of Note 1929.

This is naturally a sign-regular Neville-elimination or nonintersecting-
path statement, rather than a new moment-positivity assertion.

Run

    python tools/check-note1930-last-particle-elimination.py

