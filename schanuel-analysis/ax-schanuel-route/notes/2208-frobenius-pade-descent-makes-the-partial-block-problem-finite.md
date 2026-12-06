# Note 2208. Frobenius--Padé descent makes the partial-block problem finite

## 1. A homogeneous equation in every positive digit layer

Let (q=p^e), (e\ge1), and retain the notation

\[
 R(X)=1-6X+X^2,
 \quad H_q(X)=R(X)^{(q-1)/2},
 \quad F_q(X)=H_q(X)G_p(X^q).
\]

In characteristic (p), the second factor has zero derivative and
((q-1)/2=-1/2).  Therefore

\[
 \boxed{R F_q'-(3-X)F_q=0.}                         \tag{1.1}

This is stronger than applying Note 2206 separately to every Cartier
section.

## 2. A row relation gives an overlong rational approximation

Consider a stable layer (Q=pq\ge3m).  A row relation is represented by

\[
 \Lambda(X)=\sum_{i=0}^{m-1}\lambda_iX^{m-1-i}.
\]

The (2m) column equations say

\[
 [X^k]\Lambda F_q=0,
 \qquad m\le k\le3m-1.                              \tag{2.1}

Write (Lambda=X^tD), (D(0)\ne0), and put (r=m-t).  Then
(deg D\le r-1), and if (N) is the part of (DF_q) below degree
(r),

\[
 F_q-\frac ND=O(X^{r+2m}).                           \tag{2.2}

The numerator in the differential equation for (N/D) has degree at
most (2r-1), whereas (2.2) makes it vanish to order at least
(r+2m-1>2r-1).  Hence it vanishes identically and (N/D) is a
rational solution of (1.1).

## 3. Frobenius descent

Since (H_p) is one nonzero solution of (1.1), the quotient of any two
solutions has derivative zero.  Thus

\[
 \frac ND=H_p(X)Z_1(X^p),qquad Z_1\in\mathbf F_p(X). \tag{3.1}

After division by the unit (H_p(0)=1), (2.2) descends to a rational
approximation to (F_{q/p}).  Repeating gives

\[
 \frac ND=H_q(X)Z(X^q),                              \tag{3.2}

where (Z\in\mathbf F_p(X)) approximates the base polynomial (G_p).

At an intermediate scale (s=p^j<q), a conservative common degree
bound and contact-order bound are

\[
 h_s=\left\lceil\frac{r-1}{s}\right\rceil,
 \qquad
 M_s=\left\lceil\frac{r+2m}{s}\right\rceil.         \tag{3.3}

The stability inequalities (q\le m\le pq/3), together with (r\le m),
give

\[
 M_s\ge2h_s+3\qquad(s<q).                            \tag{3.4}

An elementary division into the cases
(lceil r/s\rceil\ge5) and (lceil r/s\rceil\le4) proves (3.4): in
the first case (m\ge r) supplies the margin, while in the second case
(q/s\ge p\) does.  Hence no intermediate descent step loses the strict
differential-equation margin.

## 4. The finite terminal table

For the only stable states left by Note 2206, (m<4q).  At (s=q),
(3.3) gives

\[
 0\le h_q\le4,
 \qquad3\le M_q\le12.                               \tag{4.1}

Keeping the exact ceiling constraints leaves the following finite set:

\[
\begin{array}{c|l}
h_q&M_q\\ \hline
0&3,4,5,6,7,8\\
1&3,4,5,6,7,8,9\\
2&4,5,6,7,8,9,10\\
3&7,8,9,10,11\\
4&10,11,12.
\end{array}                                         \tag{4.2}
\]

For a terminal pair ((h,M)), the denominator coefficients of a Padé
approximant are the kernel of the fixed rational matrix

\[
 \mathcal P_{h,M}=(B_{k-j})_{
 h+1\le k<M,\ 0\le j\le h}.                         \tag{4.3}

Over characteristic zero, a kernel vector with nonzero constant term
exists only for

\[
 \boxed{(h,M)=(1,3),(2,4),(2,5),(3,7).}             \tag{4.4}

All other terminal states are excluded by one of the finite minors in
(4.3), apart from the finite set of primes dividing those minors.

For the three one-dimensional exceptional Padé spaces in (4.4), primitive
denominators may be chosen as

\[
\begin{array}{c|c|c}
(h,M)&D(X)&|\operatorname{Res}(R,D)|\\ \hline
(1,3)&9X-2&23\\
(2,5)&1723X^2-936X+114&219577\\
(3,7)&9235869X^3-4865692X^2+528270X+10120
 &503\cdot6481\cdot2132279.
\end{array}                                         \tag{4.5}

These resultants identify exactly the primes at which cancellation with
the lifted (H_q) can occur in those one-dimensional states.  The
two-dimensional state ((2,4)), the prime divisors of the nonexceptional
minors, and the finitely many small denominator primes still require a
single integral Smith/resultant audit.

Thus the three infinite partial-block intervals of Note 2207 have been
reduced to a finite calculation involving matrices of size at most
(8\times5).  This is a genuine all-order reduction in (q), but the
finite integral audit has not yet been declared complete.

## 5. Verification

Run

```text
python tools/check-note2208-frobenius-pade-descent.py
```

The checker verifies (1.1), the reachable terminal table, the four
characteristic-zero Padé exceptions, and all three resultants in (4.5).

