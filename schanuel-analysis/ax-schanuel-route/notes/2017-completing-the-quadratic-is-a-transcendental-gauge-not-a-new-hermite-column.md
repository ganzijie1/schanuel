# Note 2017. Completing the quadratic is a transcendental gauge, not a new Hermite column

## 1. The smallest positive endpoint

Let

\[
 a=(a_1,a_2),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^*,
\]

with \(a_1,a_2\) linearly independent over \(\mathbf Q\), and suppose

\[
 F(a)=0,\qquad
 F(X)=X^TAX+\ell^TX+f\in K[X_1,X_2],                     \tag{1.1}
\]

where \(K/\mathbf Q\) is a number field and \(F\) is an irreducible
nonhomogeneous quadratic.  Could completing the square turn (1.1) into a
homogeneous quadratic suitable for a dedicated Hermite or Catalan
determinant?

There are two meanings of completing the square:

1. change the actual logarithm coordinates;
2. keep the point fixed and merely change the polynomial column basis.

The first destroys the algebraic exponential anchor.  The second is a
triangular gauge transformation and adds no rank or smallness.

## 2. Exact completion of the square

Assume first that the symmetric matrix \(A\) is invertible.  Put

\[
 c=-\frac12A^{-1}\ell,\qquad z=X-c.
\]

Then

\[
 F(z+c)=z^TAz+\kappa,\qquad
 \kappa=f-\frac14\ell^TA^{-1}\ell.                        \tag{2.1}
\]

All entries of \(c\) and \(\kappa\) are algebraic.  At the selected point,

\[
 z=a-c,\qquad e^{z_i}=\beta_i e^{-c_i}.                   \tag{2.2}
\]

If \(c_i\ne0\), Hermite--Lindemann says \(e^{-c_i}\) is transcendental.
Multiplication by the nonzero algebraic number \(\beta_i\) does not restore
algebraicity.  Thus \(z_i\) is no longer a logarithm of an algebraic number.

More generally, an algebraic affine change \(z=Ma+c\) gives

\[
 e^{z_i}=e^{c_i}\exp\!\left(\sum_jM_{ij}a_j\right).        \tag{2.3}
\]

A rational matrix \(M\) preserves algebraicity after adjoining finitely
many Kummer roots.  An algebraic irrational entry generally invokes
algebraic powers of the \(\beta_j\), and a nonzero algebraic translation
introduces \(e^{c_i}\).  Hence the universally arithmetic-safe completion
operations are rational linear changes with zero translation.  A general
quadratic center does not satisfy this restriction.

For rank-one \(A\), an algebraic affine change puts the conic into a
parabolic form such as

\[
 Z_2-Z_1^2=0.                                             \tag{2.4}
\]

But the same affine change has the defect (2.3).  Moreover (2.4) is exactly
the shape of the \(e^{\pi^2}\) obstruction in Note 2013.

## 3. Lindemann does not create an arithmetic column

For algebraic exponents \(\gamma_1,\ldots,\gamma_s\) which are distinct,
Lindemann--Weierstrass gives linear independence of
\(e^{\gamma_j}\) over \(\overline{\mathbf Q}\).  If the \(\gamma_j\) are
linearly independent over \(\mathbf Q\), applying this to all integral
combinations also gives algebraic independence of their exponentials.

This does not solve (2.2).  A determinant obtained from the conic has
coefficients in \(K(a)\), not in \(K\).  Lindemann--Weierstrass does not
give linear independence of \(e^{u\cdot c}\) over \(K(a)\), nor

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a,e^{c_1},e^{c_2})=2.               \tag{3.1}
\]

In the defect-one situation
\(\operatorname {trdeg}_{\overline{\mathbf Q}}\overline{\mathbf Q}(a)=1\),
the extra exponential might be algebraic over the conic function field;
excluding that is a new relative algebraic-independence statement.

Nor does multiplying a determinant column by \(e^{u\cdot c}\) create an
independent column.  It multiplies that column by a nonzero scalar and
leaves rank unchanged.

## 4. Exact Hermite/Catalan covariance

Let \(\mathcal P_D=K[X_1,X_2]_{\le D}\), with its monomial basis, and define

\[
 T_cP(X)=P(X-c).
\]

Ordered by total degree, the matrix of \(T_c\) is triangular with diagonal
entries one.  Therefore

\[
 \det T_c=1,\qquad T_c^{-1}=T_{-c}.                       \tag{4.1}
\]

Evaluation satisfies the exact identity

\[
 \operatorname {ev}_{a}\circ T_c=\operatorname {ev}_{a-c}. \tag{4.2}
\]

The same holds for every confluent Hermite jet because translation
commutes with ordinary and divided derivatives.  Consequently, on a
complete polynomial support, completing the square is a determinant-one
column operation.

For a mixed exponential channel \(P(X)e^{u\cdot X}\),

