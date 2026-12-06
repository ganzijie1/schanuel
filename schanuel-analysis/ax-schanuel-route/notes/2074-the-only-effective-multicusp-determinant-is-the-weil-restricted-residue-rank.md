# Note 2074. The only effective multicusp determinant is the Weil-restricted residue rank

## 1. The exact rational rank criterion

Choose a number field \(E\) containing the coefficients of
\(F\in E[X_1,\ldots,X_n]\), and let

\[
 \delta_F:\mathbf Q^n\longrightarrow E[X]_{\le d-1},
 \qquad k\longmapsto D_kF.                            \tag{1.1}
\]

After choosing a \(\mathbf Q\)-basis of \(E\) and the monomial basis, Weil
restriction represents this map by a rational matrix \(A_F\).  If the cusp
labels form the columns of \(K\in\operatorname {Mat}_{n,M}(\mathbf Q)\), then
the residue columns form

\[
 R=A_FK.                                               \tag{1.2}
\]

Writing \(W=\operatorname {im}_{\mathbf Q}K\), there is a nonzero
\(k\in W\cap\ker\delta_F\) if and only if

\[
 \boxed{\operatorname {rank}_{\mathbf Q}R
       <\operatorname {rank}_{\mathbf Q}K}.            \tag{1.3}
\]

For \(r=\operatorname {rank}K\), this says that \(K\) has a nonzero
\(r\)-minor while every \(r\)-minor of \(R\) vanishes.

## 2. Why scalar-extension wedges are false positives

Let
\[
 F=X_1+\alpha X_2,\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q.      \tag{2.1}
\]
Over \(E=\mathbf Q(\alpha)\), all \(D_kF\) lie in a one-dimensional space,
so every wedge of two residues over \(E\) vanishes.  Nevertheless
\[
 D_{(a,b)}F=a+\alpha b\ne0
 \quad((a,b)\in\mathbf Q^2\setminus\{0\}).             \tag{2.2}
\]
Thus the rational map is injective.  Note 2072 realizes arbitrarily many
cusp labels for this example, so repeated normalized values do not remove
the false positive.

## 3. The determinant factorization contains no cusp miracle

Let \(w_1,\ldots,w_r\) be a rational basis of the label span, let \(k_j\)
be another basis, and let \(\ell_1,\ldots,\ell_r\) be rational coordinate
functionals on the Weil-restricted target.  Then
\[
 \det\bigl(\ell_a(D_{k_j}F)\bigr)_{a,j}
 =\det\bigl(\ell_a(D_{w_i}F)\bigr)_{a,i}
  \det\bigl([k_j]_{w_i}\bigr)_{i,j}.                  \tag{3.1}
\]
Thus adding cusps supplies more columns but does not progressively lower
the rank.

For \(\deg F=d\), the finite-difference identity
\[
 (T_h-1)^{d+1}F=0                                     \tag{3.2}
\]
is universal nilpotence, not first-order invariance.  If
\(\nu_h=\deg_tF(X+th)\), distinct translates span the same
\(\nu_h+1\)-dimensional space as \(F,D_hF,\ldots,D_h^{\nu_h}F\); the
change-of-basis determinant is a nonzero confluent Vandermonde.  Only the
final drop to chain length one gives \(D_hF=0\).

## 4. Theta and prime forms pay at least linear complexity

Let \(L\) be the base line bundle of a carrier on a smooth projective curve.
Reduce its equation modulo \((F)\).  If the result is a nonzero section
vanishing at \(M\) distinct marked cusps, then
\[
 M\le\deg L.                                          \tag{4.1}
\]
For a level-\(N\) theta section pulled back by
\(\phi:B\to J(C_g)\), this becomes
\[
 M\le\deg\phi^*\mathcal O(N\Theta)
   =N(\phi_*[B]\cdot\Theta).                          \tag{4.2}
\]
On an Abel curve the right side is \(Ng\).  Fixed level therefore requires
genus, hence Gauss--Manin rank \(2g\), to grow linearly; fixed rank requires
level or map degree to grow linearly.  A prime form consumes one divisor
degree per marked simple zero; a quotient only moves that cost into poles.
Theta automorphy does not alter these intersection numbers.

A theta singularity is not a marked order-one factor because its
differential vanishes.  If two theta factors vanish along \(F\), their
product has \(F\)-multiplicity at least two.

## 5. The genuinely new target

The remaining non-circular objective is
\[
 \dim_{\mathbf Q}\operatorname {span}\{D_{k_j}F\}
 <\dim_{\mathbf Q}\operatorname {span}\{k_j\}.        \tag{5.1}
\]
It would suffice to construct a \(\mathbf Q\)-defined residue local system
of rank strictly smaller than the rational label rank, or a marked
correspondence forcing that rank loss.  Arguments over
\(\overline{\mathbf Q}\) or \(\mathbf C\), or based only on many cusps, do
not reach (5.1).

