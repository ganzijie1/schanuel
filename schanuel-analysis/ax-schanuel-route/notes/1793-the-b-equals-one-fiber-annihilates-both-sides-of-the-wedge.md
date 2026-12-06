# Note 1793. The `b=1` fiber annihilates both sides of the wedge

## 1. Result and limitation

Use the notation of Note 1789.  For every `m>=3` (equivalently every
`n=m-3>=0`), the explicit reduced-tall identity

\[
                 U\wedge Y=0                         \tag{1.1}
\]

holds identically at `b=1`.  In fact the stronger pair of identities

\[
                       U=0,\qquad Y=0                 \tag{1.2}
\]

holds.

This is an all-size proof, not an extrapolation from larger numerical
packets.  It is also a singular specialization: the overlap block `A` and
the tall block `D` lose rank at `b=1`.  Thus (1.2) does not identify the
projective kernel at general `b`; the first nonzero divided `b-1` limit
remains part of the open problem.

## 2. Exact reproduction at `b=1`

Recall

\[
 R_q(a)=\sum_{h=0}^m\ell_h(a-q)b^h v(q+h),
 \qquad v(x)=(1,x,\ldots,x^{m-1})^T.                 \tag{2.1}
\]

At `b=1`, each coordinate of the sum is the cardinal interpolation of the
polynomial `x -> (q+x)^t`, whose degree is at most `m-1`.  Therefore

\[
 \left.R_q(a)\right|_{b=1}=v(a)                      \tag{2.2}
\]

for every `q,a`.  The original moving columns become

\[
 \left.W_a\right|_{b=1}=v(a)-uv(a)=(1-u)v(a).        \tag{2.3}
\]

Consequently the full coefficient determinant is

\[
\boxed{
 \left.\det(W_1,\ldots,W_{m-1},v(z))\right|_{b=1}
 =(1-u)^{m-1}G_m(z),}                                \tag{2.4}
\]

where

\[
 G_m(z)=V(1,\ldots,m-1)\prod_{a=1}^{m-1}(z-a).       \tag{2.5}
\]

There is no `q` dependence left in (2.4).

## 3. Shape of the collision jets

At `b=1`, the collision center is `u_0=b^d=1`.  All `u` derivatives of
(2.4) of order below `m-1` vanish at `u=1`, while

\[
 \left.\partial_u^{m-1}ig((1-u)^{m-1}G_m(z)\big)
 \right|_{u=1}
 =(-1)^{m-1}(m-1)!G_m(z).                            \tag{3.1}
\]

Moreover every positive `q` derivative vanishes.  In the normalized Taylor
definition of Note 1789 this proves

\[
 H_1=0.                                               \tag{3.2}
\]

The matrix `B_0=H_0Q` has at most one nonzero row, its row `m-1`.  Its node
order is

\[
 d,d+1,0,1,\ldots,n
 =m-2,m-1,0,1,\ldots,m-3.                            \tag{3.3}
\]

By (2.5), `G_m` vanishes at every node in (3.3) except `0`.  Hence `B_0`
has exactly one nonzero entry:

\[
 (B_0)_{m-1,,\mathrm{node} 0}
 =(-1)^{m-1}(m-1)!G_m(0)\ne0.                        \tag{3.4}
\]

In particular the overlap block `A` is zero, while the lower block `D` is
supported only in its last row and its node-`0` column.

## 4. Both wedge vectors vanish

The unnormalized leakage vector of Note 1789 is

\[
 Y=(B_1)_{2:m,0:2}\operatorname{adj}(A)e_0.          \tag{4.1}
\]

Equation (3.2) immediately gives `Y=0`.

The candidate is inserted as

\[
 \widetilde W=(0,W_{n,0}(b),\ldots,W_{n,n-1}(b))^T. \tag{4.2}
\]

The leading zero is precisely its node-`0` coordinate.  Since (3.4) says
that this is the only column seen by `D` at `b=1`,

\[
 U=D\widetilde W=0.                                  \tag{4.3}
\]

Equations (4.1)--(4.3) prove (1.2), and hence every coordinate
`U_sY_0-U_0Y_s` of (1.1), for all `n`.

## 5. What a nondegenerate continuation must prove

The literal specialization has killed both sides, so cancellation of their
common `b-1` orders is essential.  A useful continuation of this result must
determine valuations

\[
 \nu_U=\min_s\operatorname{ord}_{b=1}U_s,
 \qquad
 \nu_Y=\min_s\operatorname{ord}_{b=1}Y_s             \tag{5.1}
\]

and prove that the divided leading vectors

\[
 (b-1)^{-\nu_U}U\big|_{b=1},\qquad
 (b-1)^{-\nu_Y}Y\big|_{b=1}                          \tag{5.2}
\]

are proportional.  Note 1789's short binomial remainder is suited to this:
each nonoverlap `B` column already displays a factor `(1-b)^{m+1}` before
Euler derivatives are taken.  The overlap normalization can change the
net order, so no valuation is asserted here without that bookkeeping.

## 6. Exact audit

`tools/check-reduced-tall-vandermonde-cardinal-sum.py` now audits (2.4),
(3.1), the one-entry support (3.4), and `D tilde(W)=0` over the already used
range `m<=9`.  It does not enlarge the collision-jet packet range and does
not substitute finite evidence for the all-size proof above.
