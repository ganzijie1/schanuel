# Strict total positivity proves the mixed orbit minors but pays quadratic logarithmic energy

## 1. The exact result

Put

\[
 b>1,\qquad \alpha>0,\qquad
 \lambda=\log b,\qquad \beta_{ij}=i+j\alpha ,
\]

where \(b\) is real algebraic and \(\alpha\) is real algebraic irrational.
For ordered integer centres \(n_1<\cdots<n_S\), the pure exponential
orbit-Hermite matrix has entries

\[
 H_{(s,t),(i,j)}
 =\left.\frac {d^t}{dz^t}e^{\beta_{ij}z}\right|_{z=n_s\lambda}
 =\beta_{ij}^{\,t}e^{n_s\lambda\beta_{ij}},
 \qquad 0\leq t<T_s.                                      \tag{1.1}
\]

There are two conclusions.

1. Every square minor formed from distinct frequencies and complete
   consecutive jet blocks is nonzero.  After sorting the frequencies
   increasingly and ordering derivatives increasingly inside each centre,
   its determinant is strictly positive.  In any other column order its
   sign is exactly the sign of the sorting permutation.
2. The confluent Harish--Chandra--Itzykson--Zuber formula gives an explicit
   selected-real-place lower bound.  Its uniform cost is
   \(O(N^2\log N)\) for an \(N\)-row minor, not the \(O(T\log T)\) additive
   cost required in Note 1663 when the number of centres is fixed and
   \(N\asymp T\).

Thus strict total positivity settles sign and nonvanishing for the
applicable minors, but does not by itself supply the missing arithmetic
measure.

## 2. Double-confluent HCIZ identity

Let

\[
 x_1<\cdots<x_u,\quad m_a\geq1,\qquad
 y_1<\cdots<y_v,\quad \ell_c\geq1,\qquad
 \sum_a m_a=\sum_c\ell_c=N.                                 \tag{2.1}
\]

Order the pairs \((a,p)\), \(0\leq p<m_a\), and \((c,q)\),
\(0\leq q<\ell_c\), lexicographically, and set

\[
 \mathcal H_{(a,p),(c,q)}
 =\partial_x^p\partial_y^q e^{xy}\big|_{(x_a,y_c)}.           \tag{2.2}
\]

Define

\[
 C_N=\prod_{h=1}^{N-1}h!,\quad
 F_x=\prod_a\prod_{p=0}^{m_a-1}p!,\quad
 F_y=\prod_c\prod_{q=0}^{\ell_c-1}q!,                        \tag{2.3}
\]

