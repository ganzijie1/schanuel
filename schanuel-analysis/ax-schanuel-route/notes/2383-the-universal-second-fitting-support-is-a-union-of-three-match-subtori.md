# The universal second-Fitting support is a union of three-match subtori

## Universal two-parameter family

Work first over

\[
 K=\mathbb Q(X,Y)
\]

and put

\[
 f_{M,X}(T)=\prod_{i=1}^M(T-X^i),\qquad
 g_{M,Y}(T)=\prod_{j=1}^M(1-Y^jT).
\]

Let (A_M(X,Y)=g_{M,Y}(C_{f_{M,X}})).  On the open subset

\[
 U_M=\{X^i\ne X^{i'},\ Y^j\ne Y^{j'}
       \text{ for }i\ne i',j\ne j'\}\subset\mathbb G_m^2,
\]

evaluation at the (X^i)'s diagonalizes the multiplication map.  Its
diagonal entries are

\[
 g_{M,Y}(X^i)=\prod_{j=1}^M(1-X^iY^j).
\]

Because the (Y^j)'s are distinct on (U_M), each row (i) can meet at most
one column (j).  Hence

\[
 \operatorname{corank}A_M(X,Y)\ge3
\]

if and only if there are three pairs with distinct row and column indices,

\[
 (i_0,j_0),(i_1,j_1),(i_2,j_2),qquad X^{i_r}Y^{j_r}=1.
\tag{2383.1}
\]

Since the second Fitting locus of the cokernel is the locus where the
presentation matrix has corank at least three, this proves the radical
decomposition on (U_M):

\[
 \sqrt{\operatorname{Fitt}_2(\operatorname{coker}A_M)}\big|_{U_M}
 =\bigcap_{\mathcal T}
   \sqrt{(X^{i_0}Y^{j_0}-1,
          X^{i_1}Y^{j_1}-1,
          X^{i_2}Y^{j_2}-1)}\big|_{U_M},
\tag{2383.2}
\]

where (\mathcal T) ranges over three-edge matchings in the (M\times M)
grid.  Equation (2383.2) is a statement about support/radicals; it does not
yet control the integral multiplicities required for the content estimate.

## Non-collinear and collinear components

For a matching (\mathcal T), subtract the first exponent vector and write

\[
 (u,v)=(i_1-i_0,j_1-j_0),\quad
 (s,t)=(i_2-i_0,j_2-j_0),\quad D=ut-vs.
\]

The component (2383.1) is equivalently cut out by

\[
 X^{i_0}Y^{j_0}=1,\qquad X^uY^v=1,\qquad X^sY^t=1.
\]

If (D\ne0), integer elimination gives

\[
 X^D=Y^D=1.
\tag{2383.3}
\]

Thus the non-collinear component is zero-dimensional and torsion inside
(\mathbb G_m^2).  Specializing (X=2,Y=3) modulo (p^k) recovers exactly

\[
 p^k\mid\gcd(2^{|D|}-1,3^{|D|}-1)
\]

from Note 2378.

If (D=0), the two difference vectors have rank one.  The component contains
a one-dimensional algebraic subgroup cut out by a primitive relation

\[
 X^{u_0}Y^{v_0}=1.
\tag{2383.4}
\]

These are precisely the collinear resonance strata that evade the BCZ
two-dimensional gcd estimate.

## Collision boundary

Outside (U_M), powers of (X) or (Y) collide.  The boundary is supported
on the torsion divisors

\[
 X^d=1\quad\text{or}\quad Y^e=1,qquad1\le d,e<M.
\tag{2383.5}
\]

After specialization to (X=2,Y=3), these are the small-order primes isolated
in Note 2379.  Thus the earlier good-prime/bad-prime split is exactly the
open-boundary decomposition of the universal Fitting scheme.

## Geometric form of the remaining estimate

The six-coordinate content (H_M) of Note 2382 is an integral height of the
specialized second-Fitting scheme at the point ((2,3)).  Its support has only
three geometric types:

1. non-collinear codimension-two torsion components (2383.3);
2. collinear algebraic-subgroup components (2383.4);
3. collision-boundary divisors (2383.5).

The desired bound

\[
 \log H_M<(\log6/3-o(1))M^3
\]

is therefore a quantitative exceptional-intersection statement with moving
degree (M).  Fixed-target BCZ/subspace-theorem estimates handle each
non-collinear component separately, but a naive union over all three-matchings
has degree (O(M^6)) and loses the cubic scale.  The role of the
Newton--Hermite interpolation determinant is now precise: construct a Chow or
Fitting certificate for the union in (2383.2) whose *weighted* degree is only
(O(M^3)), while treating (2383.4)--(2383.5) by their one-dimensional order
structure.

This is the direct bridge from the arithmetic Smith step back to the
Ax--Schanuel/exceptional-intersection route.
