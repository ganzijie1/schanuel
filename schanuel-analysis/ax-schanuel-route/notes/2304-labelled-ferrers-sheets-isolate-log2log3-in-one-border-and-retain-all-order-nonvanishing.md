# Labelled Ferrers sheets isolate log2 log3 in one border and retain all-order nonvanishing

Scalar filters fail because their evaluated moments pay for the entire
real-place capacity gain (Note 2303).  This note implements the required
multilevel operation: keep rational subrectangle labels through the
determinant and contract them only at the unique target border.

## 1. Rational sheets

Partition
\[
 [1/2,1]\times[1/3,1]
 =\coprod_{\lambda=1}^L R_\lambda                 \tag{1}
\]
into rectangles with rational endpoints.  On sheet `lambda`, let
\[
 d\mu_\lambda(t,u)=\frac{dt\,du}{tu},\qquad z=tu.
\]
Its Laurent moments are
\[
 m_{\lambda,k}=\int_{R_\lambda}z^k\,d\mu_\lambda.
\]
For every nonzero integer `k`,
\[
 m_{\lambda,k}
 =\frac{b_\lambda^k-a_\lambda^k}{k}
  \frac{d_\lambda^k-c_\lambda^k}{k}\in\mathbb Q.    \tag{2}
\]
The zero moments need not be rational individually, but
\[
 \sum_\lambda m_{\lambda,0}=\log2\log3=:c.           \tag{3}
\]

## 2. Shifted Ferrers exponent sets remove every local zero moment

For each sheet choose strictly increasing integer sets
\[
 A_\lambda=\{a_{\lambda,1}<\cdots<a_{\lambda,r_\lambda}\},
 \qquad
 B_\lambda=\{b_{\lambda,1}<\cdots<b_{\lambda,r_\lambda}\}, \tag{4}
\]
such that
\[
 0\notin A_\lambda\cup B_\lambda,
 \qquad A_\lambda\cap B_\lambda=\varnothing.         \tag{5}
\]
Define the rational local core
\[
 K_\lambda=(m_{\lambda,a-b})_{a\in A_\lambda,b\in B_\lambda}, \tag{6}
\]
and border vectors
\[
 p_\lambda=(m_{\lambda,a})_{a\in A_\lambda},\qquad
 q_\lambda=(m_{\lambda,-b})_{b\in B_\lambda}.         \tag{7}
\]
All entries in (6)--(7) are rational by (2).  The disjointness condition
(5) is exactly the shifted rectangular Ferrers condition which prevents a
sheet-specific logarithmic nuisance from appearing.

## 3. One global period border

Assemble the arrowhead matrix
\[
 \boxed{
 \mathcal M(c)=
 \begin{pmatrix}
 c&q_1^t&q_2^t&\cdots&q_L^t\\
 p_1&K_1&0&\cdots&0\\
 p_2&0&K_2&\cdots&0\\
 \vdots&\vdots&\vdots&\ddots&\vdots\\
 p_L&0&0&\cdots&K_L
 \end{pmatrix}.}                                      \tag{8}
\]
Every entry except the single corner is rational.  Therefore `c in Q`
makes the whole determinant rational, and
\[
 [c]\det\mathcal M(c)=\prod_\lambda\det K_\lambda.    \tag{9}
\]

## 4. All-order nonvanishing and sign

For a positive measure on the positive real axis, generalized
Vandermonde determinants with increasing integer exponents have fixed
sign.  Generalized Andreief therefore gives
\[
 \det K_\lambda\ne0                                  \tag{10}
\]
and also proves nonvanishing of the bordered sheet determinant
\[
 D_\lambda=det
 \begin{pmatrix}m_{\lambda,0}&q_\lambda^t\\
                 p_\lambda&K_\lambda\end{pmatrix}.    \tag{11}
\]
Choose the same relative exponent ordering on all sheets.  The signs of
\[
 D_\lambda\prod_{\eta\ne\lambda}\det K_\eta
\]
are then identical.  Expanding (8), using (3), gives
\[
 \boxed{
 \det\mathcal M(\log2\log3)
 =\sum_{\lambda=1}^L
 D_\lambda\prod_{\eta\ne\lambda}\det K_\eta\ne0.}   \tag{12}
\]
Thus both the affine coefficient and the evaluated determinant are
nonzero in every order.  This is stronger than the scalar-filter packet:
individual sheet masses disappear algebraically, while their positive
Andreief contributions remain analytically separated.

## 5. What this accomplishes

The construction has exactly the features previously missing:

* only the single target `log2 log3` is transcendental in the matrix;
* all local arithmetic remains labelled by a rational rectangle;
* arbitrary shifted rectangular Ferrers sizes are allowed;
* the determinant is affine in the target, so a hypothetical denominator
  is paid only once;
* coefficient and evaluated nonvanishing are all-order theorems.

The remaining question is quantitative rather than structural: choose the
rational partition and exponent shapes so that the sum in (12), after
complete sheetwise denominator clearing and common content, is smaller than
one under the rationality assumption.  Unlike a scalar polynomial filter,
prime reductions may now use the separate sheet labels before the final
sum, so Note 2303's repayment argument does not automatically apply.

Checker: `tools/check-note2304-labelled-ferrers-sheets.py`.
