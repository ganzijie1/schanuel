# Note 2243. Every Kummer ratio has an exact algebraic Cayley--Hilbert Hankel core

## 1. Algebraic truncations and a positive moment difference

Let \(0<x<1\) be algebraic and put \(\rho=1-x\in(0,1)\). Define

\[
 g_N(\rho)=\sum_{l=1}^N\frac{\rho^l}{l}.           \tag{1.1}
\]

Then \(g_N(\rho)\) is algebraic and tends to \(-\log x\). Its first
difference is the positive moment

\[
 g_{k+1}(\rho)-g_k(\rho)
 =a_k(\rho):=\frac{\rho^{k+1}}{k+1}
 =\int_0^\rho s^k\,ds.                             \tag{1.2}
\]

For a Pluecker--Kummer input \(D/V=x-1=-\rho\), the homogeneous version
of (1.1) is a polynomial in \(D,V\) with the pathwise lcm clearing of
Note 2235. Thus every quantity below is an algebraic compound coordinate
of the reference matrix after homogenization.

## 2. Exact one-border reduction

Consider

\[
 G_{m,n}(\rho)=
 \det\bigl(g_{n+i+j}(\rho)\bigr)_{0\le i,j<m}.      \tag{2.1}
\]

For \(i=m-1,m-2,\ldots,1\), replace row \(i\) by row \(i\) minus row
\(i-1\). The operation is integral unitriangular and gives

\[
 G_{m,n}(\rho)=
 \det\begin{pmatrix}
 g_n&g_{n+1}&\cdots&g_{n+m-1}\\
 a_n&a_{n+1}&\cdots&a_{n+m-1}\\
 a_{n+1}&a_{n+2}&\cdots&a_{n+m}\\
 \vdots&\vdots&&\vdots\\
 a_{n+m-2}&a_{n+m-1}&\cdots&a_{n+2m-3}
 \end{pmatrix}.                                    \tag{2.2}
\]

Thus the algebraic truncation determinant is exactly one border over a
positive Hilbert--beta Hankel block. No transcendental logarithm occurs
as a matrix entry.

## 3. Closed determinant of the internal block

For \(r\ge1\), let

\[
 H_{r,n}(\rho)
 =\det\bigl(a_{n+i+j}(\rho)\bigr)_{0\le i,j<r}.     \tag{3.1}
\]

Factoring powers of \(\rho\) and using the Cauchy determinant gives

\[
 \boxed{
 H_{r,n}(\rho)
 =\rho^{r(n+r)}
  \frac{\prod_{j=1}^{r-1}(j!)^2}
       {\prod_{i,j=0}^{r-1}(n+i+j+1)}>0.}           \tag{3.2}
\]

Equivalently, Andreief gives

\[
 H_{r,n}(\rho)=\frac1{r!}
 \int_{[0,\rho]^r}\prod_{a=1}^rs_a^n
 \Delta(s)^2\,ds_1\cdots ds_r.                    \tag{3.3}
\]

The exponent \(r(n+r)\log(1/\rho)\) and the Vandermonde integral are
quadratic when \(n\asymp r\).

For distinct selected columns \(0\le j_0<\cdots<j_{r-1}\), the same
Andreief argument inserts the Schur polynomial \(s_\lambda(s)\). Hence
every generalized minor is positive and has the additional factor
\(\rho^{|\lambda|}s_\lambda(1^r)\), exactly the structure used in Note
2212 for uniform redundant-minor bounds.

## 4. What is now parameter-dependent

For the special symmetric \(\log2\) kernel, Notes 2210--2212 obtained a
universal cleared margin \(0.1401078\ldots r^2\). Formula (3.2) works for
every algebraic Kummer ratio, but its net margin after lcm and all-place
clearing depends on \(\rho\), the center heights and the other conjugates.
It must not be replaced by the \(\log2\) constant.

The PKHA ledger must combine:

1. the exact \(\rho^{r(n+r)}\) term in (3.2);
2. the Cauchy factorial denominator and column lcms;
3. the labelled-collision gain of the reference complement;
4. the finite edge-union averaging across embeddings;
5. the shifted-Ferrers relation border, whose first nonzero derivative
   costs only \(O(r)\).

Equation (3.2) closes the internal nonvanishing and sign of the generalized
Kummer Hankel core. The remaining work is the exact normalized constant
and its local pivot-reservoir embedding.

## 5. Verification

Run `python tools/check-note2243-kummer-hilbert-hankel.py`.
