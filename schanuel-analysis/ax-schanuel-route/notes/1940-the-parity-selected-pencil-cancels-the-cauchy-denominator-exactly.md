# Note 1940. The parity-selected pencil cancels the Cauchy denominator exactly

## 1. The required sign is exactly the divisible sign

Recall

\[
 L=59N,\qquad g=4N,\qquad h=2N,
\]

so \(L\equiv N\pmod2\).  The original two-component matrix is

\[
 M=M^H+(-1)^{N-1}M^B=M^H-(-1)^LM^B.              \tag{1.1}
\]

In the positive bimoment representation of Note 1939, its scalar kernel
is therefore

\[
 {(xr)^L-(-1)^L\over1+xr}
 =\sum_{n=0}^{L-1}(-1)^{L-1-n}(xr)^n.             \tag{1.2}
\]

Thus the Cauchy denominator cancels identically at precisely the parity
selected by the original finite alternating sum.

## 2. Exact finite factorization

Define a \(g\)-by-\(L\) matrix \(A\), a diagonal \(L\)-by-\(L\) matrix
\(D\), and an \(L\)-by-\(g\) matrix \(B\) by

\[
 \begin{split}
 A_{k,n}&=\int_0^\infty
 x^{L+k+n}(1+x)^he^{-x}\,dx\\
 &=\sum_{\ell=0}^h\binom h\ell
 \Gamma(L+k+n+\ell+1),                            \tag{2.1}\\
 D_{n,n}&=(-1)^{L-1-n},                            \tag{2.2}
 \end{split}
\]

for \(0\le k<g\), \(0\le n<L\), and

\[
 \begin{split}
 B_{n,0}&={\Gamma(n+s+2)\over\Gamma(n+s+q+2)},\\
 B_{n,j}&={\Gamma(n+s+j+1)\over\Gamma(n+s+q+1)}
 \quad(1\le j<g),                                 \tag{2.3}
 \end{split}
\]

where \(s=7N\), \(q=52N\), and \(s+q=L\).  Equations
(1.2) and (3.1)--(3.3) of Note 1939 give the exact identity

\[
 \boxed{M=ADB.}                                    \tag{2.4}
\]

This includes the rational border column \(j=0\); no exceptional
remainder is omitted.

## 3. Relation with the original discrete packet

Put \(r=n+1\).  For \(j\ge1\), the \((k,j)\) entry of (2.4) is

\[
 \sum_{r=1}^L(-1)^{L-r}(r+s+j-1)!
 \sum_{\ell=0}^h\binom h\ell(r+L)_{k+\ell}.        \tag{3.1}
\]

For \(j=0\), it is

\[
 \sum_{r=1}^L(-1)^{L-r}{(r+s)!\over r+L}
 \sum_{\ell=0}^h\binom h\ell(r+L)_{k+\ell}.       \tag{3.2}
\]

These are exactly the adapted high-packet entries of Note 1932.  Thus
the continuous Laplace, adjoint, and bimoment transformations have
returned to the original finite packet without losing its border.

## 4. The new exact nonvanishing target

Both \(A\) and \(B\) are strictly totally positive in their natural
orders: \(A\) is a Gamma moment matrix with the positive binomial row
packet, while \(B\) is a beta moment matrix paired with the ECT column
family of Note 1939.  Hence Cauchy--Binet gives

\[
 \det M=\sum_{|R|=g}(-1)^{g(L-1)-\sum_{n\in R}n}
 \det A[:,R]\det B[R,:],                           \tag{4.1}
\]

with every amplitude strictly positive.  The remaining theorem is now
exactly the noncancellation of this finite alternating positive sum.

This factorization is preferable to a full generalized-spectrum bound:
it asks only for the single parity value actually present in the
construction.  The next step is to compute the beta minors in (4.1) as
factorial-Schur products and combine their adjacent-particle ratios with
the two reverse eliminations already proved in Notes 1930--1931.

Run

    python tools/check-note1940-finite-adb-factorization.py

