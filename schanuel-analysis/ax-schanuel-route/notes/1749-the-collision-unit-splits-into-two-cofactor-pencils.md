# Note 1749. The collision unit splits into two cofactor pencils

## 1. Scope

This note makes the residual matrix `H_d(epsilon)` of Notes 1745--1746
explicit and proves a new block factorization of its constant term.  For
`d>=0`, `H_d(0)` is reduced to two cofactor-pencil (equivalently,
observability/Krylov) matrices of sizes `h_d` and `m-h_d`.  The negative
collisions follow by reflection.

The factorization explains the triangular wedge in Note 1745 and isolates
the remaining arithmetic problem much more sharply.  It does **not** yet
prove the required quadratic coefficient-height bound for the inverses of
the two observability blocks.  Nor does it prove that the higher jet
convolution has quadratic height.  Both missing statements are displayed
exactly below; no generic adjugate is hidden in the formulation.

## 2. Exact definition of the collision unit

Write

\[
 v(x)=(1,x,\ldots,x^{m-1})^T,
 \qquad
 R_q(z)=\sum_{r=0}^m L_{q+r}(z)b^r v(q+r),              \tag{2.1}
\]

where `L_(q+r)` is the cardinal polynomial on
`q,q+1,...,q+m`.  The fixed columns are

\[
 W_a(q,u)=b^av(a)-uR_q(a),\qquad1\le a<m,              \tag{2.2}
\]

and

\[
 A(z,u;q)=\det(W_1(q,u),\ldots,W_{m-1}(q,u),v(z)).     \tag{2.3}
\]

Its `u`-coefficient rows form `C_m(q,b)`.  Fix a collision `d`, set
`u_0=b^d`, `epsilon=q-d`, and

\[
 h=h_d=\begin{cases}m-1,&d=0,\\m-|d|,&d\ne0.\end{cases}
\]

For `0<=ell<m`, define the row-polynomial

\[
 \mathcal H_{d,\ell}(z;\epsilon)=
 \epsilon^{-\max(h-\ell,0)}
 \left.\partial_u^\ell A(z,u;d+\epsilon)\right|_{u=u_0}. \tag{2.4}
\]

The collision divisibility theorem says that (2.4) is a polynomial in
`epsilon`.  The matrix `H_d(epsilon)` is defined by

\[
 (H_d(\epsilon))_{\ell r}=[z^r]\mathcal H_{d,\ell}(z;\epsilon).
                                                                    \tag{2.5}
\]

This removes any ambiguity about row transformations or normalization.
It is exactly the unit in

\[
 T_dC_m(d+\epsilon,b)=
 \operatorname {diag}(\epsilon^h,\epsilon^{h-1},\ldots,
 \epsilon,1,\ldots,1)H_d(\epsilon).                   \tag{2.6}
\]

## 3. Valuation-initial wedge formula for `d>=0`

Let

\[
 I=\{a:1\le a<m,\ a\ge\max(1,d)\},\qquad
 J=\{1,\ldots,m-1\}\setminus I.                       \tag{3.1}
\]

Then `|I|=h` and `|J|=m-h-1`.  For `a in I`, cardinal interpolation gives
`R_d(a)=b^(a-d)v(a)`.  Put

\[
 F_a=-R_d(a),\qquad E_a=-u_0\partial_qR_q(a)|_{q=d},
 \qquad B_a=b^av(a)-u_0R_d(a).                         \tag{3.2}
\]

Thus

\[
 W_a(d+\epsilon,u_0+\epsilon t)
 =\epsilon(E_a+tF_a)+O(\epsilon^2),\quad a\in I,       \tag{3.3}
\]

whereas `W_a(d,u_0)=B_a` for `a in J`.

Keep all columns in their original order.  Define

\[
 P_-(t,z)=\det(X_1(t),\ldots,X_{m-1}(t),v(z)),
\quad
 X_a(t)=\begin{cases}E_a+tF_a,&a\in I,\\B_a,&a\in J,
 \end{cases}                                           \tag{3.4}
\]

