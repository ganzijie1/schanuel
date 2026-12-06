# Note 2060. Normalized Catalan smoothing preserves the digit staircase but forces a (p^2) scale

## 1. Result

Note 2059 produced (p) independent derangement digit directions, but
the actual Catalan (P)-rows contain both a Chebyshev transform and the
factor ((1-t)^h).  The latter looks, before normalization, like a block
finite difference and appears to kill directions.  That appearance is
false because every smoothed row already has a large forced factorial
factor.

Put

\[
 G_h(n)=\sum_{\ell=0}^h{h\choose\ell}D_{n+\ell},
 \qquad Q_h(n)={G_h(n)\over h!}.                       \tag{1.1}
\]

Then (Q_h(n)) is integral and

\[
 \sum_{n\ge0}Q_h(n){z^n\over n!}
 ={e^{-z}\over(1-z)^{h+1}}.                           \tag{1.2}
\]

For (h=Hp), define the normalized block-leading vectors

\[
 \mu_{k,r}={1\over k!}{\Delta_m^k((-1)^mQ_{Hp}(mp+r))|_{m=0}
                   \over p^k}\pmod p,qquad 0\le k<p. \tag{1.3}
\]

If (lambda_k) are the derangement vectors of Note 2059, then

\[
 \boxed{\mu_k=\sum_{j=0}^k
 {H+k-j-1\choose H-1}\lambda_j.}                     \tag{1.4}
\]

The change of basis is lower triangular with diagonal one.  Thus Catalan
smoothing, after removal of its *proved* factorial content, preserves all
(p) digit directions.

This identifies the correct scale.  At the old prime scale (N=p), all
moment indices are only (O(p)), so only (O(1)) block quotients
(m=\lfloor n/p\rfloor) occur and Note 2059 cannot supply proportional
rank.  At (N=p^2), the moment range is (O(p^2)), all (p) quotient
levels occur, and the complete core contains (O(p)) samples in each of
(p) residue classes.  In addition, (h=2p^2=(2p)p), and Lucas gives

\[
 {2p+s-1\choose2p-1}\equiv0\pmod p
 \quad(1\le s<p),                                    \tag{1.5}
\]

so (1.4) is the identity matrix on the first (p) levels.

The next finite-place target is therefore a two-digit base-(p)
beta/Pascal Frobenius decomposition at (N=p^2).  This note does not prove
that decomposition or irrationality.

## 2. Why the apparent second difference is misleading

At the old parameters (h=2p), freshman's dream gives

\[
 (1-t)^{2p}\equiv(1-t^p)^2\pmod p.                   \tag{2.1}
\]

If one applies (2.1) directly to raw derangement blocks, it looks like
(Delta_m^2), killing the constant and linear block profiles.  But

\[
 v_p((2p)!)=2,
\]

and (G_{2p}(n)) is divisible by ((2p)!) for every (n).  Reducing the
raw row modulo (p) therefore examines two digits *below its first
nonzero associated-graded piece*.

The normalized identity

\[
 Q_h(n)=\sum_{\ell=0}^n{n\choose\ell}D_{n-\ell}(h)_\ell \tag{2.2}
\]

follows by multiplying exponential generating functions.  In particular,
(Q_{Hp}(n)\equiv D_n\pmod p).  Extracting the highest block-degree term
from (2.2), or equivalently using

\[
 (1-z)^{-Hp}\equiv(1-z^p)^{-H}\pmod p,               \tag{2.3}
\]

gives (1.4).  The coefficient of (lambda_j) is the coefficient of
(x^{k-j}) in ((1-x)^{-H}), namely
({H+k-j-1\choose H-1}).

For the original (h=2p), this specializes to

\[
 \mu_k=\sum_{j=0}^k(k-j+1)\lambda_j.                 \tag{2.4}
\]

Hence all exterior compounds are changed by a unit, not annihilated.

## 3. The Chebyshev core is also a unit at odd primes

Write

\[
 R_d=(1-t)^ht^{C-1-d}.
\]

On the complete reflected core,

\[
 P_d=R_d+\sum_{e<d}c_{d,e}R_e
\]

has diagonal (1,1,2,2^2,\ldots), while the corresponding (D)-channel
has diagonal (1,2,2^2,\ldots).  For odd (p), both triangular changes
are invertible on every exterior power.  Therefore the common-mask core
has two successive unit changes:

\[
 \text{derangement digits}
 \longrightarrow Q_h\text{ digits}
 \longrightarrow \text{Chebyshev core rows}.         \tag{3.1}
\]

This statement requires the *complete consecutive core flag*.  A sparse
selection (d=d_0+mp) is not invariant under the terms (d-2j) in the
(T_d,U_{d-1}) expansions.  One must triangularize the complete core
first and group residues only afterwards.

## 4. Why (N=p) is too short and (N=p^2) is natural

At the Catalan ratios

\[
 n=48N,\quad g=4N,\quad C=63N,\quad h=2N,\quad L=59N,
\]

every moment index is (O(N)).  The rank-(R) construction of Note 2059
uses block rows (m=0,\ldots,R-1), hence moment indices of size (pR).
Taking (N=p) permits only (R=O(1)).  An invertible Chebyshev transform
cannot create missing moment indices.

For (N=p^2), the complete core (0\le d\le4p^2) can first be
triangularized and then grouped by (d\bmod p).  Every residue class has
about (4p) quotient samples, enough for the (p)-level staircase, and
there are (p) residue classes.  Thus the dimensions are now compatible
with a rank of order (p^2).

This is only a dimensionally and locally compatible embedding.  To prove
nonvanishing of the full determinant one still needs a two-digit analogue
of Notes 2057--2058 showing that the beta/Pascal compound respects these
residue blocks and has an invertible outer coupling.

## 5. Moving-tail masks do not commute with Chebyshev rows

The common core mask of Note 2051 is compatible with (3.1).  Its freely
row-dependent moving tail is not.  The smallest exact example is

\[
 U_2(t^{-1})=4t^{-2}-1,
\]

so the (d=3) monomialized row is (4R_3-R_1).  A row-dependent feature
mask gives

\[
 \epsilon_{3,m}(4R_3-R_1),
\]

whereas applying the Chebyshev transform to separately masked monomial
rows gives

\[
 4\epsilon_{3,m}R_3-\epsilon_{1,m}R_1.               \tag{5.1}
\]

Their difference is

\[
 (\epsilon_{1,m}-\epsilon_{3,m})R_1.                 \tag{5.2}
\]

It is nonzero whenever two moving cutoffs disagree.  Consequently the
digit-rank proof should first be built on the common-mask core, with the
moving tail added later through a Schur complement or another controlled
coupling.  It cannot simply be spread over the tail while retaining the
old triangular argument.

## 6. Exact remaining gates

The route has now passed the raw digit-growth and normalized Chebyshev
compatibility tests.  The next theorem must establish, at (N=p^2):

1. a two-digit base-(p) formula for the beta/Pascal columns;
2. an invertible compound coupling the (p) residue classes and their
   (p) quotient levels;
3. a core/tail Schur complement compatible with the moving phase;
4. the corresponding paired content and negative real-energy ledger.

Items 1--2 are the immediate finite algebra problem.  Items 3--4 remain
the analytic/arithmetic completion problem.
