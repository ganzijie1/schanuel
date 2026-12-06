# Note 1956. The Gross--Richards determinant returns to the Euler Wronskian

## 1. Standard two-matrix normalization adds one numerator parameter

Retain the notation of Note 1953:

\[
 M=L-1,\quad R=L-m,\quad B=2L-m,\quad C=L+s+1-m.
\]

For alpha equal to one, normalize the complex zonal polynomial by

\[
 C_\lambda(X)={|\lambda|!\over h_\lambda}s_\lambda(X),
 \qquad
 C_\lambda(I_m)={|\lambda|!\over h_\lambda}s_\lambda(1^m).
\]

Then

\[
 {C_\lambda(X)C_\lambda(Y)\over
 C_\lambda(I_m)|\lambda|!}
 ={s_\lambda(X)s_\lambda(Y)\over[m]_\lambda},
 \qquad [m]_\lambda=h_\lambda s_\lambda(1^m).    \tag{1.1}
\]

Thus the hard-wall tau of Note 1953, before setting both matrices equal
to the identity, is the coalescing limit

\[
 \boxed{
 \mathcal T_{m,R}(X,Y)=\lim_{\epsilon\to0}
 {}_3F_3^{(m)}\left(
 \begin{matrix}m,-B-1,-R\\-B,-C,-R+\epsilon\end{matrix};X,Y
 \right).}                                      \tag{1.2}
\]

Here the superscript denotes the standard two-matrix alpha-one series.
The extra numerator parameter \(m\) in (1.2) is forced by (1.1).  Calling
the same object a Schur \({}_2F_3\)-type tau is harmless only under the
different convention of keeping both Schur factors outside the
hypergeometric normalization.

## 2. The Gross--Richards scalar kernel

After the rank shift by \(m-1\), define

\[
 w_h(\epsilon)=
 {(-2L)_h(-M)_h(1)_h\over
  (1-2L)_h(-(L+s))_h(-M+\epsilon)_h h!},
 \qquad 0\leq h\leq M,                           \tag{2.1}
\]

and

\[
 F_\epsilon(t)=\sum_{h=0}^{M}w_h(\epsilon)t^h
 ={}_3F_3\left(
 \begin{matrix}1,-2L,-M\\1-2L,-(L+s),-M+\epsilon\end{matrix};t
 \right).                                       \tag{2.2}
\]

The series terminates because of \((-M)_h\).  If \(x_i,y_j\) are
distinct, the alpha-one Gross--Richards determinant, equivalently direct
Cauchy--Binet, is

\[
 \boxed{
 \mathcal T_{m,R}^{(\epsilon)}(X,Y)
 ={\det[F_\epsilon(x_i y_j)]_{i,j=1}^m\over
   \Delta(x)\Delta(y)\prod_{h=0}^{m-1}w_h(\epsilon)}.}       \tag{2.3}
\]

Indeed, expanding the determinant in (2.3) chooses
\(0\leq h_1<\cdots<h_m\leq M\).  Dividing the two alternants by their
Vandermondes gives the two Schur polynomials, and

\[
 \prod_i{w_{\lambda_i+m-i}(\epsilon)\over w_{m-i}(\epsilon)}
 ={[m]_{\lambda}[-B-1]_\lambda[-R]_\lambda\over
   [m]_\lambda[-B]_\lambda[-C]_\lambda[-R+\epsilon]_\lambda}.
\]

This proves (2.3) without any generic-parameter continuation.

## 3. The hard-wall limit is exactly the old truncated kernel

For \(0\leq h\leq M\), the coalescing factors in (2.1) cancel only after
the finite support has been retained.  Their limit is

\[
 w_h(0)={(-2L)_h\over(1-2L)_h(-(L+s))_h}
 =(-1)^h\rho_h.                                  \tag{3.1}
\]

Consequently

\[
 \boxed{
 F_0(t)=\sum_{h=0}^{M}(-1)^h\rho_h t^h=G_0(t),} \tag{3.2}
\]

where \(G_0\) is precisely the truncated hypergeometric polynomial of
Note 1946.  The full, naturally terminating \({}_2F_2\) would continue
to degree \(2L\); the coalescing parameter is what stops (3.2) at
\(M=L-1\).

Letting \(x_i,y_j\to1\) in (2.3) gives

\[
 \boxed{
 T_{m,R}={
 \det[\theta^{i+j}G_0(1)]_{0\leq i,j<m}\over
 (\prod_{j=0}^{m-1}j!)^2\prod_{h=0}^{m-1}(-1)^h\rho_h}.}   \tag{3.3}
\]

