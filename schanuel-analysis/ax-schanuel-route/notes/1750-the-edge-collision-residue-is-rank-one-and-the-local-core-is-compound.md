# Note 1750. The edge-collision residue is rank one and the local core is compound

## 1. Result and status

Keep the notation of Notes 1742 and 1746.  Thus

\[
 C=C_m(q,b),\qquad h_d=m-|d|\quad(d\ne0),
 \qquad h_0=m-1.                                      \tag{1.1}
\]

This note proves the desired quadratic local-height bound at the two edge
collisions

\[
 d=\pm(m-1),\qquad h_d=1.                              \tag{1.2}
\]

More precisely, their complete principal part is an explicit rank-one
matrix obtained from the two null vectors of `C(d)`.  No adjugate-height
estimate is used.  The same computation also gives an exterior-power
description of `H_d(0)` for every collision.  It turns the remaining
problem into the inversion of a concrete mixed compound matrix.

The compound description is a structural reduction, not yet a general
inverse formula.  In particular this note does **not** prove the local
inverse lemma of Note 1746 for `h_d>1`.

## 2. The two null vectors at an edge collision

Put

\[
 a_d=\begin{cases}m-1,&d=m-1,\\1,&d=-(m-1),\end{cases}
 \qquad v(a)=(1,a,\ldots,a^{m-1})^t.                   \tag{2.1}
\]

At `q=d`, the moving grid and the fixed grid have the unique common node
`a_d`.  The corresponding fixed Schur column vanishes after evaluation at
`u=b^d`.  Hence

\[
 r_d=v(a_d),\qquad C(d)r_d=0.                          \tag{2.2}
\]

On the other hand, summing the coefficient rows of the Schur determinant
with weights `1,b^d,...,b^{d(m-1)}` is exactly evaluation at `u=b^d`.
That determinant again has the vanishing common-node column, and therefore

\[
 \lambda_d=(1,b^d,\ldots,b^{d(m-1)})^t,
 \qquad \lambda_d^tC(d)=0.                            \tag{2.3}
\]

The exact Smith profile of Note 1742 is `0^(m-1),1`, so `C(d)` has rank
`m-1` and the determinant has a simple zero.  Consequently

\[
 \sigma_d=\lambda_d^tC'(d)r_d\ne0.                    \tag{2.4}
\]

The standard simple-pole identity now gives

\[
 \boxed{\mathop{\rm Res}_{q=d}C(q)^{-1}
   ={r_d\lambda_d^t\over\sigma_d}.}                  \tag{2.5}
\]

This is the whole local inverse jet required when `h_d=1`.

## 3. Quadratic height at the edge

The vectors in (2.2)--(2.3) have logarithmic height

\[
 O\bigl(m^2(h(b)+\log(m+1))\bigr).                    \tag{3.1}
\]

In fact the normalizing scalar has a closed product.  Put

\[
 \gamma_m=(m-2)!\prod_{j=1}^{m-2}j!.                  \tag{3.2}
\]

Then direct consecutive-grid elimination gives

\[
 \boxed{\begin{aligned}
 \sigma_{m-1}&=\gamma_m b^{\binom m2}(b-1)^{m(m-1)},\\
 \sigma_{-(m-1)}&=(-1)^m\gamma_m
 b^{-\binom m2}(b-1)^{m(m-1)}.
 \end{aligned}}                                       \tag{3.3}
\]

Here is a short algebraic proof.  In (2.4), replace `C'(d)` by the
derivative of the defining Schur determinant and use

\[
 L_h(x;q)=\prod_{\substack{0\le j\le m\\j\ne h}}
 {x-q-j\over h-j}.                                    \tag{3.4}
\]

At an edge, only the derivative of the unique zero column survives.
Substitution of (3.4), followed successively by the consecutive
finite-difference operation `f(x+1)-b f(x)` on the other fixed columns,
gives the recurrence

\[
 \sigma^+_m=(m-2)(m-2)!\,b^{m-1}(b-1)^{2(m-1)}
 \sigma^+_{m-1},\qquad \sigma^+_2=b(b-1)^2.           \tag{3.5}
\]

The factors in (3.5) are respectively the final integer Vandermonde
pivot, the cardinal denominators after cancellation, the extracted
geometric weights, and the two differences contributed at each of the
`m-1` elimination levels.  Iterating (3.5) is the first formula in
(3.3).  Reflection `x -> m-x`, `q -> -q`, `b -> b^(-1)` reverses the
fixed columns, giving the second formula and the sign `(-1)^m`.  Thus this
calculation is a finite-difference/Vandermonde factorization, not a bound
on a generic determinant.

Formula (3.3) immediately gives

