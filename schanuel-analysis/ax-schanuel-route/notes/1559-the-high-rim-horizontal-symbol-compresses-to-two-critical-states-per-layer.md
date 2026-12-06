# Note 1559. The high-rim horizontal symbol compresses to two critical states per layer

Note 1555's constant terminal-block guess fails at \(D=39\), while Note 1549
shows that the active Newton-layer packet grows.  This note proves the first
uniform bound at the correct growing scale.  It is a theorem about the
horizontal filtered symbol; the final coupled prefix rank remains open.

## 1. High-rim intervals are shorter than every relevant prime

Put

\[
 \tau=\left\lfloor{(D+2)^2\over4}\right\rfloor,
 \qquad h=\lceil D^{2/3}\rceil+1,
 \qquad T=\tau-h.
\]

In Newton layer \(v\), whose Ferrers width is \(\lambda_v\), the retained
horizontal exponents form the interval

\[
 I_v=[\max(0,T-v),\lambda_v-1].
\]

The Ferrers boundary satisfies \(\lambda_v-1+v\le\tau\).  Therefore

\[
                 |I_v|=\lambda_v+v-T\le h+1.           \tag{1.1}
\]

For \(D\ge5\), \(h+1\le D\).  Hence every relevant prime \(p>D\) satisfies

\[
                         |I_v|<p.                       \tag{1.2}
\]

Consequently \(I_v\) contains at most one multiple of \(p\).  This is an
all-parameter statement; no prime enumeration is involved.

## 2. Horizontal triangular cancellation

On the associated graded of total degree, horizontal forward difference has

\[
                  \operatorname{in}(\Delta_K K^q)=qK^{q-1}.       \tag{2.1}
\]

Order each layer by decreasing \(q\).  Whenever \(q\not\equiv0\pmod p\)
and the target \(q-1\) is still in the retained interval, (2.1) is a unit
pivot.  Gaussian elimination, equivalently algebraic discrete Morse
cancellation, removes this source-target pair.  The only positions which
cannot be removed by these unit leading arrows are

1. the lower boundary of \(I_v\), whose image leaves the retained window;
2. the unique possible \(q\in I_v\) divisible by \(p\).

If these positions coincide there is only one critical state.  Thus every
active layer contributes at most two horizontal critical states.

Let \(L_D\) be the number of active layers.  The explicit even/odd Ferrers
width formulas give

\[
                 L_D\le2\lceil\sqrt h\rceil+4.          \tag{2.2}
\]

Indeed, for \(D=2d\), layers \(v=2j-1,2j\) have width
\(\tau-j^2\).  Activity gives respectively
\((j-1)^2<h\) and \((j-1)^2<h+1\).  For \(D=2d+1\), layers
\(v=2j,2j+1\) have width \(\tau-j(j+1)\), and activity gives
\(j(j-1)<h\) and \(j(j-1)<h+1\).  Counting these possible integers
\(j\), including the central layers, yields (2.2).

It follows that the horizontal high-rim symbol reduces to a Schur/Morse
matrix of size at most

\[
       2L_D\le4\lceil\sqrt h\rceil+8=O(D^{1/3}).        \tag{2.3}
\]

This proves the correct scale suggested by the \(D=39\) counterexample to a
constant terminal block.

## 3. What this does and does not prove

Vertical Newton transport has unit coefficients at primes \(p>D\), so it can
be incorporated after the horizontal cancellations without creating new
horizontal critical positions.  It may, however, create a dense Schur
complement among the surviving states.  Moreover Notes 1536--1537 show that
the full triangular difference bicomplex is not strictly filtered and cannot
be replaced by its monomial symbol without a comparison theorem.

Therefore (2.3) proves:

* the number of possible horizontal (p)-critical and cutoff states is
  (O(D^{1/3}));
* any faithful filtered Morse/Schreyer reduction only needs a growing block
  at that scale.

It does **not** yet prove:

* that the shifted-Popov common-prefix defect (b(D)) is bounded by (2L_D);
* that the coupled surviving Schur block is nonsingular;
* that its maximal-minor ideal is primitive or has low-height Bezout
  coefficients.

The next required theorem is a filtered comparison showing that the unit
horizontal cancellations lift through the complete monic Newton reduction
and the first-Bockstein saturation.  Once that is established, the remaining
rank problem is an explicit (O(D^{1/3}))-dimensional multi-subresultant.

`tools/check-high-rim-horizontal-morse-compression.py` verifies the interval
bound, the active-layer estimate, and the resulting critical-state count
through (D=10000) by default.
