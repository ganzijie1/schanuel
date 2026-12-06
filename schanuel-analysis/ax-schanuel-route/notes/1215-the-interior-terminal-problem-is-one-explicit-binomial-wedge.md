# The interior terminal problem is one explicit binomial wedge

The canonical high-tail sector of Note 1214 allows the entire terminal
lowering calculation to be written without an arbitrary quotient basis.

Put

\[
 D=2s+1,\qquad K=s(s+1),\qquad
 \alpha_0=-(s-2)(s+1),\qquad T=4s+2.                 \tag{1}
\]

## 1. Canonical wedge entries

Use sector and row coordinates

\[
 \alpha=\alpha_0+r,qquad d=T+t,qquad0\le t\le r.  \tag{2}
\]

For an interior spine column of type `a` at source `u`, set

\[
                         n=\alpha+u-a.                \tag{3}
\]

After clearing the common denominator, its level-`n` polynomial is

\[
 {1\over n!}z^{2n+a}(1+z)^{D-a}.                     \tag{4}
\]

Therefore its exact entry on (2) is

\[
 \boxed{
 E_{r,t}(u,a)=
 {1\over n!}{D-a\choose T+t-2n-a},}                 \tag{5}
\]

with the usual convention that the binomial coefficient is zero outside
`0<=k<=D-a`.  Formula (5) is the actual slope-Popov quotient entry because
the rows (2) lie above the entire `v=0` degree range.

## 2. Current and lowered columns

Fix

\[
 0\le\ell\le s-3,qquad0\le p<s-2-\ell.             \tag{6}
\]

For the even spine coordinate, take

\[
 (u_c,a_c)=(K,2\ell+2+2p),
 \qquad
 (u_o,a_o)=(K-\ell-1,2p).                           \tag{7}
\]

In the wedge row `(r,t)`, their Hermite levels are

\[
 n_c=2s-2\ell-2p+r,
 \qquad
 n_o=2s+1-\ell-2p+r.                                 \tag{8}
\]

Most importantly, both binomial coefficients in (5) have the same lower
index

\[
 k=2\ell+2p-2r+t.                                    \tag{9}
\]

Thus

\[
 {E_{r,t}(u_c,a_c)\over E_{r,t}(u_o,a_o)}
 ={n_o!\over n_c!}
  {{2s-2\ell-2p-1\choose k}
   \over{2s+1-2p\choose k}}                           \tag{10}
\]

whenever the denominator is nonzero.  The odd coordinate pair is obtained
by replacing both `a_c,a_o` by `a_c+1,a_o+1`; it has the same triangular
diagonal after the index shift.

## 3. Finite binomial inversion

Equations (5)--(10) show that the terminal relation is a finite elimination
inside the triangular array

\[
                         0\le t\le r.                 \tag{11}
\]

There are only three elementary factors:

1. diagonal factorial weights `1/n!`;
2. the Pascal coefficients in (5);
3. the inverse negative-binomial Toeplitz coefficients
   of `(1+z)^(-(2s+2))`.

The computations of Note 1214 say that eliminating increasing `(r,t)` and
increasing spine pairs gives the paired diagonal

\[
 (2s+1)(-1)^\ell(2s+2)^{\overline\ell}
 {p+\ell+1\choose\ell+1},                            \tag{12}
\]

the formula of Note 1214.  Note 1216 proves that this candidate is exactly
a finite Leibniz--Hasse/Toeplitz coefficient.  Therefore the remaining
all-order proof is a
finite binomial-inversion identity in the explicit array (5), rather than a
claim about an unspecified Schur complement.

## 4. What remains to formalize

Write Gaussian elimination on (5) as the product of:

\[
 \operatorname{diag}(n!^{-1}),\qquad
 T_{(1+z)^{2s+2}},\qquad
 T_{(1+z)^{-(2s+2)}},                                \tag{13}
\]

and the repeated-summation matrix whose entries are
`binom(p+ell+1,ell+1)`.  The first and third Toeplitz matrices cancel
exactly; their Hasse-scaled diagonal is (12).  This will prove simultaneously
the zero support, the paired triangularity, and the nonzero diagonal needed
for the interior Smith theorem.
