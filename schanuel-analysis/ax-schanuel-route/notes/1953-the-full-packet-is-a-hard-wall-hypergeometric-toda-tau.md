# Note 1953. The full packet is a hard-wall hypergeometric Toda tau

## 1. The exact rectangular partition sum

Keep

\[
 L=59N,\qquad s=7N,\qquad M=L-1,\qquad A=L+s+1,
\]

and

\[
 \rho_k={\Gamma(A-k)\over\Gamma(A)}{2L\over2L-k}
 \qquad(0\leq k\leq M).
\]

Fix an order \(1\leq m\leq L\), and put

\[
 R=L-m,\qquad b_i=m-i\quad(1\leq i\leq m).
\]

Every decreasing particle configuration is uniquely

\[
 k_i=b_i+\lambda_i,
 \qquad R\geq\lambda_1\geq\cdots\geq\lambda_m\geq0.
\]

The Weyl dimension formula gives

\[
 {\Delta(k_1,\ldots,k_m)\over\Delta(b_1,\ldots,b_m)}
 =s_\lambda(1^m).
\]

Consequently the normalized zero-shift endpoint ensemble is exactly

\[
 \boxed{
 {E_m(0)/a_M^m\over
   \Delta(m-1,\ldots,0)^2\prod_{i=1}^m\rho_{m-i}}
 =T_{m,R}:=
 \sum_{\lambda\subseteq(R^m)}(-1)^{|\lambda|}
 s_\lambda(1^m)^2
 \prod_{i=1}^m{\rho_{m-i+\lambda_i}\over\rho_{m-i}}.}       \tag{1.1}
\]

There is no omitted factorial in (1.1): Cauchy--Binet sums over
unordered subsets, while a partition specifies each subset exactly once.

## 2. The coefficient ratio is a pure content product

For a box \(u=(i,j)\), write \(c(u)=j-i\).  Adding that box changes the
endpoint coefficient by

\[
 {1\over A-m-c(u)}
 {2L-m-c(u)+1\over2L-m-c(u)}.
\]

Thus, with

\[
 B=2L-m,\qquad C=A-m=L+s+1-m,
\]

one has the exact content-product identity

\[
 \boxed{
 \prod_{i=1}^m{\rho_{m-i+\lambda_i}\over\rho_{m-i}}
 =\prod_{u\in\lambda}r(c(u)),\qquad
 r(c)={B+1-c\over(B-c)(C-c)}.}                    \tag{2.1}
\]

All factors in (2.1) are positive on the rectangle, since its largest
content is \(R-1=L-m-1\).

For the generalized Pochhammer symbol

\[
 [a]_\lambda=\prod_{u\in\lambda}(a+c(u)),
\]

the checkerboard sign and (2.1) combine to

\[
 \boxed{
 (-1)^{|\lambda|}\prod_{u\in\lambda}r(c(u))
 ={[-B-1]_\lambda\over[-B]_\lambda[-C]_\lambda}.} \tag{2.2}
\]

Hence the value at fugacity \(z=-1\) is a rational hypergeometric
Schur coefficient at argument \(1\); the sign has moved into its three
negative parameters, not disappeared.

## 3. The rectangular wall is a singular terminating parameter

Let \({\bf t}_m=(m,m/2,m/3,\ldots)\), so that
\(s_\lambda({\bf t}_m)=s_\lambda(1^m)\).  Equation (2.2) gives

\[
 T_{m,R}=\lim_{\epsilon\to0}
 \sum_\lambda s_\lambda({\bf t}_m)s_\lambda({\bf t}_m)
 {[-B-1]_\lambda[-R]_\lambda\over
  [-B]_\lambda[-C]_\lambda[-R+\epsilon]_\lambda}. \tag{3.1}
\]

For every nonzero generic \(\epsilon\), the numerator \([-R]_\lambda\)
terminates the sum at \(\lambda_1\leq R\).  On that rectangle its ratio
with \([-R+\epsilon]_\lambda\) tends to one.  Formula (3.1) is therefore
an exact finite hard-wall hypergeometric 2D-Toda tau, equivalently a
terminating Schur \({}_2F_3\)-type tau under the convention that the two
Schur factors are kept outside the Pochhammer quotient.

It is important not to cancel the two coalescing parameters before taking
the limit.  Such a cancellation removes the wall and changes the finite
endpoint problem into an infinite one.

In the Orlov--Shcherbin content notation the same statement is obtained
by taking

\[
 \widehat r(c)=-r(c)\quad(c<R),\qquad
 \widehat r(R)=0,                                \tag{3.2}
\]

with arbitrary values beyond the first zero.  The specialization
\(s_\lambda(1^m)=0\) for \(\ell(\lambda)>m\), together with the zero in
(3.2), leaves precisely the rectangle \((R^m)\).

## 4. Exact complement transformation

For

\[
 \lambda^\vee=(R-\lambda_m,\ldots,R-\lambda_1)
\]

one has

\[
 |\lambda^\vee|=mR-|\lambda|,
 \qquad s_{\lambda^\vee}(1^m)=s_\lambda(1^m).
\]

On particles this is the reflection \(k\mapsto M-k\).  Put

\[
 K_{m,R}=\prod_{b=0}^{m-1}{\rho_{M-b}\over\rho_b}
\]

and

\[
 r^\vee(c)={(s+m+1+c)(L+m+c)\over L+m+1+c}.       \tag{4.1}
\]

Changing variables \(\lambda\mapsto\lambda^\vee\) in (1.1) gives the
exact finite Euler/complement transformation

\[
 \boxed{
 T_{m,R}[r]
 =(-1)^{mR}K_{m,R}
 \sum_{\mu\subseteq(R^m)}(-1)^{|\mu|}
 s_\mu(1^m)^2\prod_{u\in\mu}r^\vee(c(u)).}       \tag{4.2}
\]

The dual factor follows directly from

\[
 {\rho_{M-b-j}\over\rho_{M-b-j+1}}
 ={(s+m+1+j-i)(L+m+j-i)\over L+m+1+j-i}.
\]

## 5. What the tau identification does and does not prove

The formulas give no automatic fixed sign.  In (2.2), every allowed
one-box factor is negative.  Thus the hypergeometric rewriting preserves
the original checkerboard rather than converting it into a positive
Schur sum.  The standard positive-parameter Schur-hypergeometric
theorems do not apply.

Nor does complement symmetry close the sign.  If \(mR\) is odd,
complementary terms have opposite signs but unequal amplitudes; if
\(mR\) is even, they have the same sign, but different complement pairs
still have both parities.  Moreover (4.1) is not equal to (2.1), and
\(K_{m,R}\) is not one.  Hence the endpoint law is not self-dual.

The gain is structural and exact: the remaining theorem is a zero-free
or sign theorem for one explicit terminating negative-parameter 2D-Toda
tau on the triangle \(m\leq4N\).  Any usable Toda transformation must
retain the coalescing hard-wall parameters in (3.1); ordinary cancellation,
termwise positivity, and bare rectangular complementation do not prove it.

Run

    python tools/check-note1953-hard-wall-toda-tau.py

