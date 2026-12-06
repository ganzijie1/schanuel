# Note 1701. Confluent HCIZ conditions the lowest-frequency chart

## 1. Result

Let the fixed positive nodes be \(x_1,\ldots,x_S\), with distinct
logarithms \(z_n=\log x_n\), and take Euler jets of orders
\(0,\ldots,T-1\) at every node.  Put \(N=ST\) and

\[
 A_{(n,q),\beta}=\beta^q e^{z_n\beta}=\beta^q x_n^\beta.
                                                                    \tag{1.1}
\]

Order the economical frequencies at the selected real embedding and let

\[
 B_0=\{\beta_1<\cdots<\beta_N\},\qquad
 e>\beta_N.                                                       \tag{1.2}
\]

For \(b=\beta_k\), write \(B'=B_0-b+e\), in increasing order.  Then

\[
 \boxed{
 \left|\frac{D_{B'}}{D_{B_0}}\right|
 \leq
 \prod_{j\ne k}\frac{|e-\beta_j|}{|b-\beta_j|}
 \exp\{(e-b)z_+\},
 \qquad z_+=\max_n z_n.}                                       \tag{1.3}
\]

If the nodes are first rescaled so that \(\min z_n=0\), the exponential
term is \(\exp((e-b)\operatorname{diam}z)\); undoing the common scaling
contributes exactly the expected factor
\(\exp((e-b)\min z_n)\).  Thus (1.3) is invariantly the upper endpoint
bound, not an illicit deletion of the common-translation term.

For the economical packet \(i+j\alpha\), \(0\leq i,j<r\), assume

\[
 |\beta-\beta'|\geq r^{-C_\alpha},\qquad
 |\beta|\leq C_\alpha r.                                      \tag{1.4}
\]

Then, uniformly in \(b\in B_0\) and \(e\notin B_0\),

\[
 \log^+\left|\frac{D_{B_0-b+e}}{D_{B_0}}\right|
 \leq C_\alpha N\log(r+2)+O(r\max_n|z_n|).                    \tag{1.5}
\]

Since \(r=O(\sqrt T)\), \(N=ST\), and the nodes are fixed when \(T\)
grows,

\[
 \boxed{\qquad \log^+\rho_{B_0}=O_{S,\alpha,x}(T\log T).\qquad} \tag{1.6}
\]

This proves the fixed lowest-base conditioning target (3.6) of Note
1699 at the selected real place.

## 2. Distinct-row HCIZ ratio

First take distinct real row parameters
\(t_1<\cdots<t_N\).  For ordered distinct frequencies
\(\boldsymbol\beta\), write

\[
 E(\mathbf t,\boldsymbol\beta)
 =\det(e^{t_i\beta_j}).                                        \tag{2.1}
\]

The HCIZ identity has the positive form

\[
 E(\mathbf t,\boldsymbol\beta)
 =\frac{\Delta(\mathbf t)\Delta(\boldsymbol\beta)}{G_N}
 H(\mathbf t,\boldsymbol\beta),
\quad
 H=\int_{U(N)}e^{\operatorname{tr}(TUBU^*)}dU.                 \tag{2.2}
\]

The function \(H\) is symmetric in the frequency coordinates, so a
replacement may be followed along the straight path which changes the
labelled coordinate \(b\) into \(e\), even when that path crosses other
frequencies.  Differentiating under the compact integral gives

\[
 \partial_{\beta_k}\log H
 =\mathbb E_{\mathbf t,\boldsymbol\beta}(U^*TU)_{kk}
 \in[t_1,t_N].                                                  \tag{2.3}
\]

Consequently, for \(e>b\),

\[
 \frac{H(\mathbf t,B')}{H(\mathbf t,B_0)}
 \leq e^{(e-b)t_N}.                                             \tag{2.4}
\]

The frequency Vandermonde ratio is exactly

\[
 \frac{\Delta(B')}{\Delta(B_0)}
 =\prod_{j\ne k}\frac{|e-\beta_j|}{|b-\beta_j|}.              \tag{2.5}
\]

The row Vandermonde and \(G_N\) cancel.  Equations (2.2)--(2.5) prove
(1.3) for distinct rows.

The common-translation check is important.  Replacing
\(t_i\) by \(t_i-c\) changes

\[
 H(\mathbf t,\boldsymbol\beta)
 =e^{c\sum_j\beta_j}H(\mathbf t-c\mathbf1,\boldsymbol\beta),   \tag{2.6}
\]

so its replacement ratio acquires \(e^{c(e-b)}\).  Taking
\(c=t_1\) gives the interval-gradient cost
\((e-b)(t_N-t_1)\) plus precisely the translation factor
\((e-b)t_1\), recovering (2.4).

## 3. Confluent Euler jets

After a common row permutation, harmless in every determinant ratio,
assume (z_1<\cdots<z_S).  Thus the distinct approximating row
parameters below can be put in the increasing order required in
Section 2 without changing either side of the replacement estimate.

For each node choose distinct fixed offsets
\(\xi_0<\cdots<\xi_{T-1}\), and set

\[
 t_{n,q}(\varepsilon)=z_n+\varepsilon\xi_q.                    \tag{3.1}
\]

For sufficiently small \(\varepsilon>0\), all these rows are distinct
and retain the chosen node-block order.  Taylor expansion within each
block gives

\[
 \frac{E(\mathbf t(\varepsilon),\boldsymbol\beta)}
 {\varepsilon^{S\binom T2}\prod_n\Delta(\boldsymbol\xi)}
 \longrightarrow
 \det\left(\frac{\beta_j^q}{q!}e^{z_n\beta_j}\right)_{(n,q),j}.
                                                                    \tag{3.2}
\]

The powers of \(\varepsilon\), offset Vandermondes, row sorting sign,
and jet factorials depend only on the rows.  They cancel between
\(B_0\) and \(B'\).  Inequality (2.4) is uniform as
\(\varepsilon\to0\), with
\(t_N(\varepsilon)\to\max z_n\).  Taking the ratio limit in (2.2)
therefore proves (1.3) for the raw Euler-jet determinant (1.1).

No positivity is lost at collision: the limiting confluent alternants
are nonzero by ECT, so the denominator ratio has a finite nonzero limit.

## 4. Arithmetic frequency gaps

For \(\beta=i+j\alpha\), a difference is

\[
 (i-i')+(j-j')\alpha.                                         \tag{4.1}
\]

If \(\alpha\) is a fixed algebraic irrational, the elementary algebraic
Liouville bound already gives (1.4), with a constant depending on its
degree and height.  In the logarithmic formulation
\(\alpha=\log\theta/\log b\), a nonzero difference is

\[
 \frac{\log(b^{i-i'}\theta^{j-j'})}{\log b}.                   \tag{4.2}
\]

For fixed algebraic \(b,\theta\), the standard lower bound for a nonzero
linear form in two logarithms again gives
\(-\log|\beta-\beta'|=O(\log r)\).  Multiplicative dependence would
create an exact collision and must already be excluded when forming the
distinct economical packet.

Both numerator and inverse denominator in every factor of (2.5) thus
have logarithm \(O_\alpha(\log r)\).  There are exactly \(N-1\) factors,
not \(\binom N2\).  This proves the main term in (1.5).

For orbit nodes \(x_n=b^n\), after sorting if necessary,

\[
 \max z_n-\min z_n=(S-1)|\log b|.                              \tag{4.3}
\]

Also \(|e-b|=O(r)\), so the HCIZ contribution is only \(O_S(r)\),
strictly below the \(O(N\log r)\) frequency-gap ledger.

## 5. Polynomial-pivot normalisation

The chart determinant in Note 1699 is the raw Hermite determinant
(1.1), so integer economical frequencies cause no singularity in this
proof.  In particular, (1.3) does not divide by

\[
 P_N(\beta)=\prod_{p=0}^{N-1}(\beta-p).                         \tag{5.1}
\]

If a separate residual calculation normalises two noninteger columns by
\(P_N\), a replacement ratio gains

\[
 \left|\frac{P_N(b)}{P_N(e)}\right|.                            \tag{5.2}
\]

Under the same polynomial gap and range assumptions,

\[
 \left|\log\left|\frac{P_N(b)}{P_N(e)}\right|\right|
 \leq O_\alpha(N\log(T+2)).                                    \tag{5.3}
\]

Thus this normalisation does not exceed the target scale when it is
defined.  On integer columns both numerator and the normalised residual
description require removable confluent limits; one should instead use
the raw determinant theorem above.  The overlap with the polynomial
pivot therefore blocks a naive extra-column interpretation, as Note 1699
states, but it does not block the conditioning estimate (1.6).

## 6. What is now closed and what is not

The selected-place norm comparison in the lowest chart now satisfies

\[
 \|c\|_\infty
 \leq\exp\{O_{S,\alpha,x}(T\log T)\}\|c_{E_0}\|_\infty.        \tag{6.1}
\]

This removes the fixed-base conditioning gap from Note 1699.  It does
not lower-bound

\[
 vc=\sum_{e\in E_0}c_eR_e^{B_0};                               \tag{6.2}
\]

because the coefficients can cancel.  Nor does it by itself transfer
the polynomial-pivot Stieltjes representation of Note 1694 to the raw
terminal residuals \(R_e^{B_0}\).  Note 1702 now supplies their
individual lower bounds.  The remaining issue is therefore the
low-height linear-form/cancellation problem, not Pluecker conditioning
or the size of an individual raw residual.

## 7. Checks

`tools/check-confluent-hciz-conditioning.py` verifies the exact frequency
Vandermonde replacement ratio, the HCIZ gradient interval numerically,
convergence of distinct-row ratios to Euler-jet determinant ratios, the
column-order sign, and the polynomial-pivot factor ledger in finite
examples.