\[
 V_x=\prod_{a<a'}(x_{a'}-x_a)^{m_am_{a'}},\qquad
 V_y=\prod_{c<c'}(y_{c'}-y_c)^{\ell_c\ell_{c'}}.             \tag{2.4}
\]

Let \(X\) be diagonal with \(x_a\) repeated \(m_a\) times and \(Y\)
diagonal with \(y_c\) repeated \(\ell_c\) times.  With Haar probability
measure on \(U(N)\),

\[
 \boxed{\quad
 \det\mathcal H
 =\frac{F_xF_y}{C_N}\,V_xV_y
 \int_{U(N)}\exp\!\bigl(\operatorname {tr}(XUYU^*)\bigr)\,dU .
 \quad}                                                       \tag{2.5}
\]

Every factor is positive, hence \(\det\mathcal H>0\).

For completeness, begin with pairwise distinct
\(\dot x_1<\cdots<\dot x_N\), \(\dot y_1<\cdots<\dot y_N\).  The unitary
HCIZ formula is

\[
 \det(e^{\dot x_r\dot y_k})
 =\frac{\Delta(\dot x)\Delta(\dot y)}{C_N}
   \int_{U(N)}e^{\operatorname {tr}(\dot XU\dot YU^*)}\,dU,   \tag{2.6}
\]

where \(\Delta(z)=\prod_{r<k}(z_k-z_r)\).  Coalescing the \(\dot x\)'s and
\(\dot y\)'s blockwise, Taylor expansion gives

\[
 \frac{\det(e^{\dot x_r\dot y_k})}
 {\prod_a\Delta(\dot x^{(a)})\prod_c\Delta(\dot y^{(c)})}
 \longrightarrow\frac{\det\mathcal H}{F_xF_y}.              \tag{2.7}
\]

The cross-block Vandermondes tend to \(V_xV_y\), and the compact-group
integral is continuous.  This proves (2.5) with all factorials fixed.
Hasse normalization removes \(F_xF_y\), but it does not remove the global
\(C_N\).

For (1.1), take \(x_s=n_s\lambda\), \(m_s=T_s\), and distinct
\(y_c=\beta_{i_cj_c}\) with \(\ell_c=1\).  Irrationality of \(\alpha\)
makes the frequencies distinct.  Therefore the increasingly sorted minor
is positive.  If \(\pi\) sorts an arbitrary original column order, then

\[
 \operatorname {sgn}(\det H_{\rm original})=\operatorname {sgn}(\pi).
                                                                    \tag{2.8}
\]

There is no extra confluence sign.  Moreover
\(z^q e^{\beta z}=\partial_\beta^q e^{\beta z}\), so (2.5) also covers
complete polynomial towers by confluence in the frequency variable.
This statement deliberately excludes arbitrary gapped Birkhoff patterns.

## 3. Quantitative lower bound

For every unitary \(U\), \((|U_{rk}|^2)\) is doubly stochastic.  Hence

\[
 \operatorname {tr}(XUYU^*)\geq
 \min_{\sigma\in\mathfrak S_N}\sum_rX_rY_{\sigma(r)}.        \tag{3.1}
\]

Thus

\[
 \det\mathcal H\geq
 \frac{F_xF_y}{C_N}V_xV_y
 \exp\!\left(\min_\sigma\sum_rX_rY_{\sigma(r)}\right).       \tag{3.2}
\]

The minimum is the oppositely ordered scalar product.  In the present
application all \(x_s,y_c\geq0\), so the exponential is at least one.
For consecutive nonnegative centres,

\[
 V_x
 =\lambda^{\sum_{s<s'}T_sT_{s'}}
 \prod_{s<s'}(n_{s'}-n_s)^{T_sT_{s'}}
 \geq \min(1,\lambda)^{N^2/2}.                              \tag{3.3}
\]

The frequency Vandermonde also has an unconditional algebraic lower
bound.  If \(d=[\mathbb Q(\alpha):\mathbb Q]\), clear once and for all a
denominator making \(\alpha\) integral.  The nonzero integer norm of the
cleared \(u+v\alpha\), together with the \(d-1\) other conjugates, gives

\[
 |u+v\alpha|\geq
 c_\alpha(1+|u|+|v|)^{-(d-1)}.                              \tag{3.4}
\]

For frequencies from \(0\leq i,j<r\),

\[
 V_y=\prod_{c<c'}|\beta_{c'}-\beta_c|
 \geq\bigl(c_\alpha r^{-(d-1)}\bigr)^{N(N-1)/2}.             \tag{3.5}
\]

If every frequency has a polynomial tower of length \(A\), each pair in
(3.5) occurs with exponent \(A^2\).  Combining (2.5) and (3.2)--(3.5)
gives, in the simple-frequency case,

\[
 -\log\det H
 \leq \log C_N-\sum_s\log C_{T_s}
      +O_{\alpha,\lambda}(N^2\log(r+2)).                     \tag{3.6}
\]

This is a genuine lower bound at the selected real embedding; it uses
positivity rather than a product formula.

## 4. Why the scale is still too large

Suppose \(S\geq2\) is fixed and \(T_s=T\), so \(N=ST\).  The standard
Barnes-factorial asymptotic is

\[
 \log C_M=\frac12M^2\log M-\frac34M^2+O(M\log M),            \tag{4.1}
\]

and therefore

\[
 \log C_{ST}-S\log C_T
 =\frac12S(S-1)T^2\log T+O_S(T^2).                          \tag{4.2}
\]

The algebraic frequency-gap contribution in (3.6) is also pairwise.
Consequently the direct HCIZ/total-positivity certificate has scale

\[
 -\log\det H=O_{S,\alpha,\lambda}(T^2\log(T+r)),             \tag{4.3}
\]

and in the balanced box \(r^2\asymp ST\) this is \(O(T^2\log T)\).
The selected-place target isolated in Note 1663 is instead

\[
 B+q^2\log q\asymp T\log T.                                 \tag{4.4}
\]

This comparison does not assert that every actual determinant is as small
as the lower bound permits.  The HCIZ integral and the actual Vandermonde
may be much larger, and the one-centre Wronskian is a sharper extreme.  It
shows that strict positivity plus uniform algebraic separation still pays
pairwise \(N^2\)-energy and does not prove the required additive estimate.

There is a second, essential limitation.  Formula (2.5) controls a single
complete-jet minor.  In the auxiliary construction one subsequently
removes common maximal-minor content, clears boundary monomials, norms
coefficients in the relation field, and may form signed combinations of
Pluecker coordinates.  The universal factors \(V_xV_y/C_N\) are not
automatically the primitive Fitting content of that polynomial matrix.
Conversely, dividing a displayed minor by its visible Vandermonde is not
justified unless the factor is proved to divide **every** relevant maximal
minor.  Note 1662 gives the exact Fitting warning, while Note 1663 exhibits
residual Schur-type factors.  Hence positivity neither automatically
cancels the primitive/Fitting cost nor controls an arbitrary signed
combination after elimination.

The next useful theorem is therefore narrower than another nonvanishing
result: identify the primitive residual of the actual orbit-Hermite kernel
after genuine Fitting normalization, and prove that it is either one
same-sign minor or a sign-coherent positive integral with only
\(O(T\log T)\) entropy.  Strict total positivity alone does not imply this.

## Sources

Only original or authoritative sources are used for external ingredients.

* Harish-Chandra, *Differential Operators on a Semisimple Lie Algebra*,
  **American Journal of Mathematics** 79 (1957), 87--120,
  [JSTOR/DOI](https://doi.org/10.2307/2372387).
* C. Itzykson and J.-B. Zuber, *The Planar Approximation. II*,
  **Journal of Mathematical Physics** 21 (1980), 411--421,
  [DOI](https://doi.org/10.1063/1.524438).
* J. Burbea, *Total Positivity and Reproducing Kernels*, **Pacific Journal
  of Mathematics** 55 (1974), 343--359,
  [journal PDF](https://msp.org/pjm/1974/55-2/pjm-v55-n2-p04-p.pdf).
  Theorem 10 treats \(e^{z\bar t}\), including extended total positivity
  and its confluent factorial determinant.
* S. Karlin, *Total Positivity*, Vol. I, Stanford University Press, 1968,
  [bibliographic record](https://books.google.com/books?id=z-EpAQAAMAAJ).

The checker tools/check-total-positive-orbit-hermite.py verifies the
small confluence constants, sorting sign, double-confluent identity,
algebraic-gap model, and asymptotic ledger.
