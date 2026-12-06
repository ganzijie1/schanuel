# Note 2059. The derangement digit staircase gains exactly one residue direction per level

## 1. Result

Notes 2054--2058 used only the first three (p)-adic digits of the
derangement moments.  The apparent growth is not a low-order accident.
For every odd prime (p), put

\[
 F_r(m)=(-1)^mD_{mp+r},\qquad 0\le r<p,
\]

where (D_n=!n).  Then for every (d\ge1) there are integer polynomials
(P_{j,r}(X)), independent of (d), such that

\[
 F_r(m)\equiv\sum_{j=0}^{d-1}p^jP_{j,r}(m)\pmod {p^d},
 \qquad \deg P_{j,r}\le j.                         \tag{1.1}
\]

If

\[
 \lambda_{j,r}=[X^j]P_{j,r}(X),
 \qquad \lambda_j=(\lambda_{j,0},\ldots,\lambda_{j,p-1}),
\]

then

\[
 \lambda_0,\lambda_1,\ldots,\lambda_{p-1}
\]

is a basis of \(\mathbf F_p^p\).  Thus the derangement subsystem gains
exactly one new residue direction at every digit level before saturating
at dimension (p).  At the next level it already satisfies

\[
 \lambda_p=\lambda_{p-1}-\lambda_0.                \tag{1.2}
\]

For every (R\le p), one can select (R) residues so that the raw
(R\times R) block with rows (m=0,\ldots,R-1) has determinant of exact
valuation

\[
 v_p(\det)=0+1+\cdots+(R-1)={R(R-1)\over2}.         \tag{1.3}
\]

This closes the *algebraic rank-growth* question left by Note 2058.  It
does not close the irrationality proof: the selected growing block still
has to pass through the actual Chebyshev row transform, and its archimedean
energy and complete content must be controlled simultaneously.

## 2. Exact digit recursion

The derangement recurrence gives the exact block identities

\[
 F_0(m)=1-mpF_{p-1}(m-1),                            \tag{2.1}
\]

and, for (1\le r<p),

\[
 F_r(m)=(mp+r)F_{r-1}(m)+(-1)^r.                    \tag{2.2}
\]

Comparing powers of (p) defines the polynomials recursively:

\[
 P_{0,r}=D_r,
\]

\[
 P_{j,0}(X)=-X P_{j-1,p-1}(X-1)\quad(j\ge1),        \tag{2.3}
\]

\[
 P_{j,r}(X)=rP_{j,r-1}(X)+XP_{j-1,r-1}(X)
 \quad(r\ge1,j\ge1).                               \tag{2.4}
\]

The constant digit also obeys
(P_{0,0}=1) and
(P_{0,r}=rP_{0,r-1}+(-1)^r=D_r).
Equations (2.3)--(2.4) prove both (1.1) and the degree bound by induction.

## 3. The cyclic residue operator

Taking highest coefficients in (2.3)--(2.4) gives

\[
 \lambda_{j,0}=-\lambda_{j-1,p-1},\qquad
 \lambda_{j,r}=r\lambda_{j,r-1}+\lambda_{j-1,r-1}. \tag{3.1}
\]

Define (T:\mathbf F_p^p\to\mathbf F_p^p) by

\[
 (Tu)_0=-u_{p-1},\qquad
 (Tu)_r=r(Tu)_{r-1}+u_{r-1}.                         \tag{3.2}
\]

Then (lambda_j=T^j\lambda_0).  Its inverse is especially simple:

\[
 (Sv)_k=v_{k+1}-(k+1)v_k\quad(k<p-1),\qquad
 (Sv)_{p-1}=-v_0.                                   \tag{3.3}
\]

To prove cyclicity without guessing a determinant, let

\[
 \Phi(f)_k=(-1)^kf(k),\qquad
 Lf(x)=-f(x+1)-(x+1)f(x).
\]

The derangement recurrence gives

\[
 S\lambda_0=\Phi(-1),\qquad S\Phi(f)=\Phi(Lf).     \tag{3.4}
\]

If (f) has degree (j<p) and nonzero leading coefficient, then (Lf)
has degree exactly (j+1).  Consequently
(-1,L(-1),\ldots,L^{p-1}(-1)) have distinct degrees below (p), and
their evaluation vectors on (mathbf F_p) are independent.  Applying a
common power of (S) now proves that
(lambda_0,\ldots,\lambda_{p-1}) are independent.

A direct determinant calculation from (3.3) gives

\[
 \chi_S(x)=x^p-x+1.                                 \tag{3.5}
\]

Hence (T^p-T^{p-1}+I=0), which proves (1.2) and shows that no further
residue dimension is available after level (p-1).

## 4. Exact determinant valuation by finite differences

Let (Delta) denote the forward difference in (m).  From (1.1), for
(0\le k<p),

\[
 {\Delta^kF_r(0)\over p^k}\equiv k!\lambda_{k,r}\pmod p. \tag{4.1}
\]

Choose (R) residue columns on which
(lambda_0,\ldots,\lambda_{R-1}) have a nonzero minor.  Replacing the
rows (F_r(0),\ldots,F_r(R-1)) by their successive forward differences
is unimodular.  The (k)-th new row is divisible by (p^k), and after
division its reduction is (k!\lambda_k).  Since (R\le p), all these
factorials are units.  The normalized determinant is therefore a unit,
which proves the exact valuation (1.3), not merely a lower bound.

For rank (R=\Theta(p)), this construction has digit depth
(d=\Theta(p)), largest moment index (Theta(p^2)), and requires
(p^{\Theta(p)}) entry precision after structured finite-difference
normalization.  Direct unnormalized determinant computation instead
sees total precision (p^{\Theta(p^2)}).

## 5. What the factorial channel changes

For (0\le r<p),

\[
 v_p((mp+r)!)\ge m.                                 \tag{5.1}
\]

Thus modulo (p^d) the factorial part of the mixed moment is supported
only on (m<d).  If also (m<p), Legendre's formula and Wilson's theorem
give the sharper identity

\[
 v_p((mp+r)!)=m,qquad
 {(mp+r)!\over p^m}\equiv(-1)^m m!r!\pmod p.        \tag{5.2}
\]

Every surviving exceptional block therefore carries the same residue
feature (r!).  It can add at most one direction to the derangement
staircase.  This explains why depth three produced the four features in
Note 2056.  For the full mixed packet, rank (R) needs at least (R-1)
digit levels rather than the derangement-only exact count (R); either
way, proportional rank forces proportional digit depth.

## 6. Consequence for the Catalan route

The four-dimensional theorem of Note 2058 is no longer the finite-place
endpoint.  There are explicit growing nonzero minors, with completely
known (p)-adic cost, up to rank (p).  The next decisive calculation is
therefore not another fixed-order congruence.  It is to apply the actual
Chebyshev/Pascal row transform to these finite-difference blocks and ask
whether a proportional-rank choice can simultaneously satisfy:

1. beta-window finite-place noncancellation;
2. negative moving-tail archimedean energy;
3. a paired core-plus-tail content lower bound large enough to pay the
   valuation (1.3).

Until those three ledgers are merged, this remains a rigorous structural
advance toward, not a proof of, the irrationality of (e+\pi).
