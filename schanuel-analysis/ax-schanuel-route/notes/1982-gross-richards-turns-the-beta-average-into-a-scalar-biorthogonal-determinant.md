# Note 1982. Gross--Richards turns the beta average into a scalar biorthogonal determinant

## 1. The scalar terminating function

Keep the notation of Notes 1978--1979:

\[
 m=n-d+1,\qquad D=B-n,
\]

and

\[
 \Phi(X)={}_3F_3^{(1)}\!\left(
 \begin{matrix}-m,-m,D+d\\d,d,D+d-1\end{matrix};-X\right).
                                                               \tag{1.1}
\]

After the uniform Gross--Richards parameter shift by \(d-1\), all scalar
columns come from the single terminating polynomial

\[
 \boxed{f(z)={}_3F_3\!\left(
 \begin{matrix}-n,-n,D+1\\1,1,D\end{matrix};z\right).}         \tag{1.2}
\]

Write

\[
 g_j(z)=z^{j-1}f^{(j-1)}(z),\qquad1\le j\le d.                 \tag{1.3}
\]

The exact positive normalization is

\[
 C_{n,D,d}=\prod_{r=0}^{d-1}
 { (r!)^2(D)_r\over(-n)_r^2(D+1)_r}>0.                         \tag{1.4}
\]

## 2. Exact Gross--Richards determinant

Let \(x_1,\ldots,x_d\) be distinct eigenvalues of \(X\), and put
\(z_i=-x_i\).  Then

\[
 \boxed{
 \Phi(X)=C_{n,D,d}
 {\det[g_j(z_i)]_{i,j=1}^d\over\Delta(z_1,\ldots,z_d)}.}       \tag{2.1}
\]

This can be derived directly without invoking an analytic continuation.
Set \(\ell_j=\lambda_j+d-j\).  The hook identity

\[
 h_\lambda={\prod_j\ell_j!\over\Delta(\ell)}                  \tag{2.2}
\]

factorizes every Schur coefficient into \(\Delta(\ell)\) times one scalar
weight.  Cauchy--Binet then sums the strictly ordered \(\ell_j\)'s and gives
(2.1).  Thus (2.1) remains valid at the terminating negative-integer
parameters without any ambiguous gamma factors.

On the confluent slice \(X=tI_d\), (2.1) becomes the Wronskian-type identity

\[
 \boxed{
 \Phi(tI_d)=C_{n,D,d}det\left[
 {1\over(i-1)!}{d^{i-1}\over dz^{i-1}}g_j(z)
 \right]_{i,j=1}^d\bigg|_{z=-t}.}                              \tag{2.3}
\]

## 3. Andreief removes the matrix integral

Let \(X\) have the complex matrix-beta law with parameters \((d,K-n)\).
Its eigenvalue density on \((0,1)^d\) is proportional to

\[
 \Delta(x)^2\prod_{a=1}^d(1-x_a)^q,
 \qquad q=K-n-d.                                                \tag{3.1}
\]

For the required case \(d=4\), \(\Delta(-x)=\Delta(x)\).  Multiplying
(2.1) by (3.1) leaves one Vandermonde, and Andreief gives

\[
 \boxed{
 {H_4\over G_4}=C_{n,D,4}{\det I\over\det J},}                 \tag{3.2}
\]

where

\[
 I_{ij}=\int_0^1x^{i-1}(1-x)^qg_j(-x)\,dx,                     \tag{3.3}
\]

\[
 J_{ij}=\int_0^1x^{i+j-2}(1-x)^q\,dx
 =\mathrm B(i+j-1,q+1).                                       \tag{3.4}
\]

Both \(C_{n,D,4}\) and \(\det J\) are strictly positive.  Hence the entire
quartic problem is exactly

\[
 \boxed{\det I>0.}                                             \tag{3.5}
\]

No matrix-valued integration remains.

The entries are themselves scalar terminating hypergeometric values.  If

\[
 F_i(z)={}_4F_4\!\left(
 \begin{matrix}-n,-n,D+1,i\\1,1,D,i+q+1\end{matrix};z\right),
\]

then

\[
 I_{ij}=\mathrm B(i,q+1)
 \left[z^{j-1}F_i^{(j-1)}(z)\right]_{z=-1}.                    \tag{3.6}
\]

Thus (3.5) is a concrete \(4\) by \(4\) contiguous scalar determinant.

The exact convergence condition is \(q=K-n-4>-1\).  On the actual ray
\(q=62N-4\ge58\), so all integrals are absolutely convergent; no boundary
regularization is hidden in (3.2).

