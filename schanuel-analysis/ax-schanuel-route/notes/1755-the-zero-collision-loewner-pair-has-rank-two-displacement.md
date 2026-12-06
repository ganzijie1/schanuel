# Note 1755. The zero-collision Loewner pair has rank-two displacement

## 1. Result

Let `X_0` and `eta_0` be the explicit `d=0` pair of Note 1753, of size

\[
 n=m-1,
\]

and put

\[
 Z=\operatorname {diag}(1,2,\ldots,m-1).              \tag{1.1}
\]

This note proves an exact Sylvester displacement equation

\[
 \boxed{ZX_0-X_0Z=GH^t,\qquad G,H\in K^{n\times2}.}   \tag{1.2}
\]

Thus `X_0` is genuinely Cauchy/Loewner-like of displacement rank at most
two, even after the rank-one endpoint correction in Note 1753.  The
generators are displayed below and have only linear entry height.

The inverse inherits rank-two displacement.  However, its inherited
generators contain solves by `X_0`; consequently the usual structured
inverse representation does **not** by itself prove the missing quadratic
height bound.  The cofactor/observability block is a polynomial-matrix
Bezout certificate, but it is not directly a standard scalar Bezoutian.

## 2. The Loewner-plus-boundary formula

Recall

\[
 \omega_r={(-1)^{m-r}\over r!(m-r)!},
 \qquad L_c(m)=-m!\omega_c.                            \tag{2.1}
\]

For `1<=c,a<m`, Note 1753 gives

\[
 (X_0)_{ca}=-b^{-c}\left{
 {\omega_c\over\omega_a(a-c)}(b^c-b^a)
 +L_c(m)l_m'(a)(b^m-b^a)\right},                    \tag{2.2}
\]

where the first term is zero when `c=a`, and

\[
 l_m'(a)={1\over m!\omega_a(a-m)}.                    \tag{2.3}
\]

The second summand of (2.2) is the rank-one boundary term.  Formula
(2.1) shows that its column vector is not new: it is a scalar multiple of
the geometrically rescaled Loewner generator.

## 3. Exact rank-two generators

For indices `1<=c,a<m`, define

\[
\begin{aligned}
 g_{1,c}&=\omega_c(1-b^{m-c}),&
 h_{1,a}&={1\over\omega_a},\\
 g_{2,c}&=(c-m)b^{-c}\omega_c,&
 h_{2,a}&={b^m-b^a\over\omega_a(a-m)}.
\end{aligned}                                         \tag{3.1}
\]

Let `G=(g_1,g_2)` and `H=(h_1,h_2)`.  Then (1.2) holds.

Indeed, the uncorrected Loewner part has displacement

\[
 u v^t-s t^t,\quad
 u_c=\omega_c,\quad s_c=b^{-c}\omega_c,\quad
 v_a=\omega_a^{-1},\quad t_a=b^a\omega_a^{-1}.        \tag{3.2}
\]

If

\[
 \beta_a=l_m'(a)(b^m-b^a),                            \tag{3.3}
\]

the boundary term is `m! s beta^t`, whose displacement is

\[
 m!\{(Zs)\beta^t-s\beta^tZ\}.                        \tag{3.4}
\]

The apparent three left generators `u,s,Zs` collapse because

\[
 -t-m!Z\beta=-b^mv-m(m!\beta).                        \tag{3.5}
\]

Substitution into (3.2)--(3.4) gives

\[
 (u-b^ms)v^t+(Zs-ms)(m!\beta)^t=g_1h_1^t+g_2h_2^t,
\]

which proves (1.2).  Every generator entry has height

\[
 O\bigl(m(\log(m+1)+h(b))\bigr).                      \tag{3.6}
\]

At `b=3`, the displacement has rank exactly two for every checked
`3<=m<=9`.  Rank at most two is the theorem; exact generic rank is not
needed below.

## 4. What the inverse displacement does and does not give

Since `X_0` is invertible in the clean family,

\[
 \boxed{ZX_0^{-1}-X_0^{-1}Z
 =-(X_0^{-1}G)(H^tX_0^{-1}).}                         \tag{4.1}
\]

For `i\ne j`, (4.1) reconstructs an inverse entry from two transformed
generators:

\[
 (X_0^{-1})_{ij}=
 -{(X_0^{-1}G)_{i,*}(H^tX_0^{-1})_{*,j}\over i-j}.   \tag{4.2}
\]

This is the diagonal-node analogue of a Gohberg--Semencul structured
inverse formula.  It is algorithmically useful, but arithmetically
circular here: both new generators require solving systems with `X_0`,
and (4.2) does not determine the diagonal entries.  A generic structured
Gaussian algorithm can also accumulate one linear-height pivot at each
of `O(m)` stages in each of `O(m)` coefficients; without explicit pivot
products or fraction-free cancellation, this observation supplies no
better bound than the existing cubic estimate.

The classical Gohberg--Semencul formula for a Toeplitz matrix starts from
shift/Stein displacement and two specially normalized Toeplitz solves.
Equation (1.2) instead has two distinct diagonal node operators.  Exact
packets at `b=3` give raw lower-shift commutator ranks

\[
 2,3,4,4,4,4,4,4\qquad(m=3,\ldots,10),               \tag{4.3}
\]

which is suggestive but is not a proved shift-displacement identity.
Even a uniform rank-four identity would still require height control of
its defining solves.  Therefore neither (1.2) nor (4.3) proves the
quadratic local inverse lemma.

## 5. Relation to Bezoutians and resultants

Put

\[
 \chi(t)=\det(tI+X_0),qquad
 P(t)=\eta_0\operatorname {adj}(tI+X_0).              \tag{5.1}
\]

The observability/cofactor block `A_0`, after the explicit factorial and
column scalings of Note 1753 are removed, is the coefficient matrix of
the row polynomial `P(t)`.  It satisfies the exact polynomial-matrix
Bezout identity

\[
 \boxed{P(t)(tI+X_0)=\chi(t)\eta_0.}                 \tag{5.2}
\]

Thus `A_0` is naturally a matrix-resultant certificate.  It is not,
however, directly a standard scalar Bezoutian.  Scalar Bezout matrices
are symmetric.  Symmetry after independent diagonal row and column
scalings requires, for every triple, the cycle identity

\[
 A_{ij}A_{jk}A_{ki}=A_{ji}A_{kj}A_{ik}.               \tag{5.3}
\]

At `(m,b)=(4,3)`, the left side minus the right side for the first three
indices is

\[
 {51200\over6561}\ne0.                                \tag{5.4}
\]

Permuting indices cannot remove a failed cycle identity.  Hence `A_0` is
not a scalar Bezoutian up to permutations and diagonal row/column
scalings.

If a cyclic column `g` is selected, the scalar polynomial

\[
 q_g(t)=P(t)g                                          \tag{5.5}
\]

does define the usual scalar Bezoutian of `chi` and `q_g`.  Passing back
from that scalar Bezoutian to all components of `P` requires the inverse
of the controllability/Krylov basis generated by `(X_0,g)`.  Controlling
that inverse is equivalent to the observability-height bottleneck already
present in Note 1753.  The scalar reformulation therefore does not yet
close the argument.

## 6. Exact checker

`tools/check-zero-collision-displacement.py` verifies (1.2) symbolically
through `m=7`, the polynomial identity (5.2) through `m=5`, exact rank two and inverse
displacement at `b=3` through `m=9`, the obstruction (5.4), and the finite
shift-rank data (4.3).  These checks support the identities but no
unproved inverse-height estimate is claimed.
