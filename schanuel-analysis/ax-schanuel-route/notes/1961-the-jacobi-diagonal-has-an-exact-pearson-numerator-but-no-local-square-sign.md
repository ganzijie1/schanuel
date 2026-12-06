# Note 1961. The Jacobi diagonal has an exact Pearson numerator but no local square sign

## 1. Three exact forms of the diagonal

For the shifted functional \({\cal L}_u(x^j)=\mu_{u+j}\), put

\[
 D_n(u)=\det(\mu_{u+i+j})_{0\leq i,j<n}
\]

and let \(p_n^{[u]}\) be the monic formal orthogonal polynomial.  Define
the once-bordered Hankel determinant

\[
 A_n(u)=\det[\mu_{u+i+c_j}]_{0\leq i,j<n},\qquad
 (c_0,\ldots,c_{n-1})=(0,1,\ldots,n-2,n),                 \tag{1.1}
\]

with \(A_0=0\).  Cramer's rule and the three-term recurrence give

\[
 [x^{n-1}]p_n^{[u]}=-{A_n(u)\over D_n(u)},
 \qquad
 \boxed{\alpha_n^{[u]}={A_{n+1}(u)\over D_{n+1}(u)}
                         -{A_n(u)\over D_n(u)}.}             \tag{1.2}
\]

Equivalently, if \(h_n^{[u]}={\cal L}_u((p_n^{[u]})^2)), then

\[
 h_n^{[u]}={D_{n+1}(u)\over D_n(u)},\qquad
 \boxed{\alpha_n^{[u]}=
 { {\cal L}_u(x(p_n^{[u]})^2)\over
   {\cal L}_u((p_n^{[u]})^2)}.}                             \tag{1.3}
\]

Thus Note 1957's independent target \(\alpha_n^{[u]}>0\) has an exact
numerator, but (1.3) is not a positive-measure Rayleigh quotient: both
the endpoint weights and the norms have alternating signs.

There is also a Toda interpretation.  Under the deformation
\(\mu_j(t)={\cal L}_u(x^j e^{tx})\), differentiation of the Hankel
determinant leaves only its last shifted row, and hence

\[
 {d\over dt}\log D_n(u;t)\big|_{t=0}={A_n(u)\over D_n(u)},
 \qquad
 \alpha_n^{[u]}={d\over dt}\log {D_{n+1}(u;t)\over D_n(u;t)}\big|_{0}.
                                                                    \tag{1.4}
\]

## 2. The stronger diagonal observed in the complete window

Write \(L=59N\), \(M=L-1\), \(s=7N\).  Exact scans at \(N=1,2\) and
high-precision scans at \(N=3,4\) find the stronger inequality

\[
 \boxed{\alpha_n^{[u]}>M-n}                                  \tag{2.1}
\]

at every required Ferrers cell.  Its cleared numerator is

\[
 \begin{split}
 P_n(u)={}&A_{n+1}(u)D_n(u)-A_n(u)D_{n+1}(u)\\
          &-(M-n)D_n(u)D_{n+1}(u),                            \tag{2.2}
 \end{split}
\]

so that

\[
 \alpha_n^{[u]}-(M-n)={P_n(u)\over D_n(u)D_{n+1}(u)},
\quad
 {\cal L}_u((x-M+n)(p_n^{[u]})^2)={P_n(u)\over D_n(u)^2}.    \tag{2.3}
\]

Under the desired determinant orientation, (2.1) is therefore exactly
\((-1)^nP_n(u)>0\).  Formula (2.2) is useful bookkeeping, not a new
proof: it is an adjacent tau combination containing the same signed
Hankel data.

The scalar case \(n=0\) is independently provable.  If

\[
 \mu_u=\sum_{k=0}^{M}(-1)^k\rho_k(M-k)^u,qquad
 {\rho_{k+1}\over\rho_k}=
 {2L-k\over(L+s-k)(2L-k-1)},                                 \tag{2.4}
\]

then

\[
 \mu_{u+1}-M\mu_u
 =\sum_{k=1}^{M}(-1)^{k+1}k\rho_k(M-k)^u>0.                  \tag{2.5}
\]