Since

\[
 \prod_{h=0}^{m-1}(-1)^h=(-1)^{\binom m2},
 \qquad
 \Delta(m-1,\ldots,0)^2=(\prod_{j=0}^{m-1}j!)^2,
\]

(3.3) is exactly equations (2.2)--(2.3) of Note 1946 and the normalized
Hankel determinant in Note 1953.  The Gross--Richards and
Orlov--Shcherbin determinants therefore do not replace the remaining
sign theorem by a new scalar theorem: after confluence they return to
the same Euler Wronskian, with the same constants and the same hard wall.

## 4. Why the total-positivity theorem does not apply

Gross and Richards obtain positive determinant integrals when the scalar
kernel lies in their total-positive parameter range.  Here its Taylor
coefficients satisfy

\[
 \operatorname{sgn}w_h(0)=(-1)^h.                \tag{4.1}
\]

Thus their positive-coefficient Cauchy--Binet integrand is absent.  This
is not merely a failure to verify a hypothesis.  If \(N\) is even, then
\(M=59N-1\) is odd, so

\[
 F_0(0)=1,
 \qquad
 \lim_{t\to+\infty}F_0(t)=-\infty.               \tag{4.2}
\]

Hence the scalar kernel itself has a positive real zero.  No theorem
asserting zero-freeness of this Gross--Richards scalar function on the
whole positive axis can prove the target.  The target point \(t=1\)
lies before that forced zero because the decreasing alternating series
proves \(F_0(1)>0\), but controlling the confluent Wronskians there is
exactly the original problem.

## 5. Euler and Selberg transformations do not create a positive measure

In the standard normalization the parameters are

\[
 m,-B-1,-R\ ;\ -B,-C,-R+\epsilon.                \tag{5.1}
\]

The real matrix-beta and Selberg formulas of Gross--Richards and Kaneko
require the parameters which determine the endpoint powers of the
measure, and their complementary differences, to lie in the convergent
positive chamber.  In (5.1), all three denominator parameters are
negative, two numerator parameters are negative integers, and the
singular pair \((-R,-R+\epsilon)\) must not be canceled.  Direct
substitution gives endpoint powers at or below \(-1\), not a positive
integrable density on the positive Hermitian cone or on \([0,I_m]\).

Analytic continuation supplies contour or signed formulas, but not a
positive matrix measure.  The usual matrix Euler and Pfaff
transformations concern the Gauss \({}_2F_1\) balance.  Our terminating
\({}_3F_3\), with a noncancelable coalescing hard wall, has no such
reduction.  Applying rectangular complementation gives exactly Note
1953's dual content factor

\[
 r^\vee(c)={(s+m+1+c)(L+m+c)\over L+m+1+c},
\]

but retains both the checkerboard fugacity and the finite wall.  It is
not a positive Selberg evaluation.

Therefore the precise conclusion is negative but useful:

\[
 \boxed{\text{Gross--Richards/Orlov--Shcherbin }\Longrightarrow
 \text{ the existing truncated Euler Wronskian, not a new no-zero theorem.}}
\]

Any successful use of Toda structure must add information about this
particular negative-parameter solution at \(t=1\), for example a
sign-preserving Pearson flow.  The general determinant and Euler/Selberg
formulas alone do not supply it.

## References used

The normalizations and transformations above are checked against the
original sources:

1. K. I. Gross and D. St. P. Richards, *Special functions of matrix
   argument. I*, Trans. Amer. Math. Soc. 301 (1987), 781--811,
   DOI 10.1090/S0002-9947-1987-0882715-2.
2. K. I. Gross and D. St. P. Richards, *Total positivity, spherical
   series, and hypergeometric functions of matrix argument*, J. Approx.
   Theory 59 (1989), 224--246, DOI 10.1016/0021-9045(89)90153-6.
3. A. Yu. Orlov and D. M. Shcherbin, *Hypergeometric solutions of soliton
   equations*, Theoret. Math. Phys. 128 (2001), 906--926,
   DOI 10.1023/A:1010402200567.
4. J. Kaneko, *Selberg integrals and hypergeometric functions associated
   with Jack polynomials*, SIAM J. Math. Anal. 24 (1993), 1086--1110,
   DOI 10.1137/0524064.

Run

    python tools/check-note1956-gross-richards-return.py
