# Note 1758. The first Schur leakage has no zero-node component

## 1. Result

Consider the `h=2` collision `d=m-2` and the particular solve isolated in
Note 1756,

\[
 Dz=L_1A^{-1}e_0.                                      \tag{1.1}
\]

The coordinates of `z` correspond, in order, to the nonoverlap node
vectors

\[
 v(0),v(1),\ldots,v(m-3).
\]

This note proves for every `m>=3`

\[
 \boxed{z_0=0.}                                        \tag{1.2}

Thus the first leakage actually lies in
`span(v(1),...,v(m-3))`.  Deleting the zero coordinate and one redundant
equation gives an exact `(m-3)`-dimensional particular solve.  This is a
strict reduction, but not yet the desired closed formula for all remaining
coordinates.  Exact data through `m=7` at `b=3` suggest a structured
finite-difference vector; no unsupported all-`b` formula is inferred.

## 2. The coordinate-extracting functional

Put

\[
 p_0(x)=\prod_{j=1}^{m-3}{x-j\over-j}.                 \tag{2.1}
\]

There is a unique row functional `Lambda_0` on moment vectors such that

\[
 \Lambda_0v(x)=p_0(x).
\]

On the consecutive nonoverlap nodes it satisfies

\[
 \Lambda_0v(0)=1,
 \qquad \Lambda_0v(j)=0\quad(1\le j\le m-3).          \tag{2.2}

Consequently `Lambda_0` extracts exactly the first coordinate of any
vector in `span(v(0),...,v(m-3))`.

## 3. Taylor leakage in the original columns

Let `d=m-2`, `u_0=b^d`, and use the notation of Note 1749.  The two
overlap nodes are `d,d+1`.  Write the normalized first two overlap wedges
as

\[
 \Xi_0(\epsilon),\Xi_1(\epsilon).
\]

The vector `x=A^{-1}e_0` is precisely the linear combination of their
constant terms whose node evaluations on the overlap are `(1,0)`.  Its
first Taylor leakage into the quotient by the overlap is the vector whose
nonoverlap coordinates are `z` in (1.1).

Differentiate the original interpolation columns before taking the wedge.
Every summand is a cardinal derivative on one of the consecutive grids.
For the cardinal polynomials `ell_r` on that grid and every polynomial
`p` of degree below the grid size,

\[
 \sum_r\ell_r'(a)p(r)=p'(a).                           \tag{3.1}

Apply `Lambda_0`, so that every last moment column `v(r)` is replaced by
`p_0(r)`.  In the leakage combination selected by `x`, the terms coming
from translating a cardinal polynomial give the left side of (3.1), while
the terms coming from translating its node vector give `-p_0'(a)`.
They cancel identically.  The two overlap endpoint terms cancel in the
same identity; the factors `b^r`, `u_0`, and the overlap normalization are
common to the paired terms and do not affect the cancellation.  Therefore

\[
 \Lambda_0(\text{first leakage})=0.                   \tag{3.2}

By (2.2), the left side is exactly `z_0`.  This proves (1.2).  Notice that
the proof uses the original Taylor columns and polynomial reproduction,
not a formula for `D^{-1}`.

## 4. The exact smaller solve

Write

\[
 D=(D^{(0)}\ D^{(+)}),\qquad z=(0,z_+)^T,
 \qquad y=L_1A^{-1}e_0.                               \tag{4.1}

Then

\[
 D^{(+)}z_+=y.                                         \tag{4.2}

The matrix `D^(+)` has `m-2` rows and `m-3` columns.  Since (1.1) has a
unique solution and its first coordinate is zero, `D^(+)` has full column
rank and (4.2) is consistent.  Let `rho` be any row for which deleting row
`rho` leaves a nonsingular matrix; then

\[
 \boxed{z_+=\left(D^{(+)}_{\widehat\rho}\right)^{-1}
 y_{\widehat\rho}.}                                   \tag{4.3}

The last `m-3` rows work in every exact packet through `m=7`.  An all-`m`
proof that this fixed minor is nonzero would turn (4.3) into a canonical
recurrence.  Even without fixing `rho`, (4.2) is an exact smaller
particular-solve formulation and loses one dimension.

Equation (4.3) must not be estimated by a generic adjugate: that would
restore the cubic loss.  The remaining task is to identify the
finite-difference structure of this consistent tall system.

## 5. Exact data

At `b=3`, normalize by the final nonzero coordinate.  The solutions are

\[
\begin{array}{c|l}
m&z/z_{m-3}\\ \hline
3&(0),\\
4&(0,1),\\
5&(0,-1/45,1),\\
6&(0,1/936,-19/468,1),\\
7&(0,-1/14050,23/8430,-47/843,1).
\end{array}                                             \tag{5.1}

After clearing denominators the nonzero parts begin

\[
 (1),\quad(-1,45),\quad(1,-38,936),\quad
 (-3,115,-2350,42150).                                 \tag{5.2}

The alternating signs and relatively small cleared coefficients strongly
suggest a consecutive-grid recurrence.  They are not ordinary binomial or
diagonal rescalings of the endpoint vectors from Note 1753.

Computing a symbolic rational function of `b` by full matrix inversion
through `m=9` is not a proof strategy and becomes prohibitively large.
The correct next step is to derive the recurrence of (4.2) directly from
the cardinal identity (3.1), retaining `b` symbolically.

## 6. Height consequence and remaining lemma

The deletion `z_0=0` itself costs no height.  If the tall finite-difference
system (4.2) admits a bidiagonal/Pascal elimination whose cumulative
`l1` norm is

\[
 \exp O(m^2(\log(m+1)+h(b))),                          \tag{6.1}

then Note 1756 closes the entire `h=2` wedge with the desired quadratic
height.  The remaining statement is now:

> **Reduced first-leakage lemma.**  The consistent system (4.2), obtained
> from the first Taylor leakage of the two overlap columns, has a
> consecutive-node elimination satisfying (6.1).

This is strictly smaller than controlling `D^{-1}` and keeps the special
right-hand side visible.

## 7. Exact checker

`tools/check-first-schur-leakage-zero-node.py` constructs the exact Schur
chain, verifies `z_0=0`, checks that the last `m-3` rows of (4.2) recover
the solution, and records (5.1) through `m=7` at `b=3`.  It also verifies
the cardinal reproduction identity underlying Section 3 symbolically.

