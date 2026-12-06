# Note 1736. The moving-cofactor factor is an observability determinant

## 1. Purpose

Note 1732 reduces the clean `T=r-1` adjacent-star rank theorem to
`Phi_m Psi_m != 0`.  This note gives an exact smaller form of the first
factor.  The `m` by `m` bivariate coefficient determinant `Phi_m` is
nonzero exactly when one explicit covector is cyclic for an
`(m-1)`-dimensional interpolation matrix.

This does not yet prove cyclicity for every `m`, but it exposes a direct
route through oscillatory or sign-regular matrix theory.

## 2. Normalizing the rectangular pencil

Keep the notation of Note 1732.  Put

\[
 X=(b^av(a))_{1\le a<m},\qquad
 Y=(R(a))_{1\le a<m},qquad
 U=(X,v(0)).                                               \tag{2.1}
\]

The matrix `U` is an invertible scaled Vandermonde.  Write

\[
 U^{-1}Y=\binom Mr,qquad
 M\in K^{(m-1)\times(m-1)},quad r\in K^{1\times(m-1)}.   \tag{2.2}
\]

Then the normalized fixed-low pencil is

\[
 U^{-1}(X-uY)=
 \binom{I_{m-1}}0-u\binom Mr.                            \tag{2.3}
\]

An exact polynomial left-kernel row is

\[
 n(u)^t=
 \left(u r\operatorname {adj}(I-uM),\ \det(I-uM)\right). \tag{2.4}
\]

Indeed, multiplication by (2.3) gives zero by the adjugate identity.

## 3. The cyclicity equivalence

The coefficient rows of (2.4) span `K^m` if and only if

\[
 \mathcal O_m=
 \begin{pmatrix}
 r\\rM\\ \vdots\\rM^{m-2}
 \end{pmatrix}                                           \tag{3.1}
\]

is nonsingular.  To see this, expand `adj(I-uM)` by the
Faddeev--LeVerrier recurrence.  Its successive coefficient rows are unit
triangular linear combinations of

\[
 r,\ rM,\ldots,rM^{m-2}.                                 \tag{3.2}
\]

The last component `det(I-uM)` has constant coefficient one and supplies
the remaining independent direction.

On the other hand,

\[
 A(z,u)=\det(U)\det\left(
 U^{-1}(X-uY),U^{-1}v(z)\right).                          \tag{3.3}
\]

The coordinates of `U^{-1}v(z)` form a basis of `K[z]_{<m}`.  Hence the
`u`-coefficient polynomials of `A(z,u)` form a basis of `K[z]_{<m}` if and
only if the coefficient rows of `n(u)` span `K^m`.  Therefore

\[
 \boxed{\Phi_m\ne0\quad\Longleftrightarrow\quad
        \det\mathcal O_m\ne0.}                            \tag{3.4}
\]

This is an equivalence over the rational function field, and remains valid
after every specialization for which `U` is invertible.

## 4. Explicit interpolation entries

Let `L_c(z)`, `0<=c<m`, be the low-node cardinal polynomials on
`0,...,m-1`.  Define `T_b f` to be the polynomial of degree at most `m`
whose values at the high nodes `q+h`, `q=m alpha`, are

\[
 (T_bf)(q+h)=b^h f(q+h),\qquad0\le h\le m.                \tag{4.1}
\]

Taking coordinates in the scaled low Vandermonde gives

\[
 M_{c,a}=b^{-c}(T_bL_c)(a),\quad 1\le c,a<m,
 \qquad
 r_a=(T_bL_0)(a).                                        \tag{4.2}
\]

Thus (3.1) is completely explicit.  In the falling-factorial coordinate
`s=z-q`, Newton interpolation gives the triangular formula

\[
 T_b\binom{s}{t}
 =\sum_{k=t}^{m}{k\choose t}b^t(b-1)^{k-t}\binom{s}{k}.  \tag{4.3}
\]

Formula (4.3) explains why powers of `b-1` appear and turns the remaining
problem into cyclicity of a Pascal--Vandermonde compression.

## 5. Exact small factors and the next theorem

The observability determinants factor as

\[
 \det\mathcal O_2
 =-\alpha(2\alpha-1)(2\alpha+1)(b-1)^2,                  \tag{5.1}
\]

and

\[
 \det\mathcal O_3
 =-{3\over32b}\alpha^3(3\alpha-2)(3\alpha-1)^3
 (3\alpha+1)^3(3\alpha+2)(b-1)^8.                       \tag{5.2}
\]

They have only the expected orbit-degeneration and node-collision factors.
Correspondingly,

\[
\begin{aligned}
 \Phi_2={}&-\alpha b(2\alpha-1)(2\alpha+1)(b-1)^2,\\
 \Phi_3={}&-{3\over8}\alpha^3b^5(3\alpha-2)(3\alpha-1)^3
 (3\alpha+1)^3(3\alpha+2)(b-1)^8.
\end{aligned}                                             \tag{5.3}
\]

The next exact target is therefore:

> For real irrational `alpha` and real `b>0`, `b!=1`, the covector `r` in
> (4.2) is cyclic for `M`.

After replacing `b` by `1/b` and changing the logarithm sign, the anchored
application may assume `b>1`.  A sign-regular or oscillatory realization of
the pair `(M,r)` would prove `Phi_m != 0` for all `m`.  It would still leave
the zero-residue factor `Psi_m` and the inverse-height theorem.

There is an important restriction on that suggestion.  At the standard
specialization `(alpha,b)=(2/7,3)`, the natural checkerboard gauge makes all
entries of `M` positive for `m=4`, but its two-by-two minors have both
signs.  Exhausting the row and column orders in that three-dimensional case
does not produce a strictly totally positive matrix.  Thus ordinary total
positivity of `M` is false.  Any successful sign-regular proof must instead
act on an adapted interpolation kernel, a compound matrix, or directly on
the observability determinant.

No all-`m` cyclicity or Schanuel consequence is claimed.

## 6. Exact checker

`tools/check-moving-cofactor-observability.py` constructs both sides of
(3.4), verifies the polynomial left-kernel identity, and checks the exact
factorizations (5.1)--(5.3) for `m=2,3`, as well as nonvanishing at the
standard rational specialization through `m=4`.  It also verifies the
mixed-sign two-minor obstruction after the natural checkerboard gauge.
