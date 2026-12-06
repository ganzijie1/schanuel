# Note 1911. The reflection-reduced Catalan \(D\)-channel has an exact factorial--Vandermonde factor

## 1. The channel and its triangular Chebyshev factor

Fix integers

\[
 C\ge g\ge1,\qquad h\ge0,
\]

and omit the harmless reflection sign from the Catalan rows:

\[
 D_d(t)=(1-t)^h t^{C-1}U_{d-1}(1/t),\qquad 1\le d\le g. \tag{1.1}
\]

Put

\[
 R_d(t)=(1-t)^h t^{C-d}.
\]

The standard expansion of \(U_{d-1}\) gives

\[
 D_d=\sum_{j=0}^{\lfloor(d-1)/2\rfloor}
 (-1)^j\binom{d-1-j}{j}2^{d-1-2j}R_{d-2j}.             \tag{1.2}
\]

In increasing \(d\), this is triangular with diagonal \(2^{d-1}\).
Consequently, for arbitrary Taylor indices \(m_1,\ldots,m_g\),

\[
 \det\bigl(B(D_dt^{m_j})\bigr)_{d,j=1}^g
 =2^{\binom g2}
 \det\bigl(B(R_dt^{m_j})\bigr)_{d,j=1}^g.              \tag{1.3}
\]

This is the exact \(D\)-channel factor predicted by the reflection
reduction in Note 1909.

## 2. Factorial normalization

Recall

\[
 B(f)=\sum_{r\ge0}(-1)^rf^{(r)}(0)
     =\int_{-\infty}^0f(t)e^t\,dt.
\]

After \(t=-y\),

\[
 B(t^mR_d)
 =(-1)^{m+C-d}\int_0^\infty
 y^{m+C-d}(1+y)^he^{-y}\,dy.                           \tag{2.1}
\]

Set

\[
 z=m+C-g
\]

and, for \(0\le k<g\), define the monic integer polynomial

\[
 F_k(z)=\sum_{\ell=0}^h\binom h\ell(z+1)_{k+\ell}.      \tag{2.2}
\]

It has degree \(h+k\).  Reversing the \(d\)-rows by \(k=g-d\) in (2.1)
gives

\[
 \int_0^\infty y^{m+C-d}(1+y)^he^{-y}\,dy
 =(m+C-g)!\,F_{g-d}(m+C-g).                            \tag{2.3}
\]

Combining the row signs, the row reversal and (1.3) proves the exact
identity

\[
 \boxed{
 \begin{aligned}
 \det\bigl(B(D_dt^{m_j})\bigr)_{d,j=1}^g
 ={}&(-1)^{\sum_jm_j+g(C+1)}2^{\binom g2}\\
 &{}\times\prod_{j=1}^g(m_j+C-g)!
 \det\bigl(F_k(m_j+C-g)\bigr)_{\substack{0\le k<g\\1\le j\le g}} .
 \end{aligned}}                                        \tag{2.4}
\]

## 3. The exact Vandermonde--Ferrers quotient

Because the \(F_k\) have integer coefficients and strictly increasing
degrees \(h,h+1,\ldots,h+g-1\), their evaluation determinant is alternating.
Hence

\[
 \det\bigl(F_k(m_j+C-g)\bigr)
 =\Delta(m)\,\mathcal S_{g,h,C}(m_1,\ldots,m_g),        \tag{3.1}
\]

where

\[
 \Delta(m)=\prod_{1\le i<j\le g}(m_j-m_i)
\]

and \(\mathcal S_{g,h,C}\) is a symmetric polynomial in
\(\mathbf Z[m_1,\ldots,m_g]\).  Its top homogeneous part is the rectangular
Schur polynomial

\[
 s_{(h^g)}(m_1,\ldots,m_g)=\prod_{j=1}^g m_j^h.         \tag{3.2}
\]

Thus \(\mathcal S\) is an inhomogeneous factorial-Schur deformation of the
rectangular Ferrers shape \((h^g)\), rather than an unspecified alternating
quotient.

For distinct nonnegative

\[
 0\le m_1<\cdots<m_g,
\]

this quotient is strictly positive.  Indeed, before factorial
normalization the absolute-value matrix in (2.1) is a moment matrix

\[
 \left(\int_0^\infty y^{C-d+m_j}(1+y)^he^{-y}\,dy\right)_{d,j}.
\]

Reverse the \(d\)-rows so that both exponent sequences increase.  Andreief's
identity represents its determinant as the integral of two generalized
Vandermonde determinants.  On
\(0<y_1<\cdots<y_g\), each is a positive Vandermonde times a Schur
polynomial.  The integral is therefore strictly positive.  In particular,

\[
 \mathcal S_{g,h,C}(m_1,\ldots,m_g)\in\mathbf Z_{>0}.   \tag{3.3}
\]

Equations (2.4) and (3.1) are the requested exact
factorial--Vandermonde--Ferrers factorization of every reduced \(D\)-minor.

## 4. Uniform two-adic lower bound

Taking \(2\)-adic valuations in (2.4), and using (3.3), gives

\[
 \begin{aligned}
 v_2\det\bigl(B(D_dt^{m_j})\bigr)
 \ge{}&\binom g2+\sum_{j=1}^g v_2((m_j+C-g)!)
       +v_2(\Delta(m)).                                 \tag{4.1}
 \end{aligned}
\]

The Vandermonde of \(g\) distinct integers is divisible by
\(\prod_{r=0}^{g-1}r!\).  Therefore

\[
 \boxed{
 v_2\det\bigl(B(D_dt^{m_j})\bigr)
 \ge \binom g2
 +\sum_{j=1}^g v_2((m_j+C-g)!)
 +\sum_{r=0}^{g-1}v_2(r!).}                            \tag{4.2}
\]

This is an all-order statement for the exact reflection-reduced \(D\)
channel.  It is substantially stronger than treating an arbitrary beta
minor: the forced Chebyshev factor alone contributes \(g(g-1)/2\), before
the column factorials and the Vandermonde are counted.

## 5. Remaining channel

The \(D\)-part of Note 1909 is now closed in every order.  What remains for
the centred split packet is the reduced

\[
 \det\bigl(A(P_dt^{m_j})\bigr)_{0\le d\le g}.
\]

Unlike \(B\), translation to the endpoint \(1\) changes
\((1-t)^h\) into a pure gamma factor but turns \(t^{m+C-d}\) into
\((1-y)^{m+C-d}\).  Its correct normalization is consequently a
Laguerre/Charlier alternant rather than the rising-factorial alternant above.

Run

    python tools/check-note1911-catalan-D-channel.py

