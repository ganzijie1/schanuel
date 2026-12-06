# The rational Padé projection is an explicit high-tail window

The tensor formula of Note 1208 leaves a rational `z`-projection.  For the
two-level base this projection can be described completely by three
elementary polynomial spaces.

Assume `s>=2` and put `D=2s+1`.

## 1. The three polynomial spaces

After multiplication by the common denominator `(1+z)^D`, the complete
active `v=0` chart spans

\[
 \boxed{V_0=z^2\mathbb Q[z]_{\le4s-1}.}              \tag{1}
\]

Indeed every active column vanishes to order at least two, has degree at
most `4s+1`, and there are `4s` columns.  The saturated Popov theorem of
Note 1137 gives rank `4s` at `A=4s+1`; hence containment in the right side
of (1), which also has dimension `4s`, is equality.

The full `v=1` chart has natural denominator exponent `2s-1`.  Its complete
chart polynomials span all polynomials of degree at most `4s-3`; passing to
the common denominator `D` adds `(1+z)^2`.  Therefore

\[
 \boxed{V_{1,\mathrm{full}}
 =(1+z)^2\mathbb Q[z]_{\le4s-3}.}                    \tag{2}
\]

The interior spine consists of `a=0,...,2s-3`.  Factoring its common lowest
power of `1+z` and using the Bernstein basis gives

\[
 \boxed{V_{1,\mathrm{int}}
 =(1+z)^4\mathbb Q[z]_{\le2s-3}.}                    \tag{3}
\]

The inclusion in (3) into (2) is immediate.

## 2. Quotient by the rational base

Let

\[
                         T=4s+2,
 \qquad W_j=\{T,T+1,\ldots,T+j-1\}.                  \tag{4}
\]

Truncate polynomial coefficients through degree `A=T+j-1`.  Equation (1)
kills exactly degrees `2,...,4s+1`; every `v=1` level considered below begins
in degree at least two.  Hence the quotient by `V_0` is exactly restriction
to the high window `W_j`.

At Hermite level `n>=1`, equations (2)--(3) become

\[
 z^{2n}(1+z)^2\mathbb Q[z]_{\le4s-3},
 \qquad
 z^{2n}(1+z)^4\mathbb Q[z]_{\le2s-3}.                \tag{5}
\]

Their total degree supports are the integer intervals

\[
 I_F(n)=[2n,,2n+4s-1],
 \qquad
 I_I(n)=[2n,,2n+2s+1].                              \tag{6}
\]

Put

\[
 h_F=|W_j\cap I_F(n)|,
 \qquad h_I=|W_j\cap I_I(n)|.                        \tag{7}
\]

## 3. Exact local quotient-rank theorem

The contribution of the missing `v=1` chart at level `n`, modulo `V_0` and
the interior spine, has rank

\[
 \boxed{
 \rho_s(j,n)=min(4s-2,h_F)-\min(2s-2,h_I).}          \tag{8}
\]

### Proof

For `k>=0`, multiplication by `(1+z)^k` from polynomials of degree at most
`M` has a banded Pascal matrix.  Restriction to any consecutive coefficient
rows meeting its support has rank

\[
                         \min(M+1,h),                 \tag{9}
\]

where `h` is the number of selected support rows.  A maximal minor is
obtained from consecutive input coefficients at the left or right boundary;
it is triangular with diagonal one.  Applying (9) to the two spaces in (5)
gives the two terms of (8).  The interior space is a subspace of the full
space, so quotient dimension is their rank difference.  `QED`

In the common range `2n<=T` this simplifies to

\[
 \rho_s(j,n)=min(j,4s-2,2n-2)
 -\min(j,2s-2,\max(0,2n-2s)).                         \tag{10}
\]

## 4. Channel interpretation

Increasing `j` one step at a time exposes one new high `z` coefficient.
The jump of (8) is either zero or one.  Thus the rational quotient splits
into explicit one-dimensional high-tail channels.  Along each such channel,
the remaining source/Hermite coefficients are exactly the
reciprocal-factorial kernel `1/(alpha+lambda)!` of Note 1208.

Consequently the full attachment matrix is reduced, up to the unit Pascal
minors used in (9), to a disjoint collection of reciprocal-factorial Ferrers
matrices.  Note 1106 proves every one of their maximal minors nonzero with
the column-sorting sign.

What remains is bookkeeping rather than a new determinant: enumerate the
finite `(alpha,lambda,j)` channel intervals from the source and target
cutoffs, and verify that their column lengths are the tail-cut/balanced
lengths of Notes 1205 and 1201.
