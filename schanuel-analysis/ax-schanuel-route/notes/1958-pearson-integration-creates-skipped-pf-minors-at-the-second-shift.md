# Note 1958. Pearson integration creates skipped PF minors at the second shift

## 1. Exact Pearson equation

Let (g(x)dx) be the corrected positive logarithmic measure.  Apart
from a positive constant its bilateral Laplace transform is

\[
 Q(t)={\Gamma(s+2+t)\Gamma(1+t)\Gamma(L-t)
 \over\Gamma(L)(L+1+t)}.
\]

Thus

\[
 (L-t-1)(L+t+2)Q(t+1)
 =(t+s+2)(t+1)(t+L+1)Q(t).                       \tag{1.1}
\]

Put (D=d/dx, z=e^x), and

\[
 \phi=(L+1-D)g.
\]

Equation (1.1) is exactly

\[
 \boxed{z(D+L)\phi=(s+2-D)(1-D)\phi},            \tag{1.2}
\]

or

\[
 \boxed{\phi''=(z+s+3)\phi'+(Lz-s-2)\phi.}      \tag{1.3}
\]

The coefficient (Lz-s-2) changes sign at
(z=(s+2)/L\in(0,1)).  Clearing the Hausdorff denominator therefore
does not produce a positive Sturm operator on the whole low sector.

## 2. The scalar Ward identity has no lost endpoint term

For every polynomial test function (f), integration by parts in
(1.2) gives

\[
 \boxed{
 \langle g,(L+1+D)z(L-1-D)f\rangle
 =\langle g,(L+1+D)(s+2+D)(1+D)f\rangle.}         \tag{2.1}
\]

For (f=z^k), this is (1.1).  In the application

\[
 h=(z-1)^M,qquad M=L-1,
\]

the factor ((L-1-D)h=(M-D)h) cancels the leading term before the
extra multiplication by (z).  Hence no divergent (L)-th moment or
discarded endpoint boundary is hidden in (2.1).

## 3. Global integration creates skipped flags

Write

\[
 A_{m,r}=\det[h^{(r+i)}(x_a)]_{0\le i<m,1\le a\le m},
\]

\[
 K_m=\det[\psi_j(x_a)]_{1\le a\le m,0\le j<m},
 \qquad\psi_j=(-1)^jg^{(j)}.
\]

Differentiating all particle coordinates gives

\[
 \sum_a\partial_{x_a}A_{m,r}
 =\det[h^{(r)},\ldots,h^{(r+m-2)},h^{(r+m)}],     \tag{3.1}
\]

\[
 \sum_a\partial_{x_a}K_m
 =-\det[\psi_0,\ldots,\psi_{m-2},\psi_m].         \tag{3.2}
\]

Every earlier differentiated row or column vanishes by repetition.
Collision boundaries vanish by alternation and the tails vanish by
the Gamma--Beta decay.  One global integration by parts therefore says

\[
 \boxed{\int A_{m,r}^{\rm gap}K_m
       =\int A_{m,r}K_m^{\rm gap}.}               \tag{3.3}
\]

It does not lower (r=2) to (r=0,1).  It enlarges the state space
to skipped derivative flags.  Iteration generates partition-indexed
Toda/Pluecker minors.

## 4. Minimal compound obstruction

The failure is already explicit for two particles after passage to
the second-order density (phi).  Put

\[
 W_{02}=\det\begin{pmatrix}\phi_1&\phi_1''\\
                            \phi_2&\phi_2''\end{pmatrix}.
\]

With (a_i=z_i+s+3), equation (1.3) gives

\[
 \boxed{W_{02}=a_2\phi_1\phi_2'-a_1\phi_2\phi_1'
              +L(z_2-z_1)\phi_1\phi_2.}          \tag{4.1}
\]

For the consecutive PF minor

\[
 K_2^\phi=-\phi_1\phi_2'+\phi_2\phi_1'\ge0,
\]

this becomes

\[
 W_{02}=-a_2K_2^\phi+(z_2-z_1)\phi_2\phi_1'
              +L(z_2-z_1)\phi_1\phi_2.           \tag{4.2}
\]

The cross derivative (phi_2\phi_1') has no PF sign.  Eliminating
with (a_1) instead merely leaves (phi_1\phi_2').  Thus the first
skipped minor is not a nonnegative combination of the consecutive PF
minor and product densities.

Consequently one Pearson step cannot turn the sign-changing (r=2)
residual of Note 1955 into a positive combination of the known
(r=0,1) families and a positive boundary term.  The minimal compound
closure obstruction is (m=2), not a missing endpoint correction.
A larger Toda system may still possess a nonlocal full-packet identity.

Run

    python tools/check-note1958-pearson-skipped-pf-minors.py

