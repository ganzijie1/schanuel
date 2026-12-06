# Note 1677. Quantitative normalized \(D\)-minors cost only linear \(T\) at two centres

## 1. The quantity being bounded

Put

\[
 D_n(\beta)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta,
 \qquad c_N(\beta)=\binom{\beta}{N},\qquad N=ST,
\]

and \(M_{n,j}=D_n(\beta_j)/c_N(\beta_j)\).  This note gives honest
lower bounds for the real number \(\det M\), not merely its sign.  Write

\[
 p_j=\beta_j-N,qquad
 H=\max(|\log x_1|,|\log x_S|),qquad
 P=\sum_j|p_j|.
\]

The estimates below are deliberately coarse.  Their purpose is to decide
whether positivity itself hides a quadratic loss in \(T\).

## 2. Two centres: a concentration-window bound for every \(T\)

Let \(S=2\), \(R=x_2-x_1>0\), and let \(t\) have the
\({\rm Beta}(T,T)\) law.  With \(L(t)=x_1+Rt\),

\[
 M_{1,j}=2\mathbf E((1-t)L(t)^{p_j}),\qquad
 M_{2,j}=2\mathbf E(tL(t)^{p_j}).                         \tag{2.1}
\]

For \(p_1<p_2\), Andreief on \(t_1<t_2\) gives

\[
 \det M=4\int_{t_1<t_2}(t_2-t_1)
 \det\begin{pmatrix}L_1^{p_1}&L_1^{p_2}\\
                     L_2^{p_1}&L_2^{p_2}\end{pmatrix}
 \,d\mu_T(t_1)d\mu_T(t_2).                              \tag{2.2}
\]

Take the two concentration windows

\[
 I_-=[\tfrac12-\tfrac1{4\sqrt T},\tfrac12-\tfrac1{8\sqrt T}],
 \qquad
 I_+=[\tfrac12+\tfrac1{8\sqrt T},\tfrac12+\tfrac1{4\sqrt T}]. \tag{2.3}
\]

Wallis' bound gives \(f_T(1/2)\geq\sqrt T\) for the beta density.  On
both intervals

\[
 {f_T(t)\over f_T(1/2)}=(1-4(t-1/2)^2)^{T-1}\geq {3\over4},
\]

so \(\mu_T(I_\pm)\geq3/32\).  Moreover
\(t_2-t_1\geq1/(4\sqrt T)\).  If

\[
 u={ (p_2-p_1)R\over4x_2\sqrt T},
 \qquad \phi(u)=1-e^{-u},
\]

then \(\log(L_2/L_1)\geq R/(4x_2\sqrt T)\), and therefore

\[
 \boxed{
 \det M\geq {9\over1024\sqrt T}
 e^{-H(|p_1|+|p_2|)}\phi(u).}                             \tag{2.4}
\]

Since \(1-e^{-u}\geq u/(1+u)\), this implies

\[
 -\log\det M\leq H(|p_1|+|p_2|)+\tfrac12\log T
 +\log{1024\over9}
 +\log\left(1+{4x_2\sqrt T\over(p_2-p_1)R}\right).       \tag{2.5}
\]

In particular, if \(H,R^{-1},x_2\), and the inverse frequency gap have
at most polynomial size and \(|p_j|=O(T)\), then

\[
                    -\log\det M=O(T+\log T).              \tag{2.6}
\]

Thus the all-\(T\), two-centre normalized determinant has no intrinsic
\(T^2\log T\) loss.  The factor \(e^{-O(T)}\) is exactly the expected
cost of \(L^{-2T}\); beta concentration contributes only powers of \(T\).

There is a useful general-\(S\) explanation for this scale.  In the
Dirichlet integral the exponential phase is

\[
 \Phi(u)=\sum_{m=1}^S\log u_m-S\log\left(\sum_mx_mu_m\right).
\]

Writing \(w_m=x_mu_m/(\sum_i x_iu_i)\) shows exactly that

\[
 e^{\Phi(u)}={\prod_m w_m\over\prod_mx_m}
 \leq {S^{-S}\over\prod_mx_m},                             \tag{2.7}
\]

with a unique maximizer \(w_m=1/S\), equivalently
\(u_m\propto x_m^{-1}\).  Thus fixed-\(S\) Laplace asymptotics naturally
have an \(e^{-C_ST}\) scale.  The leading amplitudes are rank one across
the distinguished-centre index, so a determinant requires higher
Gaussian moments; proving that their first nonzero coefficient is a node
factor times \(\Delta(\beta)\) would extend (2.6) to fixed \(S\).  That
noncancellation theorem is not supplied here.

## 3. A three-frequency exponential-Vandermonde bound

For use at three centres, let \(0<\ell_1<\ell_2<\ell_3\) and
\(p_1<p_2<p_3\).  The HCIZ identity, after translating both ordered
triples to start at zero, gives the elementary lower bound