## 4. There is no fixed-sign Chebyshev integrand

The determinant in (2.1) does not have a fixed sign on ordered points of
\((-1,0)\).  Near the confluent origin its quotient by \(\Delta(z)\) is
positive, while the exact anisotropic example of Note 1979 makes it
negative at actual arithmetic parameters.  Therefore

\[
 \{g_1,\ldots,g_4\}
\]

is not a Chebyshev system on \((-1,0)\).  Ordinary total positivity of the
Jacobi moment kernel \(x^{i-1}(1-x)^q\) cannot by itself assign a sign to
\(\det I\): one of the two determinant factors in Andreief changes sign.

This rules out a direct Karlin--Studden or pointwise biorthogonal-ensemble
argument.  Formula (3.2) remains useful because integration may cancel the
negative chambers, but that is a global statement, not a fixed-sign
integrand theorem.

## 5. Exact equivalence with the theta-Hankel determinant

Let

\[
 f_N^{\rm def}(z)=\sum_{r=0}^{n}(-1)^r{n\choose r}^2
 {1+r/D\over(A)^{\overline r}}z^r,qquad A=K-n+1.              \tag{5.1}
\]

Its fourth theta-Hankel determinant is exactly the defect Andreief sum:

\[
 H_{4,N}^{\theta}=\det\left(\theta^{i+j}f_N^{\rm def}(1)
                    \right)_{0\le i,j<4}.                    \tag{5.2}
\]

Let \(G_{4,N}^{\rm def}\) be its ground-defect summand,

\[
 G_{4,N}^{\rm def}=\Delta(0,1,2,3)^2
 \prod_{r=0}^3(-1)^r{n\choose r}^2
 {1+r/D\over(A)^{\overline r}}.                              \tag{5.3}
\]

It is positive because \(0+1+2+3=6\).  With exactly the same normalization
as (3.2),

\[
 \boxed{{H_{4,N}^{\theta}\over G_{4,N}^{\rm def}}
 =C_{n,D,4}{\det I\over\det J}.}                              \tag{5.4}
\]

Thus \(\det I>0\) and the theta-Hankel positivity statement are completely
equivalent, including their signs and all scalar factors.

## 6. Large-`N` scale: beta integration changes the saddle

On the actual ray

\[
 n=4N,\qquad K=66N,\qquad B=118N,
\]

one has \(q=62N-4\) and \(D=114N\).  The beta eigenvalues have scale

\[
 x={y\over62N},\qquad y=O(1).                                  \tag{6.1}
\]

and the beta ensemble tends after this scaling to a Laguerre unitary
ensemble with weight \(e^{-y}\).

Before averaging, the scalar series (1.2) has leading term magnitude

\[
 {((8/31)Ny)^\ell\over(\ell!)^3},                              \tag{6.2}
\]

so the active defect scale is

\[
 \ell\asymp ((8/31)Ny)^{1/3}=O(N^{1/3}).                       \tag{6.3}
\]

The leading local model is the hyper-Bessel function

\[
 {}_0F_2(;1,1;-(8/31)Ny).                                     \tag{6.4}
\]

This \(N^{1/3}\) scale belongs only to the sign-changing pointwise
Gross--Richards columns.  In (3.6), beta integration contributes
\((i)_\ell\), cancelling one factorial at leading order.  Equivalently,
(5.1) has Bessel-size coefficients \(x_N^r/(r!)^2\), with

\[
 x_N={n^2\over A}={16N^2\over62N+1}.                           \tag{6.5}
\]

The integrated determinant therefore has the correct saddle
\(r\asymp\sqrt{x_N}=O(N^{1/2})\) and leading model
\(J_0(2\sqrt{x_N})\).  The appropriate asymptotic problem is the correlated
two-Bessel-saddle expansion of the theta-Hankel determinant, not a cubic-
saddle expansion of the pointwise beta integrand.

## 7. Precise remaining alternatives

The strongest exact reduction is now (3.2)--(3.6).  Three routes remain:

1. derive a contiguous or discrete-Riccati recurrence for the determinant
   of the four scalar \({}_4F_4\) columns and prove it preserves positivity;
2. find a multiple-orthogonal interpretation after integration, with a
   Chebyshev property for the integrated functionals rather than for the
   pointwise columns; or
3. carry out the correlated two-Bessel-saddle expansion at scale (6.5),
   followed by exact verification below its effective threshold.

The missing statement is specifically the sign of one scalar integral
determinant.  Neither matrix pointwise positivity nor an unqualified
Chebyshev assertion survives.
