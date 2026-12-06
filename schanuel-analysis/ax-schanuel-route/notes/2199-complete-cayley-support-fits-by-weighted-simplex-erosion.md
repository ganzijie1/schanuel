# Note 2199. Complete Cayley support fits by weighted-simplex erosion

## 1. The authoritative column set

Section 6.2 of Chudnovsky's interpolation determinant, reused verbatim in
Sections 11--12 of arXiv:2611.39117, takes all monomial columns

\[
 Y^hX^\gamma,qquad
 \omega|h|+\sum_{i=1}^{m}w_i\gamma_i\le H.           \tag{1.1}
\]

Thus the available exponents form the complete weighted simplex

\[
 \mathcal C_H
 =\{(h,\gamma)\in\mathbf N^{k+1+m}:
   \omega|h|+w\cdot\gamma\le H\}.                    \tag{1.2}
\]

This is stronger than an unspecified selected minor: before selecting the
minor, every monomial in (1.2) is available.

Primary sources:

* <https://arxiv.org/html/2611.30820>, equation (6.2) and the column
  definition immediately before it;
* <https://arxiv.org/html/2611.39117>, equation (11.2), which explicitly
  reuses those rows and columns.

## 2. Exact erosion lemma

Let \(F\in\mathbf Z[Y_0,\ldots,Y_k,X_1,\ldots,X_m]\) have support of
weighted degree at most \(d_F\).  If

\[
 \alpha\in\mathcal C_{H-d_F},                         \tag{2.1}
\]

then every monomial in \(Z^\alpha F\) lies in \(\mathcal C_H\), simply
because weights add.  Therefore

\[
 \boxed{
 \bigcup_{\alpha\in A}
 \operatorname{supp}(Z^\alpha F)\subseteq\mathcal C_H
 \quad\text{for every }A\subseteq\mathcal C_{H-d_F}.} \tag{2.2}
\]

Applied to Note 2198's directional Cayley polynomial, whose torus degree
is \(2N-1\), one may take

\[
 d_F\le\omega(2N-1)                                  \tag{2.3}
\]

when both active shift coordinates have weight \(\omega\).

Hence the complete-support condition needed for \(J=1\) is compatible
with the reference column set: choose the prescribed Ferrers shifts from
the eroded simplex.  No support projection is forced.

## 3. Density cost

Put \(D=k+1+m\).  Standard weighted lattice-point asymptotics give

\[
 |\mathcal C_H|
 =\frac{H^D}{D!\,\omega^{k+1}\prod_iw_i}+O(H^{D-1}). \tag{3.1}
\]

If \(d_F=\delta H+O(1)\), then

\[
 \boxed{
 \frac{|\mathcal C_{H-d_F}|}{|\mathcal C_H|}
 \longrightarrow(1-\delta)^D.}                       \tag{3.2}
\]

For fixed \(D\), every \(0<\delta<1\) leaves a positive density.  In the
outer interpolation construction, however, \(m\) and therefore \(D\)
grow before the limit in \(H\).  To retain a density bounded away from
zero uniformly in that outer parameter one needs

\[
 \boxed{\delta D=O(1),\qquad
 N=O\left(\frac{H}{\omega D}\right).}                \tag{3.3}
\]

Taking \(\delta=c/D\) gives limiting density \(e^{-c}\) as
\(D\to\infty\).

## 4. What CSE now does and does not prove

Equations (2.2)--(3.3) solve the support and column-count portion of CSE.
Together with the primitive Macaulay theorem of Note 2198 they give a
unit image index for the prescribed shift module before global basis
completion.

They do not yet prove the full determinant estimate.  Replacing raw
monomial columns by the combinations \(Z^\alpha F\) introduces the
coefficient height of the primitive Cayley numerator at Archimedean and
non-selected embeddings.  A termwise \(\ell^1\)-bound is exponential in
\(N\) per prescribed column and could consume the Hankel margin.  The next
required theorem is an operator-norm estimate for these transformed
columns that uses the Cayley resolvent directly, rather than the coefficient
\(\ell^1\)-norm.

Thus the state is:

* support loss: explicit, controlled by (3.2);
* image-lattice index: \(J=1\) on the complete primitive shift module;
* remaining cost: all-embedding operator height of the Cayley column
  transformation.

## 5. Verification

Run

```text
python tools/check-note2199-weighted-simplex-erosion.py
```

The checker verifies exact support containment for representative weighted
simplices.  Formula (3.1) is the standard simplex lattice-point asymptotic
also used in the cited interpolation papers.