and

\[
 P_+(t,z)=\det(Y_1(t),\ldots,Y_{m-1}(t),v(z)),
\quad
 Y_a(t)=\begin{cases}F_a,&a\in I,\\B_a+tF_a,&a\in J.
 \end{cases}                                           \tag{3.5}
\]

Multilinearity, with no limiting argument, gives

\[
 \boxed{
 \mathcal H_{d,\ell}(z;0)=
 \begin{cases}
  \ell![t^\ell]P_-(t,z),&0\le\ell<h,\\
  \ell![t^{\ell-h}]P_+(t,z),&h\le\ell<m.
 \end{cases}}                                          \tag{3.6}
\]

For `ell<h`, using a `u` derivative in a nonoverlap column would raise
the total `(epsilon,u-u_0)` degree above `h`, so it cannot occur in (2.4).
For `ell>=h`, setting `epsilon=0` forces every overlap column to be an
`F` column, and the remaining `ell-h` derivatives occur in `J`.  This is
why there are two pencils rather than one uniform pencil.

## 4. The exact block triangular factorization

Let `V_m=(v(0),v(1),...,v(m-1))`, and let `Pi_d` reorder its columns as

\[
 I\quad\hbox{followed by}\quad K=\{0,\ldots,m-1\}\setminus I. \tag{4.1}
\]

The cardinal relation in the overlap is

\[
 F_a=-b^{a-d}v(a),\qquad a\in I.                       \tag{4.2}
\]

If `ell>=h` and `z=a in I`, every term of (3.5) contains both the fixed
column `F_a` and the last column `v(a)`, so its determinant vanishes.
Consequently

\[
 \boxed{
 H_d(0)V_m\Pi_d=
 \begin{pmatrix}A_d&C_d\\0&D_d\end{pmatrix}.}         \tag{4.3}
\]

Here `A_d` is `h by h`, and `D_d` is `(m-h) by (m-h)`.  Since `H_d(0)`
and `V_m` are invertible, both diagonal blocks are invertible.  Therefore

\[
 \boxed{
 H_d(0)^{-1}=V_m\Pi_d
 \begin{pmatrix}
 A_d^{-1}&-A_d^{-1}C_dD_d^{-1}\\0&D_d^{-1}
 \end{pmatrix}.}                                      \tag{4.4}
\]

The inverse of `V_m` is the consecutive-node cardinal basis and has
logarithmic height `O(m log(m+1))`.  Thus the constant inverse problem is
now exactly the problem of bounding `A_d^{-1}`, `D_d^{-1}`, and the one
displayed product.  The full `m by m` adjugate is no longer needed.

## 5. Cofactor-pencil / observability form of the diagonal blocks

The preceding blocks have a standard linear-algebra interpretation.
For `A_d`, quotient the ambient `m`-space by the span of the `B_a` with
`a in J`.  This quotient has dimension `h+1`.  Write bars for quotient
classes and choose the ordered basis

\[
 (\bar F_a)_{a\in I},g.
\]

There are an `h by h` matrix `X_d` and a row `eta_d` such that

\[
 \bar E_a=\sum_{c\in I}(X_d)_{ca}\bar F_c
             +(\eta_d)_a g.                            \tag{5.1}
\]

Using (4.2), expansion along the last column gives, up to explicit column
signs and powers `b^(d-a)`,

\[
 (A_d)_{\ell a}
 =\ell![t^\ell]
 \bigl(\eta_d\operatorname {adj}(X_d+tI_h)\bigr)_a.
                                                                    \tag{5.2}
\]

Thus `A_d` is the coefficient/observability matrix of the pair
`(eta_d,X_d)`.  Equivalently its rows are linear combinations of

\[
 \eta_d,\eta_dX_d,\ldots,\eta_dX_d^{h-1}               \tag{5.3}
\]

through the signed elementary symmetric functions of `X_d`.

