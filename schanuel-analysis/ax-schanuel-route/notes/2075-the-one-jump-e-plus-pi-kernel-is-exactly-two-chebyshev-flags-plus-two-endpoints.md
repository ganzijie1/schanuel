# Note 2075. The one-jump e-plus-pi kernel is exactly two Chebyshev flags plus two endpoints

## 1. The signed truncated kernel

Put \(z=xy\), and define
\[
 K_L(z)=\sum_{m=0}^{L-1}z^m,\qquad
 \eta_m=\begin{cases}1&m<M,\\-1&m\ge M.\end{cases}    \tag{1.1}
\]
The signed one-jump kernel has the exact closed form
\[
 \boxed{
 K_{L,M}^{\pm}(z)=\sum_{m=0}^{L-1}\eta_mz^m
 =K_M(z)-z^MK_{L-M}(z)
 ={1-2z^M+z^L\over1-z}.}                             \tag{1.2}
\]
This identity is valid as a polynomial, including at \(z=1\).

For adjacent beta exponents \(b_D=b_P+1\), the row kernel inside the
two-channel mixed integral is
\[
 \mathscr K_{r}(x,y)
 =P_r(x)K_L(z)+yD_r(x)K_{L,M}^{\pm}(z).              \tag{1.3}
\]

## 2. Exact reindexing, including both endpoints

Reindexing the second channel gives
\[
\boxed{
\begin{aligned}
\mathscr K_r(x,y)
={}&P_r(x)
 +y\sum_{j=1}^{L-1}z^{j-1}
       \bigl(xP_r(x)+\eta_{j-1}D_r(x)\bigr)\\
 &+y\eta_{L-1}D_r(x)z^{L-1}.
\end{aligned}}                                       \tag{2.1}
\]
The first and last terms are exactly the two unpaired beta endpoints.
They are the analytic-kernel counterparts of the corner carry retained in
Note 2065; dropping either one changes the finite matrix.

Write
\[
 E(x)=(1-x)^hx^{C-1},\quad d=|r-g|,\quad
 D_r=\sigma_rE\,U_{d-1}(1/x),\quad \sigma_r\in\{-1,0,1\}.
                                                               \tag{2.2}
\]
For \(d>0\),
\[
 xP_r+qE\,U_{d-1}(1/x)
 =\begin{cases}
 xE\,U_d(1/x),&q=1,\\
 -xE\,U_{d-2}(1/x),&q=-1.
 \end{cases}                                         \tag{2.3}
\]
Thus every interior coefficient of (2.1) lies in exactly one of two
Chebyshev flags, selected by \(q=\sigma_r\eta_{j-1}\).

For a right row \(\sigma_r=1\), (2.1) becomes
\[
\boxed{
\begin{aligned}
\mathscr K_r
={}&P_r+y\,xE\left[
 K_M(z)U_d(1/x)
 -z^MK_{L-M-1}(z)U_{d-2}(1/x)\right]\\
 &-yD_rz^{L-1}.
\end{aligned}}                                       \tag{2.4}
\]
For a left row \(\sigma_r=-1\),
\[
\boxed{
\begin{aligned}
\mathscr K_r
={}&P_r+y\,xE\left[
 -K_M(z)U_{d-2}(1/x)
 +z^MK_{L-M-1}(z)U_d(1/x)\right]\\
 &+yE\,U_{d-1}(1/x)z^{L-1}.
\end{aligned}}                                       \tag{2.5}
\]
Here \(K_0=0\); the formulas also cover the endpoint masks after the empty
sums are interpreted literally.

## 3. Exact insertion of e plus pi

For
\[
 \Lambda_S(P)=S A(P)-B(P),\qquad S=e+\pi,
\]
Note 2038 gives the positive mixed measure
\[
 d\nu_{e+\pi}(x)
 ={\pi\over e}1_{(-\infty,0]}e^x\,dx
 +\left(1+{\pi\over e}\right)1_{[0,1]}e^x\,dx.       \tag{3.1}
\]
Therefore every one-jump matrix entry is exactly
\[
\boxed{
 C_{rk}(e+\pi)=
 \int_0^1\int_{-\infty}^{1}
 y^{k+b_P}(1-y)^q\,
 \mathscr K_r(x,y)\,d\nu_{e+\pi}(x)\,dy.}             \tag{3.2}
\]
Equations (2.4)--(2.5), substituted in (3.2), are the exact all-order
\(e+\pi\) mixed-kernel identity.  No asymptotic truncation, Frobenius
replacement, or discarded carry is present.

## 4. What the identity proves

It explains three previously separate facts in one formula.

1. A constant mask uses only one interior flag; the two endpoints can add at
   most two ranks, reproducing Note 2063's structural defect.
2. An interior jump splices the \(U_d\) and \(U_{d-2}\) flags at the exact
   monomial \(z^M\), so the Note 2064 transversality is a property of the
   genuine mixed kernel, not merely of its matrix implementation.
3. The last term \(z^{L-1}D_r\) is precisely the rank-one terminal carry.
   It cannot be omitted in a square-scale lift.

The next finite-place theorem can now be stated directly at kernel level:
filter (2.4)--(2.5) by the two base-\(p\) digits at
\(L=59p^2,M=24p^2\), eliminate the two interior geometric sums, and retain
the two endpoint terms.  The desired Schur quotient must be the fixed
48-dimensional closure of this exact two-flag kernel.