\[
 h(\sigma_d),\ h(\sigma_d^{-1})
 =O\bigl(m^2(\log(m+1)+h(b))\bigr).                   \tag{3.6}
\]

Combining (2.5), (3.1), and (3.2) proves the confluent local inverse lemma
of Note 1746 at `d=\pm(m-1)`.  Hermite--CRT assembly therefore gives the
optimal quadratic numerator-height contribution of both edge collisions.

At `b=3`, the exact normalizing scalars for `m=2,3,4,5` are

\[
\begin{array}{c|rrrr}
m&2&3&4&5\\ \hline
\sigma_{-(m-1)}&4/3&-64/27&16384/729&-8388608/6561\\
\sigma_{m-1}&12&1728&11943936&4458050224128.
\end{array}                                            \tag{3.7}
\]

These values are checks, not ingredients of the proof.

## 4. Exterior description of the general initial matrix

Fix any collision `d` and split the fixed Schur columns into the overlap
set `I` and its complement `J`.  Write `R_d(a)=R(a;d)` and set

\[
 E_a=-b^d\partial_qR(a;d),\qquad F_a=-R_d(a),
 \qquad B_a=b^av(a)-b^dR_d(a).                         \tag{4.1}
\]

Taylor expansion of every column at `q=d+epsilon`, followed by
multilinearity of the determinant, gives the valuation-initial rows of
`H_d(0)`:

* if `0<=ell<=h_d`, the overlap columns contain exactly `ell` copies of
  `F` and `h_d-ell` copies of `E`, while every nonoverlap column is `B`;
* if `ell>=h_d`, all overlap columns are `F`, and exactly `ell-h_d`
  nonoverlap columns are `-R_d`, the remaining nonoverlap columns being
  `B`.

The phrase "exactly" means the alternating sum over all subsets of the
stated cardinality, with the original column order retained.  Hence each
row is an explicit mixed exterior product, or equivalently an entry of a
compound matrix.  This explains why the determinant valuation is the
triangular Smith sum while the inverse should admit much stronger
cancellation than a generic adjugate.

This formula is not by itself a Pascal, Krawtchouk, or finite-difference
factorization.  Establishing such a factorization remains the principal
open step for `1<h_d<m`.

## 5. The zero collision and the Loewner candidate

At `d=0`, cardinal differentiation gives the especially concrete vector

\[
 E_a=\sum_{j=0}^m l'_j(a)(b^j-b^a)v(j).                \tag{5.1}
\]

For `j\ne a`, its scalar kernel contains

\[
 {b^j-b^a\over j-a},                                  \tag{5.2}
\]

the barycentric Loewner matrix of the geometric sequence.  Since
`(b^j-b^a)/(b-1)` is a finite geometric sum after division by `j-a` in
the consecutive-grid barycentric weights, (5.1) is the natural place to
seek a Pascal/finite-difference LU decomposition.  Exact packets have not
yet identified a proved uniform LU formula.  In fact the most naive
stronger recursion is false: the two diagonal blocks of Note 1749 are not,
in general, obtainable from the corresponding smaller zero-collision
matrices by row/column permutations and diagonal scalings.  Already at
`(m,d,b)=(4,2,3)`, the cross-ratios of the two `2 by 2` blocks are
`209/207` and `3752/3753`, whereas that of the size-two zero-collision
block is `3/2` (or `2/3` after a permutation).  A useful recursion, if one
exists, must therefore allow a genuinely triangular Pascal/Loewner
transformation rather than only rescaling and reflection.

## 6. Exact data through m=8

For `b=3`, the maximum numerator/denominator bit length among entries of
`H_d(0)^(-1)`, maximized over all collisions, is

\[
\begin{array}{c|rrrrrrr}
m&2&3&4&5&6&7&8\\ \hline
\max_d h_{bits}&4&14&34&65&99&146&205.
\end{array}                                            \tag{6.1}
\]

For `m=8`, the values ordered by `d=-7,...,7` are

\[
205,188,173,163,155,145,134,123,121,110,104,110,123,140,159.
                                                               \tag{6.2}
\]

The data support quadratic growth and also show that the present gauge is
not symmetric under `d` to `-d`.  Finite data do not prove the general
height lemma.

## 7. Exact checker

`tools/check-edge-collision-rank-one-residue.py` verifies at `b=3`, for
`2<=m<=5`, both null-vector identities, rank `m-1`, nonvanishing of
`sigma_d`, and equality of (2.5) with the adjugate/determinant-derivative
residue.  The local-inverse data through `m=8` were computed by the exact
interpolation and residual construction of
`tools/check-clean-star-inverse-pole-compression.py`.
