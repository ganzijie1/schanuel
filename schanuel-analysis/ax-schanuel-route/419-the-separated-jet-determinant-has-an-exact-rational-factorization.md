# The separated-jet determinant has an exact rational factorization

## 1. The two diamond exponents

For the degree-(d_0) Laurent diamond of Note 417, put

\[
 I(d_0)=\sum_{(i,r)\in\mathcal D_{d_0}}i,
 \qquad
 R(d_0)=\sum_{(i,r)\in\mathcal D_{d_0}}\max(r,0).
\]

Direct summation gives

\[
 I(d_0)=\sum_{i=0}^{d_0}i(2(d_0-i)+1)
 =\frac{d_0(d_0+1)(2d_0+1)}6,                          \tag{1.1}
\]

and

\[
 R(d_0)=\sum_{n=0}^{d_0}\frac{n(n+1)}2
 =\binom{d_0+2}{3}.                                    \tag{1.2}
\]

At level (s), let (d_s=m-2s) and (q_{m,s}=(d_s+1)^2).  Then

\[
 \sum_s I(d_s)=\binom{m+3}{4},                         \tag{1.3}
\]

while

\[
 \sum_sR(d_s)=E_{m+1},                                 \tag{1.4}
\]

where (E_m=\sum_s s(m-2s+1)^2) is the quadratic-relation exponent of
Notes 399--401.  Both identities follow by subtracting the formula at
(m-2); the initial cases are immediate.  In particular,

\[
 \sum_s I(d_s)=\frac1{24}m^4+O(m^3),
 \qquad
 \sum_sR(d_s)=\frac1{48}m^4+O(m^3).                    \tag{1.5}
\]

## 2. Exact normalized determinant

Use the integral columns

\[
 \mathscr H^sU_{i,r}w_s(\lambda)
\]

of Note 417, the unit tangential Newton rows of Note 418, and divide the
normal row at level (s) by (s!(2a)^s).  Let (\mathscr D_m) denote the
resulting square jet determinant.

### THEOREM 2.1

Up to sign,

\[
 \boxed{
 \mathscr D_m=
 2^{-\binom{m+3}{4}}
 \left(\frac ad\right)^{E_{m+1}}
 \prod_{s=0}^{\lfloor m/2\rfloor}
 w_s(-1/2)^{q_{m,s}}.}                                 \tag{2.1}
\]

### Proof

The normal normalization makes every diagonal relation block equal to one by
(4.1)--(4.2) of Note 418.  The tangential Newton determinant is a unit by
Theorem 2.1 there.  Carrier multiplication contributes
(w_s(-1/2)^{q_{m,s}}).  Finally, (5.1) of Note 417 contributes

\[
 \left(-\frac12\right)^{I(d_s)}
 \left(\frac ad\right)^{R(d_s)}
\]

at level (s).  Multiply over (s) and use (1.3)--(1.4). \(\square\)

Thus the determinant is not merely algebraic; it is an explicitly factored
nonzero rational number under the hypothetical relation.

## 3. Separation of the quartic factors and the unresolved carrier height

The first two factors in (2.1) have logarithmic size (O(m^4)).  They are
not a new cost of the theta carrier.  They are the exact rational-coordinate
and quadratic-relation terms of the critical-wall ledger in Note 401:

\[
 \frac{\binom{m+3}{4}}{mN_m}\longrightarrow\frac14,
 \qquad
 \frac{E_{m+1}}{mN_m}\longrightarrow\frac18.           \tag{3.1}
\]

The last factor is the only carrier-dependent term.  Notes 410--412 prove
the relative bound

\[
 \log\|w_k\|_1
 \le\log\|P_k\|_1+\log\|S_k\|_1-log d_k+\log k.       \tag{3.2}
\]

After convolution, the last two terms in (3.2) give the positive
(m^3\log m/6+O(m^3)) surplus.  But the two Eisenstein input heights in
(3.2) have not been cancelled in the standalone determinant (2.1).  The unit
determinant of Note 418 removes hidden tangential Vandermonde costs; it does
not remove these source heights.  Note 420 gives an exact finite-scale audit
showing that the primitive carrier values eventually dominate the quartic
contraction in (2.1).

## 4. Remaining comparison

The carrier lift is now explicit at the level of rank, integral columns,
field of definition, Hasse normalization, and determinant factorization.  It
is not yet closed metrically.  First one must place (2.1) in a two-input
Pluecker or spectral block that cancels the common Eisenstein main heights in
(3.2).  Only then can the two quartic factors be matched, term for term, with
the arithmetic lower and analytic upper bounds of Note 401 to an
(O(m^3)) remainder.

This is narrower than the selected-sheet norm problem of Note 408: for this
explicit determinant the transcendental target coordinates already cancel.
What is still missing is the metrized source-height cancellation followed by
the quantitative analytic upper bound for the same Newton/Hasse row packet,
not an algebraic orbit-propagation theorem.
