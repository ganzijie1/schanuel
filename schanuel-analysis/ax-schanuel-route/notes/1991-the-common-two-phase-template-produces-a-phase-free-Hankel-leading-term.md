# Note 1991. The common two-phase template produces a phase-free Hankel leading term

## 1. Expand the invariant, not a single ODE state

Put

\[
 x=x_N={16N^2\over62N+1},\qquad t=\sqrt{x},\qquad
 D=114N,
\]

and write the seven entries needed by the fourth Hankel determinant as

\[
 q_j=(1+\theta/D)\theta^jh_N(1),\qquad 0\le j\le6.       \tag{1.1}
\]

Notes 1989--1990 produce two conjugate endpoint branches on a compact
contour.  The algebraic interface required from their joint inner-endpoint
and outer-Gaussian analysis is the simultaneous template

\[
 q_j={\cal A}_Nt^{j-1/2}
 \sum_{\sigma=\pm1}w_\sigma(\sigma i)^j
 \left[1+{a_\sigma+b_\sigma j+c_\sigma j^2\over t}
            +O(t^{-2})\right],                         \tag{1.2}
\]

uniformly for all seven `j`.  Reality gives conjugate branches.  Their
rapid phase may be placed in

\[
 w_+=p e^{i\Phi},\qquad w_-=q e^{-i\Phi};               \tag{1.3}
\]

for which `pq>0` in the real conjugate case.  No branch is discarded.

The inner saddle width is `N^-1/4`.  Gaussian parity removes the first odd
local power, so the first relative correction in (1.2) is

\[
 t^{-1}=N^{-1/2}=N^{-2/4}.                              \tag{1.4}
\]

Thus the seven moments must be computed exactly through the second
`N^-1/4` step, with a uniform remainder of relative order
`N^-1=t^-2`.

## 2. Only the quadratic moment jet survives

Let `epsilon=t^-1`, remove the common powers in (1.2), and form

\[
 S_{rs}=\sum_{\sigma=\pm1}w_\sigma(\sigma i)^{r+s}
 [1+\epsilon\{a_\sigma+b_\sigma(r+s)
                    +c_\sigma(r+s)^2\}],
 \quad0\le r,s<4.                                      \tag{2.1}
\]

Direct symbolic expansion gives the exact identity

\[
 [\epsilon^0]\det S=[\epsilon^1]\det S=0,             \tag{2.2}
\]

\[
 \boxed{
 [\epsilon^2]\det S
 =1024\,c_+c_-\,p^2q^2.}                            \tag{2.3}
\]

In particular the phase `Phi` and all four constant/linear coefficients
`a_sigma,b_sigma` cancel.  This is the confluent two-node mechanism: the
leading two pure exponentials have Hankel rank two, and the quadratic
moment jet supplies one derivative direction at each node.

Arbitrary bounded `O(epsilon^2)` errors in the seven entries cannot alter
(2.3).  Since the unperturbed matrix has rank two, inserting one such error
still requires one `O(epsilon)` correction to reach rank four; it first
contributes at `O(epsilon^3)`.  The checker verifies this with seven
independent symbolic remainder variables.

## 3. The Bessel branches give the positive constant 64

For

\[
 F(x)=J_0(2\sqrt x),\qquad \Phi=2t-\pi/4,
\]

the two Debye branches begin as

\[
 F_\sigma={e^{\sigma i\Phi}\over2\sqrt\pi}\,t^{-1/2}
 \left(1- {\sigma i\over16t}+O(t^{-2})\right).          \tag{3.1}
\]

If

\[
 \theta^jF_\sigma={e^{\sigma i\Phi}\over2\sqrt\pi}
 t^{j-1/2}(\sigma i)^j
 [1+\alpha_{j,\sigma}/t+O(t^{-2})],                    \tag{3.2}
\]

then `theta=(t/2)d/dt` gives

\[
 \alpha_{j,\sigma}
 =-\sigma i\left({1\over16}+{j(j-2)\over4}\right).    \tag{3.3}
\]

Applying `(1+theta/D)` only adds a constant in `j`, namely
`sigma i t^2/D`.  Hence the quadratic coefficients are

\[
 c_+=-{i\over4},\qquad c_-={i\over4},\qquad
 c_+c_-={1\over16}.                                    \tag{3.4}
\]

Equations (2.3)--(3.4) give

\[
 \det S={64\over t^2}+O(t^{-3}),                       \tag{3.5}
\]

independently of `Phi` and of the constant amplitude correction.  Factoring
the powers of `t` from the four rows and columns yields

\[
 \det(q_{r+s})
 ={4\over\pi^2}t^8+O(t^7)
 ={4\over\pi^2}x^4+O(x^{7/2}).                         \tag{3.6}
\]

This is exactly the leading term of Note 1980's identity

\[
 x^2\{4x(xF^2+FG+G^2)^2+G^4\}.                        \tag{3.7}
\]

Thus the invariant-first two-branch calculation and the exact Bessel SOS
are the same leading certificate.  Most importantly, the leading constant
is phase independent and strictly positive.

## 4. What Note 1990 proves, and the precise missing estimate

The conclusion above is a proved symbolic template theorem, not yet a
finite-`N` positivity theorem for `h_N`.  Note 1990 currently replaces the
Legendre endpoint by its two leading branches with branchwise relative
error

\[
 O(\lambda^{-1})=O(t^{-1}).                             \tag{4.1}
\]

That is exactly the order whose quadratic `j`-jet determines (2.3).
The derivative bounds in Note 1990 allow this error to differ among the
seven moments, so they do not yet identify `c_+c_-` and cannot justify
substituting 64 into the finite determinant.

The remaining analytic lemma is now sharp and finite:

1. carry the inner Legendre endpoint expansion through its first
   stationary-phase correction;
2. combine it with the first outer Gaussian correction before separating
   the seven moments;
3. prove that the resulting common two-branch expansion has
   `c_+=-i/4,c_-=i/4` (constant and linear jets may be arbitrary); and
4. give a simultaneous relative `O(t^-2)` remainder for `j=0,...,6`, plus
   the remote-arc estimates already organized in Notes 1989--1990.

Once this lemma is established, (2.3) gives

\[
 \det(q_{r+s})=
 64{\cal A}_N^4p^2q^2t^8\{1+O(t^{-1})\}>0             \tag{4.2}
\]

for all sufficiently large `N`; the remaining finite range can be closed
by the exact integer checker.  Until that `O(t^-2)` seven-moment lemma is
proved, (3.6) remains the formal leading invariant and must not be quoted
as an all-`N` result.

Run

    python tools/check-note1991-two-branch-hankel-template.py