Indeed the positive amplitudes decrease strictly: their adjacent ratio
is at most \(2Q_N<1\), where
\(Q_N=(L+2)/((s+2)(L+1))\).  Since \(\mu_u>0\) by Note 1946,
\(\alpha_0^{[u]}=\mu_{u+1}/\mu_u>M\).  This proves only the first
diagonal; extending (2.5) through orthogonalization is the live issue.

## 3. Exact discrete Pearson summation and its hard wall

Put \(y=M-k\), \(r_y=\rho_{M-y}\), and
\(\nu_y=(-1)^{M-y}r_y\).  The coefficient ratio is exactly

\[
 r_{y-1}(y+s+1)(y+L)=r_y(y+L+1).                             \tag{3.1}
\]

Consequently every function \(F\) on \(\{0,\ldots,M\}\) satisfies
the finite Pearson--Ward identity

\[
 \boxed{
 \sum_{y=0}^{M}\nu_y(y+L+1)F(y)
 +\sum_{y=0}^{M-1}\nu_y(y+s+2)(y+L+1)F(y+1)
 =\nu_0(L+1)F(0).}                                           \tag{3.2}
\]

Taking \(F(y)=y^u(p_n^{[u]}(y))^2\) expresses the Jacobi numerator
using a shifted square and the exact lower hard-wall value in (3.2),
which vanishes for \(u>0\).
But the functional multiplying both squares remains signed, and
expanding \(p_n(y+1)\) introduces mixed lower-degree terms.  Thus
(3.2) does not by itself turn (2.3) into a positive sum of norms.

This obstruction is visible at the first nontrivial case.  For
\((N,u,n)=(1,0,1)\), the individual node contributions to

\[
 {\cal L}_0((x-(M-1))(p_1^{[0]}(x))^2)                       \tag{3.3}
\]

have both signs (29 positive and 29 negative nonzero terms).  Hence the
most direct nodewise-square proof of (2.1) already fails.  This does
not rule out a nonlocal square decomposition after summation, a
Christoffel--Darboux kernel identity, or a larger Pluecker relation.

## 4. Relation to the even--odd Gram pencil

Split the endpoint Gram matrix into its even- and odd-\(k\) positive
parts, \(H=E-O\), and put \(G=E+O>0\).  The base-row orientation is
equivalently an inertia statement for

\[
 C=G^{-1/2}OG^{-1/2},\qquad
 G^{-1/2}HG^{-1/2}=I-2C.                                    \tag{4.1}
\]

At order \(m\), exactly \(\lfloor m/2\rfloor\) generalized
eigenvalues of \(Ov=\lambda Gv\) must exceed \(1/2\).  This is a clean
spectral form of the base-row problem, but it does not alone settle the
diagonal problem.  If \(c_n\) is the coefficient vector of
\(p_n^{[u]}\) and \(XH\) is the one-step shifted moment form, then

\[
 \alpha_n^{[u]}={c_n^T(XH)c_n\over c_n^THc_n}.                \tag{4.2}
\]

Thus \(\alpha_n\) is a diagonal entry of multiplication in the
indefinite orthogonal basis.  The count in (4.1) controls denominator
inertia, but not the relative orientation of the \(X\)-weighted
numerator.  A spectral proof needs a joint angle/interlacing theorem
for \((H,XH)\) and the parity pencil, not only the count across
\(1/2\).

## 5. Precise remaining target

No counterexample to (2.1) occurs through the complete \(N\leq4\)
window.  The useful conjectural strengthening of Note 1957 is therefore

\[
 (-1)^nP_n(u)>0
 \quad(0\leq n<K(u+1)),                                     \tag{5.1}
\]

proved independently of the unknown row signs.  A successful Pearson
or spectral argument must reorganize (3.2) globally--for example into a
Christoffel--Darboux kernel or adjacent-partition sum--because neither
the original nodes nor the first Pearson shift has a local fixed sign.
Together with the base row, (5.1) would imply all shifts by Note 1957;
the present note supplies the exact numerator and identifies the first
local obstruction, but does not prove (5.1).

Run

    python tools/check-note1961-jacobi-pearson-numerator.py
