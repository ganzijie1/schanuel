# Note 1978. Defect partitions give a terminating matrix `3F3`

## 1. From particles to defects

Start with the signed generalized-Hahn weight

\[
 a_k=(-1)^k{n\choose k}^2K^{\underline k}{B-k\over B},
 \qquad 0\le k\le n,                              \tag{1.1}
\]

and its order-\(d\) Andreief sum

\[
 H_d=\sum_{0\le k_1<\cdots<k_d\le n}
 \Delta(k)^2\prod_{i=1}^da_{k_i}.                 \tag{1.2}
\]

Put \(r=n-k\), \(A=K-n+1\), and \(D=B-n\).  Then

\[
 K^{\underline{n-r}}={K^{\underline n}\over(A)^{\overline r}},
 \qquad B-k=D+r,                                  \tag{1.3}
\]

so, apart from the common factor

\[
 \left((-1)^n{K^{\underline n}\over B}\right)^d,
\]

the defect weight is exactly

\[
 (-1)^r{n\choose r}^2{D+r\over(A)^{\overline r}}. \tag{1.4}
\]

This records explicitly both factors requested by the defect approach:
\({n\choose r}^2\) and \((B-n+r)/(K-n+1)^{\overline r}\).

## 2. Strict defects are partitions

Order the defects increasingly and write

\[
 r_i=\lambda_{d+1-i}+i-1,
 \qquad 1\le i\le d,                              \tag{2.1}
\]

where

\[
 (n-d+1)^d\supseteq\lambda_1\ge\cdots\ge\lambda_d\ge0.
\]

The Weyl dimension formula gives

\[
 \boxed{{\Delta(r_1,\ldots,r_d)\over\Delta(0,1,\ldots,d-1)}
 =s_\lambda(1^d).}                                \tag{2.2}
\]

Let \(G_d\) be the single summand of (1.2) belonging to the ground defects
\((0,1,\ldots,d-1)\), equivalently the top particles
\((n-d+1,\ldots,n)\).  Row-by-row division by this summand gives

\[
\boxed{
 {H_d\over G_d}=
 \sum_{\lambda\subseteq(n-d+1)^d}(-1)^{|\lambda|}
 s_\lambda(1^d)^2
 {(-n+d-1)_\lambda^2(B-n+d)_\lambda\over
  (d)_\lambda^2(B-n+d-1)_\lambda(K-n+d)_\lambda}.}            \tag{2.3}
\]

Here the generalized Pochhammer symbol is

\[
 (c)_\lambda=\prod_{j=1}^d(c-j+1)_{\lambda_j}.    \tag{2.4}
\]

Formula (2.3) is exact for every \(d\), not just \(d=4\).  Its ground term
is one, and termination is enforced by
\(-n+d-1=-(n-d+1)\).

## 3. Matrix-hypergeometric identification

Use the Schur normalization

\[
 {}_pF_q^{(1)}(\mathbf a;\mathbf b;X)
 =\sum_\lambda{(a_1)_\lambda\cdots(a_p)_\lambda\over
 (b_1)_\lambda\cdots(b_q)_\lambda}
 {s_\lambda(X)\over h_\lambda},                  \tag{3.1}
\]

where \(h_\lambda\) is the hook product.  Since

\[
 s_\lambda(1^d)={(d)_\lambda\over h_\lambda},
 \qquad s_\lambda(-I_d)=(-1)^{|\lambda|}s_\lambda(1^d),
\]

(2.3) is precisely

\[
\boxed{
 {H_d\over G_d}={}_3F_3^{(1)}\!\left(
 \begin{matrix}-m,-m,D+d\\ d,D+d-1,K-n+d\end{matrix};-I_d
 \right),\quad m=n-d+1.}                          \tag{3.2}
\]

Thus the defect change has not merely renamed the Andreief sum: it identifies
one terminating matrix-argument hypergeometric value with a rectangular
partition cutoff.

## 4. What the large parameter chamber buys

In the application

\[
 {K\over n}\ge16.5,
 \qquad {B\over n}\ge29.5.                        \tag{4.1}
\]

In particular \(K-n>0\) and \(D=B-n>0\).  Let \(X\) have the complex
matrix-beta distribution on \(0<X<I_d\) with parameters \((d,K-n)\).  Its
Schur moments are

\[
 {\mathbb E\,s_\lambda(X)\over s_\lambda(1^d)}
 ={(d)_\lambda\over(K-n+d)_\lambda}.              \tag{4.2}
\]

Coefficient comparison in (3.2) therefore gives the positive-measure
integral reduction

\[
\boxed{
 {H_d\over G_d}=\mathbb E_X\,
 {}_3F_3^{(1)}\!\left(
 \begin{matrix}-m,-m,D+d\\d,d,D+d-1\end{matrix};-X
 \right).}                                        \tag{4.3}
\]

The large \(K/n\) ratio makes this beta measure very concentrated near zero,
and the large \(B/n\) ratio makes the contiguous multiplier

\[
 {(D+d)_\lambda\over(D+d-1)_\lambda}
 =\prod_{j=1}^d{D+d-j+\lambda_j\over D+d-j}        \tag{4.4}
\]

positive and close to one.  These facts are rigorous.  They do not make the
integrand in (4.3) pointwise positive.

## 5. Euler and Pfaff do not yet produce a positive expansion

The classical matrix Euler--Pfaff transformations act directly on a
\({}_2F_1^{(1)}\).  Expression (3.2) is a \({}_3F_3^{(1)}\), with two
independent extra denominator multipliers.  Even if one temporarily removes
those multipliers and applies Pfaff to the core

\[
 {}_2F_1^{(1)}(-m,-m;c;-X),
\]

the result has the form

\[
 \det(I+X)^m,{}_2F_1^{(1)}
 \left(-m,c+m;c;X(I+X)^{-1}\right).                \tag{5.1}
\]

The transformed matrix argument is positive, but the surviving
\((-m)_\lambda\) still contributes \((-1)^{|\lambda|}\).  Thus (5.1) is not
a termwise positive Schur expansion.  Euler's alternative replaces both
negative parameters by positive ones but retains the negative matrix
argument, producing the same sign obstruction in another place.

Moreover, the ratio (4.4) depends on the individual rows of \(\lambda\), not
only on \(|\lambda|\); it is a Sekiguchi/Capelli-type spectral multiplier,
not a scalar Euler derivative that can simply be pulled outside.

Therefore no Euler or Pfaff transformation presently yields the requested
positive representation, even in the strong chamber (4.1).  The valid new
output is (2.3)--(4.3): an exact Schur sum and a positive matrix-beta average
of a smaller-parameter terminating kernel.  A completion would require one
of the following genuinely new inputs:

1. prove the integrand in (4.3) positive on \(0<X<I_d\) by a matrix-Jacobi
   argument;
2. find a quadratic or complementary-partition transformation that removes
   the last \((-m)_\lambda\) sign; or
3. pair odd and even partitions in (2.3) using the quantitative parameter
   gaps in (4.1).

For \(d=4\), this is now a sharply specified matrix-polynomial positivity
problem rather than the previously false two-variable coefficient cone.
