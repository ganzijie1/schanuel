# Note 2210. Frobenius descent closes the (p=5,7) crossings and proves ODBS

## 1. The last crossing block

Let (p\in\{5,7\}), let (Q=pq), and suppose

\[
 2m<Q<3m,
 \qquad d=Q-2m>q.                                  \tag{1.1}

As in Note 2206, the columns after the (Q)-threshold give rank (m-d)
on the bottom rows.  It remains to prove that the top (d) rows have
rank (d) in the left (q)-layer.  There are

\[
 L=Q-m=\frac{Q+d}{2}                                \tag{1.2}

available columns.

If a top-row relation has (Lambda=X^tD), put (r=d-t).  Its column
equations give

\[
 F_q-\frac ND=O(X^{r+L}),
 \qquad \deg N,\deg D\le r-1.                       \tag{1.3}

The homogeneous differential equation of Note 2208 forces Frobenius
descent at every positive digit level.

## 2. The two terminal tables

At the base level, the only reachable Padé states are

\[
\begin{array}{c|l}
p=5&(0,4),(1,4),(1,5),(2,5),\\
p=7&(0,5),(1,5),(1,6),(2,6),(2,7),(3,7).
\end{array}                                         \tag{2.1}

Direct exact row reduction over the appropriate finite field gives:

* for (p=5), only ((2,5)) has a kernel vector with nonzero constant
  denominator coefficient;
* for (p=7), only ((3,7)) has such a vector.

Representatives are

\[
\begin{array}{c|c|c}
p&A(X)&B(X)\\ \hline
5&3X^2+X&4X^2+2X+2,\\
7&6X^3+3X^2+6X&2X^3+5X^2+5X+4.
\end{array}                                         \tag{2.2}

In both rows

\[
 \deg A=\deg B=h,
 \qquad \gcd(B,R)=1.                                \tag{2.3}

## 3. Lift obstruction

Reversing the Frobenius descent lifts (A/B) to

\[
 H_q(X)\frac{A(X^q)}{B(X^q)}.                       \tag{3.1}

Because of (2.3), no root of (H_q) cancels.  The reduced numerator
therefore has degree

\[
 (q-1)+qh=(h+1)q-1.                                 \tag{3.2}

On the other hand, the original relation bound and the terminal height
give

\[
 \deg N\le r-1\le hq.                               \tag{3.3}

Equations (3.2) and (3.3) are incompatible.  Hence the top (d)-row
block has full rank.  Together with the bottom threshold block, the
whole (m\times2m) matrix has rank (m).

## 4. ODBS theorem

Notes 2205--2210 now cover every possible position of the next
(p)-power (Q):

1. (Q\le2m): the direct anti-triangular (Q)-window;
2. (2m<Q<3m): Note 2206 for (p=3) and (p\ge11), and this note for
   (p=5,7);
3. (Q\ge3m): the stable-layer theorem of Note 2209.

Therefore:

> **Odd-prime double-width saturation (ODBS).** For every (m\ge1) and
> every odd prime (p), the cleared symmetric-beta matrix
> (Z^{(m,2m)}(S)) has row rank (m) over (mathbf F_p(S)).

Equivalently, no odd prime divides the coefficient content of every
maximal minor.  Combining ODBS with Note 2204 gives

\[
 \boxed{\log g_m\le m\log2=o(m^2)}                  \tag{4.1}

for the common integer coefficient content (g_m) of all width-(2m)
maximal minors.

This closes the finite-place beta saturation theorem required by the
image-lattice step.  It does not by itself prove the remaining
Archimedean/all-embedding determinant inequality or Schanuel's
conjecture.

## 5. Verification

Run

```text
python tools/check-note2210-p5-p7-crossing-descent.py
```

The checker enumerates every reachable terminal state, verifies strict
descent at all intermediate levels, computes both surviving kernels and
their coprimality with (R), and independently checks all crossing
matrices through several prime powers.

