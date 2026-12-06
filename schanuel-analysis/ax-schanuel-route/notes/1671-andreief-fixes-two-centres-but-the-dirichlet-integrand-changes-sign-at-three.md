# Note 1671. Andreief fixes two centres, but its Dirichlet integrand changes sign at three

## 1. Put all first residuals over one measure

Keep the notation of Note 1668. Put \(x_n=b^n\), \(N=ST\),
\(L(u)=\sum_{n=1}^Sx_nu_n\), and let \(\mu_T\) be the Dirichlet probability
measure with parameters \((T,\ldots,T)\). For a real frequency \(\beta\), set

\[
D_n(\beta)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta,
\qquad c_N(\beta)={(\beta)_{\underline N}\over N!}.
\]

The Radon--Nikodym derivative of
\({\rm Dir}(T,\ldots,T+1,\ldots,T)\) with respect to \(\mu_T\) is
\((N/T)u_n=Su_n\). Hence

\[
\boxed{\quad D_n(\beta)=Sc_N(\beta)
\int u_nL(u)^{\beta-N}\,d\mu_T(u).\quad}                 \tag{1.1}
\]

For row indices \(I=(i_1,\ldots,i_k)\) and
\(\beta_1<\cdots<\beta_k\), Andreief gives the exact identity

\[
\det(D_{i_r}(\beta_j))_{r,j=1}^k
={S^k\prod_jc_N(\beta_j)\over k!}
\int\det(u_{i_r}^{(a)})_{r,a}
\det(L_a^{\beta_j-N})_{j,a}
\prod_{a=1}^k d\mu_T(u^{(a)}).                           \tag{1.2}
\]

On the chamber \(L_1<\cdots<L_k\), the second determinant is positive. It
is a generalized Vandermonde, equivalently a minor of \(e^{pq}\), with
\(p=\beta_j-N\) and \(q=\log L_a\). Thus the pointwise sign question is
entirely in the barycentric determinant \(\det(u_{i_r}^{(a)})\).

## 2. Two centres are sign coherent for every multiplicity

For \(S=k=2\), write \(u^{(a)}=(1-t_a,t_a)\). Then

\[
\det\begin{pmatrix}1-t_1&1-t_2\\t_1&t_2\end{pmatrix}
=t_2-t_1={L_2-L_1\over x_2-x_1}.                         \tag{2.1}
\]

The two determinants in (1.2) therefore always have the same sign, and

\[
{\det(D_n(\beta_j))_{n,j=1}^2\over
c_N(\beta_1)c_N(\beta_2)}>0.                             \tag{2.2}
\]

This holds for every \(T\geq1\), every \(0<x_1<x_2\), and every ordered
pair of nonexceptional real frequencies. At \(T=1\), \(x_1=1,x_2=q\), and
\(t=q^\alpha\), direct elimination gives

\[
\det\begin{pmatrix}D_1(\alpha)&D_1(2\alpha)\\
D_2(\alpha)&D_2(2\alpha)\end{pmatrix}
=-{\alpha(t-1)\over q(q-1)^3}
\bigl(2\alpha qt-2\alpha t-qt+q-t^2+t\bigr).             \tag{2.3}
\]

Equation (2.2), rather than inspection of the last factor, proves the
uniform sign after the falling-factorial column signs are included.

## 3. The first pointwise obstruction is three centres

At \(S=3\), the simplex has dimension two but \(L\) retains only one scalar.
Take \(x=(1,2,3)\) and the interior columns

\[
u^{(1)}=(1/20,3/10,13/20),\quad
u^{(2)}=(1/10,1/20,17/20),\quad
u^{(3)}=(1/20,1/20,9/10).
\]

Their \(L\)-values are \(13/5<11/4<57/20\), but

\[
\det(u^{(1)},u^{(2)},u^{(3)})=-{1\over80}.                \tag{3.1}
\]

In contrast, the columns

\[
(9/10,1/20,1/20),\quad(1/20,9/10,1/20),\quad
(1/20,1/20,9/10)
\]

have increasing \(L\) and positive determinant. Thus the integrand in
(1.2) takes both signs for \(S=k=3\). All points are interior, so this is
true for \(T=1,2\), indeed every \(T>0\). It proves that the direct
Andreief representation is not a positive integral at three centres. It
does **not** prove that the integral or its determinant vanishes.

A sufficient condition is also clear: fixed sign follows if the support
lies on a curve \(u=\gamma(t)\) such that \(L(\gamma(t))\) is increasing
and every relevant \(\det(\gamma_{i_r}(t_a))\) has Vandermonde sign. The
two-centre simplex is such a curve. The full \(S\geq3\) simplex is not.

## 4. Exact \(S=2,3\), \(T=1,2\) computations

Specialize \(b=32\), \(\alpha=2/5\), take \(\beta_j=j\alpha\), and put

\[
\mathcal M_{S,T}={\det(D_n(j\alpha))_{1\leq n,j\leq S}
\over\prod_{j=1}^S c_{ST}(j\alpha)}.
\]

Exact confluent divided differences give

\[
\begin{array}{c|c|l}
S&T&\mathcal M_{S,T}\\ \hline
2&1&{5^2\,11\over2^{17}31^3}\\
2&2&{3^2 5^4\,87257\over2^{43}11\,13\,31^7}\\
3&1&{3^6 5^7\over2^{53}11^3 31^8}\\
3&2&{5^{16}\,191\,307\,2095653193\over
2^{129}7\,11^9 13\,19\,23\,31^{17}}.
\end{array}                                                \tag{4.1}
\]

All four normalized determinants are positive. For \(S=2\), Section 2
proves this in general. For \(S=3\), (4.1) is only an exact finite
computation: it neither restores pointwise positivity nor proves a general
sign theorem. The unnormalized \(S=3,T=1\) determinant is negative solely
because \(\prod_jc_3(j\alpha)<0\).

The repeated-node divided differences also admit univariate B-spline Peano
kernels. Total positivity of B-spline collocation makes an integral-level
theorem plausible even though the naive simplex integrand changes sign.
What is not yet proved is that the extra-multiplicity index \(n\) forms the
required common B-spline basis with a totally positive transition matrix
for the orbit packet. The positive \(S=3\) entries in (4.1) are evidence
for checking that identification, not a proof of it.

## 5. Primitive versus visible Vandermonde removal

The determinant is alternating in ordered nodes and frequencies. Dividing
by the corresponding positive Vandermonde factors on the real chamber
cannot change either pointwise sign in Section 3, so it cannot make the
displayed Andreief integrand positive. Such division is also not
automatically the arithmetic primitive/Fitting normalization of Notes
1662--1664: common divisibility of every relevant maximal minor is a
separate gcd statement. The counterexample therefore survives removal of
visible ordered Vandermonde content, while no claim is made that all
primitive content has been identified.

The outcome is sharp. Andreief gives a complete all-\(T\) sign theorem at
two centres and an exact pointwise counterexample at three. A three-centre
advance now needs a B-spline/conditional-expectation symmetrization or a
different minor. This note does not establish the selected-place measure,
the anchored Gel'fond statement, or Schanuel's conjecture.

The checker tools/check-andreief-mixed-residual-sign.py verifies the
normalization, (2.1)--(2.3), the exact sign-changing configurations, and
all four rational factorizations in (4.1).
