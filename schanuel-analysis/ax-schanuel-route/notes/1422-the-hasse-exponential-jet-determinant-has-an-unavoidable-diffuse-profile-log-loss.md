# Note 1422: the Hasse exponential jet determinant has an unavoidable diffuse-profile log loss

## 1. General Ferrers frequency profile

Let

\[
 m_0,m_1,\ldots,m_{D-1}\geq0,\qquad N=\sum_{j=0}^{D-1}m_j,       \tag{1.1}
\]

and order the columns first by increasing frequency `lambda_j`, then by
`i=0,...,m_j-1`.  The one-variable exponential Ferrers space is

\[
 {cal E}_{m,\lambda}
 =\left\langle t^i e^{\lambda_jt}:0\le i<m_j\right\rangle.       \tag{1.2}
\]

Its complete Hasse jet matrix is

\[
 A_{k,(j,i)}=[t^k]t^i e^{\lambda_jt}
 =\begin{cases}
 \lambda_j^{,k-i}/(k-i)!,&k\ge i,\\
 0,&k<i,
 \end{cases}qquad 0\le k<N.                                  \tag{1.3}
\]

Write `C(m,lambda)=det A`.  The exact confluent Vandermonde evaluation is

\[
 \boxed{
 C(m,\lambda)=
 {\displaystyle\prod_j\prod_{i=0}^{m_j-1}i!
  \over\displaystyle\prod_{k=0}^{N-1}k!}
 \prod_{j<\ell}(\lambda_\ell-\lambda_j)^{m_jm_\ell}.}           \tag{1.4}
\]

Indeed, multiplying row `k` by `k!` changes (1.3) into the ordinary
derivative matrix.  Its columns are the first `m_j` parameter derivatives
of `e^(lambda_j t)`, so the confluent Vandermonde determinant is the last
product in (1.4), multiplied by `prod_i i!` in every block.  For increasing
real frequencies the displayed column order gives positive sign.

For consecutive integral frequencies `lambda_j=j`, put

\[
 F(r)=\sum_{i=0}^{r-1}\log(i!)=\log G(r+1).                      \tag{1.5}
\]

Then the exact logarithmic ledger is

\[
 \boxed{
 \log|C|=\sum_jF(m_j)-F(N)
       +\sum_{j<\ell}m_jm_\ell\log(\ell-j).}                    \tag{1.6}
\]

No unspecified determinant constant remains.

## 2. Unified diffuse-profile asymptotic

Suppose the occupied frequencies fill a macroscopic interval of length
`D`, and

\[
 m_j={N\over D}\rho(j/D)+o(N/D),\qquad
 \rho\ge0,\qquad\int_0^1\rho(x)\,dx=1,                          \tag{2.1}
\]

with bounded piecewise-continuous `rho`, `D -> infinity`, and the usual
Riemann-sum uniformity.  Barnes' expansion

\[
 F(r)={r^2\over2}\log r-{3r^2\over4}+O(r\log(r+2))              \tag{2.2}
\]

and (1.6) give

\[
 \boxed{
 \log|C|=-{N^2\over2}\log{N\over D}
 +N^2\left\{{3\over4}+I(\rho)\right\}+o(N^2),}                \tag{2.3}
\]

where

\[
 I(\rho)=\int_{0<x<y<1}\rho(x)\rho(y)\log(y-x)\,dx\,dy.        \tag{2.4}
\]

The first term is universal for every bounded diffuse profile.  Changing a
Ferrers boundary changes the logarithmic-energy constant `I(rho)`, but not
the coefficient `-1/2` of `N^2 log(N/D)`.

For the rectangle `m_j=M`, `N=MD`, one has `rho=1` and
`I(rho)=-3/4`; hence

\[
                  \log|C|=-{N^2\over2}\log M+o(N^2).            \tag{2.5}
\]

This also follows exactly from

\[
                  \log|C|=D F(M)+M^2F(D)-F(MD).                 \tag{2.6}
\]

## 3. The total-degree triangle

For all monomials `x^i y^j` with `i+j<=d`,

