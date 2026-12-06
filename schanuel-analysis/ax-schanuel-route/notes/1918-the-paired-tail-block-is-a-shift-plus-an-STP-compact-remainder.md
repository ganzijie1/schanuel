# Note 1918. The paired tail block is a shift plus an STP compact remainder

## 1. Pair the factorial and derangement rows

Use the monomialized extreme-channel matrix of Note 1917.  For
\(0\le e<g\), define

\[
\begin{aligned}
 p_{e,r}
 &=(-1)^{r+C-1-e}G_h(r+C-1-e),\\
 d_{e,s}
 &=(-1)^{s+C-2-e}F_h(s+C-2-e).
\end{aligned}                                         \tag{1.1}
\]

The exact compact-tail identity

\[
 G_h(v)=e^{-1}F_h(v)+(-1)^vE_h(v),
\qquad
 E_h(v)=\int_0^1e^{-t}t^h(1-t)^v\,dt                 \tag{1.2}
\]

gives

\[
 \boxed{p_{e,r}=e^{-1}d_{e,r+1}+E_h(r+C-1-e).}        \tag{1.3}
\]

This is the reason for the effective-index shift in Note 1916.

## 2. The beta lift turns the factorial part into a column shift

Extend the beta block to integer column indices by

\[
 H_{r,k}=B(r+b+k+1,q+1).
\]

It is Hankel:

\[
 H_{s-1,k}=H_{s,k-1}.                                 \tag{2.1}
\]

Define the lifted paired rows

\[
\begin{aligned}
 X_{e,k}&=\sum_{r=0}^Lp_{e,r}H_{r,k},\\
 Y_{e,k}&=\sum_{s=1}^Ld_{e,s}H_{s,k},\\
 Z_{e,k}&=\sum_{r=0}^LE_h(r+C-1-e)H_{r,k}.
\end{aligned}                                         \tag{2.2}
\]

Substituting (1.3), shifting \(s=r+1\), and using (2.1) yields the exact
displacement identity

\[
\boxed{
 X_{e,k}
 =e^{-1}Y_{e,k-1}+Z_{e,k}
 +e^{-1}d_{e,L+1}H_{L+1,k-1}.}                       \tag{2.3}
\]

The last summand is an outer product in \(e\) and \(k\), hence has rank
one across the paired block.  The only noncompact part of the \(A\)-row
is therefore a one-column shift of its paired \(D\)-row.

## 3. The compact remainder is strictly totally positive

Write \(x=1-t\) in \(E_h(v)\).  Apart from positive row factors,

\[
 E_h(r+C-1-e)
 =\int_0^1x^{r+C-1-e}(1-x)^he^{x-1}\,dx.             \tag{3.1}
\]

After reversing the \(e\)-rows, the matrix

\[
 \mathcal E=(E_h(r+C-1-e))_{0\le e<g,\ 0\le r\le L}
\]

is a strictly totally positive moment matrix: every minor is an
Andreief integral of two generalized Vandermonde determinants on
\((0,1)\).  The beta matrix

\[
 \mathcal H=(H_{r,k})_{0\le r\le L,\ 0\le k<n}
\]

is also strictly totally positive.  Therefore Cauchy--Binet gives

\[
 \boxed{\mathcal Z=\mathcal E\mathcal H
 \text{ strictly totally positive after reversing the \(e\)-rows}.} \tag{3.2}
\]

In particular, every maximal minor of the compact remainder has a known
nonzero sign.

## 4. Consequence for the transversality theorem

The paired \(g\)-row part of the leading coefficient has the form

\[
 \text{shifted factorial block}
 +\text{STP compact block}
 +\text{rank-one boundary}.                           \tag{4.1}
\]

Thus the all-scale theorem of Note 1916 is no longer an arbitrary
Chebyshev--Jacobi intersection.  It is a low-displacement-rank
perturbation of an STP matrix.  Two concrete closures are now available:

1. eliminate the shifted \(Y\)-rows by a block companion/resultant
   calculation and retain a maximal minor of \(\mathcal Z\);
2. prove that the rank-one boundary cannot cancel that minor, using its
   explicit factorial valuation.

The unpaired \(P\)-rows \(e\ge g\) retain a positive factorial main term
plus the same compact remainder.  They can be appended after the paired
block by ordinary Schur-complement elimination.

Run

    python tools/check-note1918-shift-STP-remainder.py