Likewise, quotient by the span of the overlap vectors `F_a`, `a in I`.
The images of the `B_a+tF_a`, `a in J`, form a pencil in dimension
`m-h`; adjoining the image of `v(k)`, `k in K`, gives `D_d`.  Hence
`D_d` is the corresponding cofactor/observability matrix for a pencil of
size `m-h`.

Equations (5.2)--(5.3) are the promised exterior/Pascal transition
factorization.  To finish the constant-term height theorem, it is enough
to prove that these two particular observability matrices, after their
obvious factorial and powers-of-`b` diagonals are removed, have inverse
`l1` norm

\[
 \exp O(m^2(\log(m+1)+h(b))).                           \tag{5.4}
\]

The present argument proves their invertibility but not (5.4).  Treating
`X_d` as a generic matrix loses a cubic factor.  The remaining constant
problem is therefore to exhibit the consecutive-grid Cauchy/Pascal form
of `X_d` and of the analogous nonoverlap pencil.

## 6. Reflection reduces negative collisions to nonnegative ones

The change `x -> m-x`, `q -> -q`, `b -> b^(-1)` sends the high grid
`q,...,q+m` to the same grid in reverse order and permutes the fixed grid
`1,...,m-1`.  On moment vectors it is represented by

\[
 v(m-x)=P_mv(x),\qquad
 (P_m)_{rs}=\binom r s m^{r-s}(-1)^s.                  \tag{6.1}
\]

Reversing the high and fixed columns, and extracting their powers of `b`,
therefore conjugates the collision at `-d` to the collision at `d` with
anchor `b^(-1)`.  The additional matrices are permutations, `P_m`, and
diagonal powers of `b`; their logarithmic heights are
`O(m log(m+1)+m^2h(b))`.  The signs from `epsilon -> -epsilon` are
diagonal.  Consequently a uniform quadratic-height result for `d>=0`
implies the same result for `d<0`.

## 7. Exact isolation of the remaining jet convolution

Expand

\[
 H_d(\epsilon)=H_0+H_1\epsilon+H_2\epsilon^2+\cdots,
 \qquad K(\epsilon)=H_d(\epsilon)^{-1}=\sum_{n\ge0}K_n\epsilon^n.
\]

Then

\[
 K_0=H_0^{-1},\qquad
 K_n=-H_0^{-1}\sum_{s=1}^nH_sK_{n-s}.                 \tag{7.1}
\]

A form which separates the constant inverse exactly is

\[
 G_s=H_0^{-1}H_s,\qquad
 K_n=\sum_{r=0}^n(-1)^r
 \sum_{\substack{s_1+\cdots+s_r=n\\s_i\ge1}}
 G_{s_1}\cdots G_{s_r}H_0^{-1}.                       \tag{7.2}
\]

For column `ell<h`, Note 1745 needs only `n<h-ell`.  Hence after (5.4),
the sole higher-jet task is the weighted convolution estimate

\[
 \log\max_{\ell<h}\sum_{n<h-\ell}
 \left\|[\epsilon^n](I+\sum_{s\ge1}G_s\epsilon^s)^{-1}
 e_\ell\right\|_1
 =O(m^2(\log(m+1)+h(b))).                              \tag{7.3}
\]

Bounding every product in (7.2) independently can cost cubic height;
(7.3) is the exact place where shift bandwidth, a Pascal factorization,
or a divided-difference generating function is still required.

Thus the collision-unit wedge lemma has been split into two independent,
minimal statements:

1. the two cofactor-observability inverse bounds (5.4);
2. the truncated normalized jet-convolution bound (7.3).

## 8. Exact checker

`tools/check-collision-unit-cofactor-pencils.py` constructs `H_d(0)` in
two independent ways: by normalized derivative rows (2.4), and by the two
valuation-initial pencils (3.4)--(3.6).  For `d>=0`, it verifies their
equality, the lower-left zero block in (4.3), and the block inverse formula
(4.4) through `m<=4` at `b=3`.
