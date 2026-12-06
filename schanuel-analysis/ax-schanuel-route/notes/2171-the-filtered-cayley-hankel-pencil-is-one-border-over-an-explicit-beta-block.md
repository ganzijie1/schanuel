# Note 2171. The filtered Cayley--Hankel pencil is one border over an explicit beta block

## 1. Operator-level filtered tails

For an integer (q\ge2), put
\[
 L_q=\log{q+1\over q-1}.
\]
The scaled Cayley tail is the exact linear form
\[
 S_N(q)=q^{2N+1}L_q-2\sum_{r=0}^{N-1}{q^{2(N-r)}\over2r+1}
 =2\int_0^1{u^{2N}\over1-u^2/q^2}\,du.                \tag{1.1}
\]
Apply an integral binomial column filter:
\[
 T_{N,h}(q)=\sum_{a=0}^h(-1)^a{h\choose a}S_{N+a}(q). \tag{1.2}
\]
With (v=u^2),
\[
 \boxed{
 T_{N,h}(q)=\int_0^1{v^{N-1/2}(1-v)^h\over1-v/q^2}\,dv>0.} \tag{1.3}
\]
Its coefficient of (L_q) is
\[
 q^{2N+1}(1-q^2)^h,                                   \tag{1.4}
\]
and its rational part is cleared by
\(operatorname {lcm}(1,3,\ldots,2(N+h)-1)\).

For (q=3), (L_q=\log2); for (q=2), (L_q=\log3).  Thus these are
the actual unnormalized Cayley operators required after Note 2170.

## 2. One row difference exposes the beta block

Put
\[
 G_{N,h}=B(N+\tfrac12,h+1)
 =\int_0^1v^{N-1/2}(1-v)^h\,dv.                       \tag{2.1}
\]
The resolvent denominator cancels in one exact recurrence:
\[
 \boxed{T_{N+1,h}(q)-q^2T_{N,h}(q)=-q^2G_{N,h}.}       \tag{2.2}
\]
For the Hankel determinant
\[
 \Delta_{m,n,h}^{(q)}
 =\det_{0\le i,j<m}T_{n+i+j,h}(q),                    \tag{2.3}
\]
perform the integral row operations
\(R_i\leftarrow R_i-q^2R_{i-1}\), from bottom to top.  They preserve the
determinant and give
\[
 \boxed{
 \Delta_{m,n,h}^{(q)}=(-q^2)^{m-1}
 \det\begin{pmatrix}
 T_{n,h}&T_{n+1,h}&\cdots&T_{n+m-1,h}\\
 G_{n,h}&G_{n+1,h}&\cdots&G_{n+m-1,h}\\
 \vdots&\vdots&&\vdots\\
 G_{n+m-2,h}&G_{n+m-1,h}&\cdots&G_{n+2m-3,h}
 \end{pmatrix}.}                                      \tag{2.4}
\]
Thus all but one row are a rational Jacobi--beta Hankel block.

## 3. Degree one and exact nonvanishing

Equation (1.4) is geometric in (N).  Hence the coefficient matrix of
(L_q) in (2.3) has rank one, and
\[
 \boxed{\Delta_{m,n,h}^{(q)}\in\mathbf Q+\mathbf QL_q,
 \qquad\deg_{L_q}\Delta=1.}                            \tag{3.1}
\]
On the other hand, (1.3) is a positive moment representation.  Andreief
gives
\[
 \Delta_{m,n,h}^{(q)}={1\over m!}\int_{[0,1]^m}
 \prod_av_a^{n-1/2}{(1-v_a)^h\over1-v_a/q^2}
 \prod_{a<b}(v_b-v_a)^2\,d{\bf v}>0.                  \tag{3.2}
\]
So the affine linear form is nonzero in every order.

Let (r=m-1), let
\[
 H_{r,n,h}=\det_{0\le i,j<r}G_{n+i+j,h},              \tag{3.3}
\]
and let \(\pi_r\) be the monic orthogonal polynomial for
\(v^{n-1/2}(1-v)^h,dv\).  The bordered determinant identity turns (2.4)
into
\[
 \Delta_{m,n,h}^{(q)}
 =q^{2r}H_{r,n,h}
 \int_0^1{\pi_r(v)v^{n-1/2}(1-v)^h\over1-v/q^2}\,dv, \tag{3.4}
\]
with the displayed sign fixed by (3.2).  The coefficient of (L_q) is
nonzero because it is proportional to \(\pi_r(q^2)\), and every zero of
\(\pi_r\) lies in \((0,1)\).

The beta determinant is explicit:
\[
 \boxed{
 H_{r,n,h}=\prod_{j=0}^{r-1}
 {j!\,\Gamma(n+\tfrac12+j)\Gamma(h+1+j)
 \over\Gamma(n+h+r+j+\tfrac12)}.}                     \tag{3.5}
\]

## 4. Arithmetic meaning of the large observed content

If every original entry is cleared independently, one pays one odd lcm
per column.  Formula (2.4) shows why that is grossly nonprimitive: after
integral row differencing, only the border carries (L_q), while the
remaining (m-1) rows share the single beta determinantal module (3.5).
The primitive divisor must therefore be computed from the bordered beta
cokernel, exactly in the form of Note 2163, rather than from entrywise
denominators.

Exact scans through (m=8) find:

* the determinant polynomial always has degree one;
* its content recovers roughly (48\%\)--(72\%\) of the raw odd-lcm
  product in the nontrivial ranges;
* the fully primitive real energy remains negative in the best packets
  for both (q=2) and (q=3).

These finite values are evidence, not an asymptotic theorem.  The next
precise target is **BCDD** (bordered Cayley determinantal divisor): compute
the first determinantal divisor of the integral border in (2.4), using
the closed beta minors (3.5) and the exterior/cokernel splitting of
Note 2163.  BCDD would give the exact all-order primitive normalization
of the operator-level HRP block.

Run

    python tools/check-note2171-filtered-cayley-border.py
    python tools/scan-note2171-filtered-cayley-hankel.py