\[
 \det(\ell_a^{p_j})_{a,j=1}^3
 \geq {1\over2}e^{-7HP}\,\Delta(p)\,\Delta(\log\ell),     \tag{3.1}
\]

where \(H\geq\max_a|\log\ell_a|\) and

\[
 \Delta(p)=\prod_{i<j}(p_j-p_i).
\]

The constant \(7\) merely bounds the two translation factors; it is not
optimized.  If \(\ell(z)=x_1+(x_3-x_1)z\), then

\[
 \Delta(\log\ell(z_a))
 \geq\left({x_3-x_1\over x_3}\right)^3\Delta(z).          \tag{3.2}
\]

## 4. Three centres, \(T=1\): an explicit positive box

Normalize the knots to \(0<c<1\), where

\[
 c={x_2-x_1\over x_3-x_1}.
\]

For the conditional barycentric functions and spline density of Note
1673, choose

\[
 I_1=[c/8,c/4],\quad I_2=[3c/8,c/2],\quad
 I_3=[c+(1-c)/4,c+(1-c)/2].                               \tag{4.1}
\]

On this box, the exact crossing formula gives

\[
 \det(h_n(z_a))\geq {1\over64},\qquad
 \prod_a\rho_1(z_a)\geq {3\over16},\qquad
 \Delta(z)\geq {c\over128}.                              \tag{4.2}
\]

Its volume is \(c^2(1-c)/256\).  Conditional Andreief and (3.1)--(3.2)
therefore give, with \(p_j=\beta_j-3\),

\[
 \boxed{
 \det M\geq {81\over67108864}\,
 c^3(1-c)\left({x_3-x_1\over x_3}\right)^3
 e^{-7HP}\Delta(p).}                                     \tag{4.3}
\]

This is a uniform quantitative theorem, not just the finite exact values
of Note 1671.

## 5. Three centres, \(T=2\): a local strict-TP box

Now choose three intervals wholly to the left of the middle knot,

\[
 I_1=[c/8,c/6],\quad I_2=[c/3,3c/8],\quad
 I_3=[2c/3,3c/4].                                         \tag{5.1}
\]

Their volume is \(c^3/6912\), and

\[
 \Delta(z)\geq {7c^3\over288}.                            \tag{5.2}
\]

The local determinant formula in Note 1673 and

\[
 \rho_2(z)={10z^3\{2c-(1+c)z\}\over c^3}\qquad(0<z<c)
\]

give on this box

\[
 \det(h_n(z_a))\geq {7c(1-c)\over5760},\qquad
 \rho_2(z_a)\geq {5c\over512}.                            \tag{5.3}
\]

Consequently, for \(p_j=\beta_j-6\),

\[
 \boxed{
 \det M\geq C_2\,c^{10}(1-c)
 \left({x_3-x_1\over x_3}\right)^3
 e^{-7HP}\Delta(p),}                                     \tag{5.4}
\]

where the completely explicit constant is

\[
 C_2={27\cdot875\cdot7\over
 6912\cdot5760\cdot512^3\cdot576}>0.                     \tag{5.5}
\]

Equations (4.3) and (5.4) show that the proved three-centre cases lose
only logarithms of the node and frequency gaps.  Since \(T=1,2\) here,
they do not by themselves establish any all-\(T\) asymptotic statement.

## 6. Normalized determinant is not yet the primitive numerator

Three objects must remain distinct.

1. **Normalized analytic determinant.**  The bounds above concern
   \(\det(D_n(\beta_j)/c_N(\beta_j))\).  At two centres its negative
   logarithm is \(O(T+\log T)\) in the natural range.
2. **Visible confluent factors.**  Re-inserting \(c_N(\beta_j)\) costs
   \(O_S(T\log T)\) for fixed-degree algebraic frequencies of controlled
   height.  The polynomial-pivot confluent Vandermonde, however, contains
   node-gap powers of order \(T^2\).  The divided differences already
   quotient by those factors, and the probabilistic estimate proves that
   they cancel analytically against equally large numerator terms.
3. **Primitive/Fitting numerator.**  Integral saturation may remove a
   common divisor from all Schur minors.  No theorem yet identifies that
   divisor with precisely the visible pivot factors or controls its value
   at the selected embedding.  Therefore (2.4) cannot simply be renamed
   a primitive selected-place bound.

The quantitative verdict is nonetheless useful: positivity and
concentration do **not** force the feared quadratic loss.  The remaining
quadratic obstruction is arithmetic normalization (and, beyond the first
layer, the iterated Schur tower), not the size of the normalized real
\(D\)-minor itself.  This note does not prove the anchored Gel'fond
statement or Schanuel's conjecture.

`tools/check-quantitative-normalized-d-lower-bound.py` verifies the beta
window, all three-centre box constants, the two spline densities, and
numerically stress-tests (2.4) against direct quadrature.
