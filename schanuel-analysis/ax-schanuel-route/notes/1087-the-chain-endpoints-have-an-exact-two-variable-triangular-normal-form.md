# The chain endpoints have an exact two-variable triangular normal form

Status: this note proves that, for any fixed finite range of chain indices,
the cross-`v` differences have an explicit triangular monomial normal form
with no hidden *ungraded local* relation.  The formal coordinates are
explicit.  It does **not** identify their true endpoint grading: that grading
also counts the arm step, and in the local Rees presentation `tC` has weight
two.  Consequently the calculation below cannot by itself decide whether a
given monomial belongs to `T_n` or `H_n`; that remains part of cross-wall
exactness.

## 1. A second universal coordinate

Retain `Q` from Note 1086 and put

\[
 C(x)=(1+x)(2+x),
 \qquad Z(x)={C(x)\over2}-1={3x+x^2\over2}.      \tag{1}
\]

The base factor in the chain normal form satisfies

\[
 B_{d,m}=(2+x)^m(1+x)^{-(d-m)}
        =B_{d,0}C(x)^m
        =2^mB_{d,0}(1+Z)^m.                     \tag{2}
\]

By Note 1086, the length-`m` difference space is

\[
 B_{d,m}\operatorname {span}\{Q,Q^2,\ldots,Q^m\}. \tag{3}
\]

## 2. Triangular monomial basis

Fix a maximal boundary distance `n`.  For fixed `k`, the allowed chains have
`m=k,k+1,...,n`.  Equations (2)--(3) give the functions

\[
 B_{d,0}Q^k(1+Z)^m,qquad k\le m\le n.          \tag{4}
\]

The binomial coefficient matrix changing

\[
 ((1+Z)^m)_{k\le m\le n}
 \quad\hbox{to}\quad
 (Z^j)_{0\le j\le n-k}                         \tag{5}
\]

is triangular after successive finite differences and has nonzero diagonal.
Consequently the entire chain endpoint space on either parity board is

\[
 \boxed{
 B_{d,0}\operatorname {span}
 \{Z^jQ^k:k\ge1, j\ge0, j+k\le n\}.}          \tag{6}
\]

For this algebraically truncated range its dimension is

\[
 \sum_{k=1}^n(n-k+1)={n(n+1)\over2}=|\mathcal T_n|. \tag{7}
\]

## 3. There are no hidden formal relations

At the origin,

\[
 Z={3\over2}x+O(x^2),
 \qquad Q=-{1\over2}x-{1\over2}y+O((x,y)^2).    \tag{8}
\]

Therefore

\[
 \det {\partial(Z,Q)\over\partial(x,y)}(0,0)
 =\det\begin{pmatrix}3/2&0\\-1/2&-1/2\end{pmatrix}
 =-{3\over4}\ne0.                               \tag{9}
\]

The formal inverse-function theorem gives

\[
 \mathbb Q[[x,y]]=\mathbb Q[[Z,Q]].             \tag{10}
\]

Since `B_(d,0)` is a unit, the monomials in (6) are linearly independent in
the unrestricted local source module.  Hence all local cross-`v` relations
were already accounted for by the adjacent chain differences of Note 1086;
there is no further local syzygy among their endpoint symbols.

## 4. The endpoint-grading warning

There are two copies of (6), based at adjacent deficits `d=D-1,D`.  Their
unit factors obey

\[
 B_{D-1,0}=(1+x)B_{D,0}.                        \tag{11}
\]

In the unrestricted bivariate series module this identifies the two bases
through a unit.  At the finite source wall, however, the `x=tw` part of that
unit shifts both source degree and deficit, so ordinary unit elimination does
not automatically commute with truncation.

More importantly, the cutoff `j+k<=n` used in (6) is a cutoff on the chosen
finite chain-index range, not yet a theorem about the residual-distance
grading.  In the local Rees presentation of Note 1083 the arm move `tC` is
assigned weight two.  The candidate half-staircase has standard monomials

\[
 z^{n-1-2j}w^j,qquad 0\le2j<n,                 \tag{12}
\]

with shell size `ceil(n/2)`.  Determining which of `Z,Q` represents the
degree-one endpoint move and which combination represents the degree-two arm
move requires the actual finite-wall presentation.  What (6)--(10) prove is
local independence and triangularity only.  They remove possible hidden
analytic syzygies, while `CVX(s)` still must supply the grading and the
coupling of the two adjacent parity boards.
