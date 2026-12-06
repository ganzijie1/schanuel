# The hyperbolic Chebyshev polarization installs the Catalan rows, but the raw border is not small

Note 2167's isotropic two-sheet form is the surviving exact `e+pi`
architecture: its period coefficient is rank one, while its rational second
sheet is signed.  Note 2179 only tested row-weighted monomial Hankel blocks.
Here the genuine Catalan `P/D` rows are installed into the two sheets.

## 1. An exact oriented Chebyshev collapse

Let
\[
 E(x)=(1-x)^h x^{C-1},\qquad m_r=r-g,
\]
and define the oriented rows
\[
 P_r=E\,T_{|m_r|}(1/x),\qquad
 D_r=\operatorname {sgn}(m_r)E\,U_{|m_r|-1}(1/x),              \tag{1}
\]
with `D_g=0`.  Take `C` large enough that these are integral
polynomials.  The hyperbolic Chebyshev identity
\[
 T_a(u)T_b(u)-(u^2-1)U_{a-1}(u)U_{b-1}(u)=T_{a-b}(u)
\]
with the orientation signs included gives
\[
 \boxed{
 P_rP_k-\frac{1-x^2}{x^2}D_rD_k
 =E(x)^2T_{|m_r-m_k|}(1/x).}                           \tag{2}
\]
This is exactly the desired two-sheet cancellation: two high-degree
products collapse to a difference-index kernel.  Since every `D_r` is
divisible by `x`, no rational function is being smuggled into (2).

## 2. Installation in the exact period lattice

Retain
\[
 q_*(x)=x(x^4-x^3+2x^2-2x+1),\qquad
 I(x)=x(x-1)(1+x^2)^2.
\]
For rational boundary vectors `alpha,beta`, use Note 2167's vector
polynomials
\[
 \begin{aligned}
 {\bf q}_r&=(\alpha_rq_*+IP_r,\ I D_r/x),\\
 {\bf r}_k&=(-I(1-x^2)D_k/x,\ \beta_kq_*+IP_k).
 \end{aligned}                                                 \tag{3}
\]
Both components lie in the product-compatible period space.  The isotropic
pairing has polynomial argument
\[
 \begin{aligned}
 f_{rk}={}&\alpha_r\beta_kq_*^2
 +\alpha_rq_*IP_k+\beta_kq_*IP_r\\
 &+I^2E^2T_{|m_r-m_k|}(1/x).                         \tag{4}
 \end{aligned}
\]
Consequently
\[
 \Phi(f_{rk})=\alpha_r\beta_k(e+\pi)+c_{rk},
 \qquad c_{rk}\in\mathbb Q.                         \tag{5}
\]
The coefficient matrix of `e+pi` remains the outer product
`alpha beta^t`; every square determinant is therefore an affine linear
form, and Note 2178 says a hypothetical rational denominator is paid only
once per determinant.  Unlike the unit-alternating toy packet, the
diagonal of the core in (4) is `I^2E^2`, so no positive-density set of rows
is killed.

For fixed `x`, the last kernel is a rank-two hyperbolic polarization
(`cosh((r-k)t)`), but integration over `x` need not have bounded rank.  It
is a signed Toeplitz-type continuous superposition, not the positive Gram
packet excluded by Note 2161.

## 3. The unfiltered packet is still on the wrong side

Exact primitive scans used `h=1`, `C=n+g+1`, consecutive centered rows,
and both a one-hot and an all-ones rank-one border.  For every order
`2 <= n <= 5` the affine determinant is nonzero, but
\[
 \left|-B_n/A_n-(e+\pi)\right|>4
\]
and
\[
 \frac{\log|A_n(e+\pi)+B_n|}
        {\log\max(|A_n|,|B_n|)}>1.                    \tag{6}
\]
Thus (2) solves the structural installation and rank-loss problem, but the
raw consecutive border has no analytic smallness.  The cancellation is
algebraic rather than a Padé approximation to `e+pi`.

The next packet should keep (2)--(5) and apply the one-jump redundant beta
columns of Note 2075 (or the contact-tail gauge of Note 2143) to the
*difference-index core*.  That is a narrower target than searching arbitrary
four-polynomial families: the rank-one period border and exact Chebyshev
collapse are already fixed, while the remaining freedom is a labelled
column filter whose finite-place cost is explicit.

Checker: `tools/check-note2299-hyperbolic-chebyshev-two-sheet.py`.
