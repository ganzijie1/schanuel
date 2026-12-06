# Note 1936. The low Gamma component is uniformly small on the whole rational row space

## 1. The common rational row space

Every component row in Note 1934 lies in

\[
 \mathcal R_M=\left\{P((1+x)^{-1}):\deg P\le M\right\},
 \qquad M=6N.
\]

For \(f(x)=P((1+x)^{-1})\), write

\[
 f(x)={Q(x)\over(1+x)^M},\qquad\deg Q\le M.
\]

The high and low component norms are

\[
 \|f\|_H^2=\int_0^\infty
 {e^{-x}x^\alpha\over1+x}f(x)^2dx,
 \qquad
 \|f\|_B^2=\int_0^\infty
 {e^{-x}x^\beta\over1+x}f(x)^2dx,                   \tag{1.1}
\]

with

\[
 \alpha=66N+1,qquad\beta=7N+1,qquad\alpha-\beta=59N.
\]

## 2. A uniform operator bound

Use the ordinary \(x^\alpha e^{-x}\) Laguerre norm of \(Q\).  With
\(R_{\alpha,M}\) as in Note 1933, Jensen gives

\[
 \|f\|_H^2
 \ge {\|Q\|_\alpha^2\over
 (1+R_{\alpha,M})^{2M+1}}.                           \tag{2.1}
\]

Dropping the denominator in the low norm and applying the same Laguerre
kernel estimate gives

\[
 \|f\|_B^2\le\eta_{\alpha,\beta,M}\|Q\|_\alpha^2,
\]

where \(\eta\) is the explicit sum (2.4) of Note 1933.  Hence

\[
 \boxed{\|f\|_B^2\le\varepsilon_N\|f\|_H^2,
 \quad
 \varepsilon_N=(1+R_{\alpha,M})^{2M+1}
                  \eta_{\alpha,\beta,M}.}           \tag{2.2}
\]

This controls the full rational row space, not merely individual matrix
entries.

## 3. The change between the two component coefficient triangles

Let \(T_a\) be the lower Toeplitz matrix with symbol
\((1-z)^{-a}\).  The explicit coefficients of Note 1934 give

\[
 R_{2L}=R_L T_L,
 \qquad T_L^{-1}\ \text{has symbol}\ (1-z)^L.       \tag{3.1}
\]

On degrees at most \(M\), the absolute row-sum norm of the inverse is at
most

\[
 K_N=\sum_{q=0}^{M}\binom Lq
 \le(M+1)\binom LM.                                  \tag{3.2}
\]

The factorial gap is much stronger than this *coefficient-norm ledger*.
Using \(1+R_{\alpha,M}<225N\) in (2.2), exact evaluation at \(N=1,2\)
gives

\[
 \boxed{K_N^2\varepsilon_N<1}                       \tag{3.3}
\]

at those two scales (the left side is respectively less than
\(1.12\cdot10^{-35}\) and \(4.91\cdot10^{-98}\)).  Here is an elementary
all-scale proof.  For \(N\ge3\),

\[
 \begin{split}
 K_N&\le(6N+1)(e59/6)^{6N},\\
 \eta_{\alpha,\beta,M}
 &\le(7N+2)^{-59N}(6N+1)2^{72N+1}
                   (11/9)^{7N+2}.
 \end{split}                                                   \tag{3.4}
\]

Consequently

\[
 K_N^2\varepsilon_N
 \le C_0N^4(C_1/N^{47})^N=:F_N,                              \tag{3.5}
\]

where

\[
 C_0=(19/3)^3\,225\,2(11/9)^2,
 \quad
 C_1={(e59/6)^{12}225^{12}2^{72}(11/9)^7\over7^{59}}.
\]

Direct interval evaluation gives \(F_3<1.55\cdot10^{-7}\).  Moreover

\[
 {F_{N+1}\over F_N}
 \le {C_1(4/3)^4\over4^{47}}<1\qquad(N\ge3).                 \tag{3.6}
\]

Thus the boxed inequality holds for every \(N\ge1\), and decreases
superexponentially.

Equation (2.2) is the genuine whole-space \(L^2\) smallness estimate for
the low Gamma channel.  Equations (3.2)--(3.6) separately show that its
factorial margin survives the *formal coefficient* connection cost.
They must not be read as an \(L^2\)-operator estimate for \(T_L^{-1}\):
that requires a conditioning/angle bound for the chosen high-component
basis.  Nor do these estimates yet incorporate the rational border
column.  Those are now the two exact remaining tasks.

Run

    python tools/check-note1936-rational-row-space-domination.py