\[
 P(X-c)e^{u\cdot(X-c)}
 =e^{-u\cdot c}\,P(X-c)e^{u\cdot X}.                      \tag{4.3}
\]

Thus a multichannel Hermite/Catalan matrix transforms by

\[
 \mathcal H(a-c)=\mathcal H(a)\,T_c\,D_c,\qquad
 D_c=\operatorname {diag}(e^{-u_j\cdot c}),               \tag{4.4}
\]

up to the harmless convention for the direction of \(T_c\).  Hence

\[
 \det\mathcal H(a-c)
 =\exp\!\left(-\sum_j u_j\cdot c\right)\det\mathcal H(a). \tag{4.5}
\]

The multiplier is nonzero.  It cannot turn a zero determinant into a
nonzero one, change rank, or descend a kernel vector from \(K(a)\) to \(K\).
If the shifted exponential anchor is multiplied back to the original
\(\beta\), the factors in (4.5) cancel exactly.

A Ferrers support not closed under translation can show an apparent new
minor, but translation first enlarges it to its lower monomial closure.
The extra rows or columns are precisely the missing terms of \(T_c\);
there is no new functional equation.

## 5. Height ledger

For \(|\nu|\le D\), the coefficients in

\[
 (X-c)^\nu
\]

are products of binomial coefficients and powers of \(c_1,c_2\).  A safe
logarithmic height bound for every entry of \(T_c\) is

\[
 h((T_c)_{\mu,\nu})
 \le D\bigl(h(c_1)+h(c_2)+\log2\bigr).                    \tag{5.1}
\]

For \(N=\dim\mathcal P_D=\binom{D+2}{2}\), a crude matrix comparison costs

\[
 O\!\left(ND(h(c_1)+h(c_2)+1)\right).                     \tag{5.2}
\]

But (4.1) shows that its determinant height is exactly zero.  The inverse
has the same entry-height scale, so no one-sided finite-place gain is
created.  If denominators of \(c\) are cleared, they occur symmetrically in
\(T_c\) and \(T_{-c}\).

The exponential gauge has the archimedean size

\[
 \left|\log|\det D_c|\right|
 \le\sum_j|\operatorname {Re}(u_j\cdot c)|,               \tag{5.3}
\]

but, when some \(u_j\cdot c\ne0\), its entries are transcendental and have
no Weil height.  Changing \(c\) to \(-c\) reverses (5.3), confirming that
this is a gauge term, not an invariant smallness surplus.

The ledger is therefore

\[
\begin{array}{c|c|c|c}
\text{operation}&\text{rank gain}&\text{number-field height}&
\text{selected gain}\\ \hline
\text{polynomial translation }T_c&0&\text{cost (5.2), det }1&0\\
\text{exponential gauge }D_c&0&\text{undefined if }c\ne0&
\text{reversible (5.3)}\\
\text{Lindemann separation}&0\text{ over }K(a)&
\text{not a product-formula input}&0
\end{array}                                                \tag{5.4}
\]

## 6. The \(e^{\pi^2}\) boundary

The parabolic conic gives the exact minimal obstruction.  If
\(e^{\pi^2}\) were algebraic, then

\[
 a_1=i\pi,\qquad a_2=-\pi^2
\]

would be linearly independent logarithms of algebraic numbers satisfying

\[
                         a_2-a_1^2=0.                     \tag{6.1}
\]

A universal dedicated Hermite/Catalan argument excluding nonhomogeneous
quadratic relations would therefore prove the open transcendence of
\(e^{\pi^2}\).  Completing the square does not avoid this endpoint:
rank-one conics reduce directly to (6.1), while centered rank-two conics
retain a nonzero constant \(\kappa\), whose homogenization introduces the
coordinate \(1\), not a logarithm of an algebraic number.

The only already controlled endpoint is a genuinely homogeneous quadratic
in actual logarithm coordinates, where the Roy--Waldschmidt theorem from
Note 2013 applies under its stated coefficient and transcendence-degree
hypotheses.  Algebraic translation out of those coordinates forfeits the
theorem.

## 7. Verdict

The transcendence of \(e^c\) is not an extra arithmetic column.  It is the
certificate that completing the square has moved the exponential anchor
out of the number field.  Internally, the same operation is the
determinant-one basis change (4.1) plus the reversible transcendental gauge
(4.5).

A positive result would require one of the following genuinely new inputs:

1. a relative Lindemann measure over the conic field \(K(a)\);
2. a nonzero algebraic norm eliminating \(a\) while retaining selected
   Hermite smallness and controlling every conjugate branch;
3. a direct inhomogeneous-quadratic logarithm theorem, which already
   contains the \(e^{\pi^2}\) problem.

No completion-of-square or Catalan basis manipulation supplies such an
input by itself.

Run

    python tools/check-note2017-quadratic-translation-gauge.py

The checker verifies (2.1), translation unipotence through degree four,
mixed-channel determinant covariance, the parabolic \(e^{\pi^2}\) identity,
and the entry-height ledger on exact rational examples.
