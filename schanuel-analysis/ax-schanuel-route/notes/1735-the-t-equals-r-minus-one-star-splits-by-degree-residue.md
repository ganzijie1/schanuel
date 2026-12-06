# Note 1735. The `T=r-1` adjacent star splits by degree residue

## 1. The square boundary family

Put

\[
 p=T=r-1,qquad q=\Theta^p.
\]

Take the low base columns at layer zero with indices `0,...,p-1`, and take
all `p+1` columns in the top layer `j=p` as the fixed high set.  Keep low
columns `1,...,p-1` fixed.  The moving column is either the base column
`(0,0)` or one of the `p^2` columns outside the base.  Thus there are
exactly `p^2+1`, the dimension of the residual coefficient space.

This note gives an exact block factorization of the corresponding
coefficient-rank problem.  It does not yet prove that the resulting blocks
are nonsingular for every `p`.

## 2. One bivariate polynomial controls all moving columns

Write

\[
 v(z)=(1,z,\ldots,z^{p-1})^t,qquad h_k=k+\alpha p
 \quad(0\le k\le p).
\]

For a vector-valued polynomial, let

\[
 R(z)=\sum_{k=0}^p\ell_k(z)b^k v(h_k),                    \tag{2.1}
\]

where `ell_k` are the Lagrange cardinal polynomials on the high nodes
`h_0,...,h_p`.  The Schur column of a layer-zero fixed low node `a` is

\[
 s_a(q)=b^a v(a)-qR(a).                                   \tag{2.2}
\]

Define

\[
 W(z,q)=\det\bigl(v(z),s_1(q),\ldots,s_{p-1}(q)\bigr).    \tag{2.3}
\]

It has degree at most `p-1` in each of `z` and `q`.  If

\[
 \mathcal I_bW(z,q)=\sum_{k=0}^p\ell_k(z)b^kW(h_k,q),     \tag{2.4}
\]

then multilinearity and the fixed-high-side reduction of Note 1728 give
the normalized moving-column residual

\[
 \boxed{
 g_{i,j}(\Theta)=
 b^i\Theta^jW(i+\alpha j,q)
 -q\mathcal I_bW(i+\alpha j,q).}                          \tag{2.5}
\]

The omitted factor is the same nonzero high Vandermonde for every chart,
so it has no effect on coefficient rank.

## 3. Exact residue-class block elimination

For fixed `j` with `1<=j<=p-1`, the outside columns are `(i,j)`,
`0<=i<=p`.  In (2.5):

* the first term has degrees congruent to `j mod p` and supplies `p`
  coefficient rows;
* the second term has degrees congruent to zero modulo `p`.

Let

\[
 A_j=\bigl([q^k],b^iW(i+\alpha j,q)\bigr)_
 {0\le k<p,\ 0\le i\le p}.                               \tag{3.1}
\]

If `rank A_j=p`, choose a nonzero right-kernel vector `kappa^(j)`.  The
corresponding column combination

\[
 K_j(q)=\sum_{i=0}^p\kappa_i^{(j)}g_{i,j}(\Theta)          \tag{3.2}
\]

has no degrees congruent to `j`; it belongs to `q K[q]` and hence entirely
to the zero-residue block.

After retaining any `p` pivot columns from each `j` group and replacing its
last column by (3.2), the complete coefficient matrix is block triangular.
Its diagonal blocks are

1. the `p-1` matrices obtained from the full-row-rank `A_j`;
2. one `(p+1)`-row zero-residue block formed by

   \[
   g_{0,0},\quad g_{p,0},\quad K_1,\ldots,K_{p-1}.         \tag{3.3}
   \]

Therefore the original `p^2+1` coefficient matrix is nonsingular if and
only if all `A_j` have rank `p` and the `p+1` polynomials in (3.3) span
`K[q]_{<=p}`.

This is an exact equivalence, not merely a sufficient rank test.

## 4. A further common reduction for the side blocks

Expand

\[
 W(z,q)=\sum_{k=0}^{p-1}W_k(z)q^k.                        \tag{4.1}
\]

Every `W_k` has degree at most `p-1`.  If

\[
 \det([z^a]W_k(z))_{0\le a,k<p}\ne0,                     \tag{4.2}
\]

then the `W_k` form a basis of `K[z]_{<=p-1}`.  Evaluation at any `p+1`
distinct points has rank `p`, so every side block `A_j` automatically has
rank `p`.  Moreover its kernel is, up to scale,

\[
 \kappa_i^{(j)}=b^{-i}(-1)^i{p\choose i},                 \tag{4.3}
\]

because the points `i+alpha j` are consecutive and the `p`-th finite
difference annihilates every polynomial of degree below `p`.

Thus the whole square-boundary theorem has been reduced to two explicit
determinants:

* the bivariate coefficient determinant (4.2);
* after using (4.3), the `(p+1)`-dimensional zero-residue determinant (3.3).

The first controls all `p-1` side blocks simultaneously.  The second is
where the powers of `b-1` seen in Note 1728 must occur.

## 5. What is and is not proved

Formula (2.5), the residue-class elimination, and the equivalence in
Section 3 are proved for every `p`.  Exact calculations at `p=1,2,3`
verify both reduced rank conditions at `(alpha,b)=(2/7,3)`; for `p=2` the
complete determinant is the factorization of Note 1728.

What remains is to factor (4.2) and (3.3) uniformly.  Positivity or a
confluent-Vandermonde formula for these two much smaller determinants would
prove full adjacent-star rank throughout the `T=r-1` family.  An inverse-
height theorem and extension to the economic window `T` of order `r^2`
would still be separate tasks.

No Schanuel consequence is claimed.

## 6. Exact checker

`tools/check-t-rminus1-residue-blocks.py` constructs `R`, `W`, and every
moving residual from (2.5), checks it against the direct Schur determinant,
verifies the side kernels and the zero-residue block, and confirms the
rank equivalence exactly for `p=1,2,3` at `(alpha,b)=(2/7,3)`.