\[
 D=d+1,\qquad m_j=D-j,qquad N={D(D+1)\over2}.                  \tag{3.1}
\]

The limiting density is `rho(x)=2(1-x)`, and a direct integration gives

\[
 I(\rho)=4\int_{0<x<y<1}(1-x)(1-y)\log(y-x)\,dx\,dy=-{7\over8}. \tag{3.2}
\]

Therefore the complete triangle determinant has the sharp main terms

\[
 \boxed{
 \log|C_{\triangle}|=-{N^2\over2}\log{N\over D}
                      -{N^2\over8}+o(N^2).}                    \tag{3.3}
\]

Since `N/D=(D+1)/2`, its leading loss is
`(N^2/2)log((D+1)/2)`.  The exact collision count is

\[
 K_\triangle=\sum_j\binom{m_j}{2}=\binom{D+1}{3}
 ={2N^2\over3D}(1+o(1)).                                      \tag{3.4}
\]

Thus a gain `g` per same-frequency Taylor collision can dominate the Hasse
determinant loss only if

\[
 g>{-\log|C_\triangle|\over K_\triangle}
   ={3D\over4}\log{N\over D}+{3D\over16}+o(D).                 \tag{3.5}
\]

A bounded gain per collision, or even an `o(D log(N/D))` gain, cannot win.

## 4. Can a different Ferrers profile remove the logarithm?

There are two different answers, depending on whether the profile is
allowed to collapse.

### 4.1 Degree-faithful profiles: no

Assume a bounded-height-density condition

\[
                 \max_jm_j\le B{N\over D}                       \tag{4.1}
\]

for a fixed `B`, and that a positive proportion of the `D` frequency scale
is used.  This includes rectangles, total-degree triangles, and fixed
Lipschitz Ferrers limit shapes.  Then (2.3), or its upper/lower Riemann-sum
version, gives

\[
                    -\log|C|={N^2\over2}\log{N\over D}+O_B(N^2). \tag{4.2}
\]

Meanwhile

\[
 K=\sum_j\binom{m_j}{2}\le {B N^2\over2D}.                     \tag{4.3}
\]

Consequently any collision mechanism must pay at least

\[
                 g\ge {D\over B}\log{N\over D}+O_B(D)          \tag{4.4}
\]

per collision.  Redistributing a degree-faithful Ferrers shape changes only
constants.  It cannot move the determinant into a bounded-collision-gain
regime.

### 4.2 Atomic or spiked profiles: formally yes, structurally no

If macroscopic atoms `a_s=m_{j_s}/N` are permitted, the logarithmic
coefficient becomes

\[
 -{N^2\over2}\left(1-\sum_sa_s^2\right)\log{N\over D}.          \tag{4.5}
\]

At the extreme, one frequency with `m_0=N` has `C=1`: the loss disappears.
With one giant block and only singleton columns elsewhere, the loss drops
from order `N^2 log(N/D)` to roughly `ND log(N/D)`.

But this is not a free optimization.  Such a spike violates (4.1), removes
the full two-dimensional degree simplex, and collapses the number of
genuine frequency types.  In the interpolation architecture the omitted
columns are precisely the source dimension and transverse coverage needed
to obtain the determinant rows.  Thus an unrestricted profile gives a
trivial formal escape, whereas every profile compatible with the original
degree geometry retains the logarithmic loss.

The useful conclusion is therefore conditional but sharp:

> **No degree-faithful Ferrers profile lowers the complete Hasse-jet cost
> below the `N^2 log(N/D)` scale.  A profile can do so only by developing
> macroscopic atoms, i.e. by collapsing the interpolation space that the
> collision determinant was meant to exploit.**

## 5. Verification

`tools/check-hasse-exponential-ferrers-determinant.py` verifies:

* formula (1.4) against exact rational determinants for many profiles;
* the exact rectangular identity (2.6);
* convergence of the rectangular constant to zero and the triangle
  constant to `-1/8` after removing the universal logarithmic term;
* the exact triangle collision count and threshold (3.5);
* the atomic endpoint `C=1` and the bounded-height collision inequality.
