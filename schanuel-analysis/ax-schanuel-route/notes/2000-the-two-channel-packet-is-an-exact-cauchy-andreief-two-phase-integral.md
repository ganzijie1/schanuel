# Note 2000. The two-channel packet is an exact Cauchy--Andreief two-phase integral

## 1. Purpose

The two-full-functional packet of Note 1910 is the first Catalan packet not
destroyed by reflection and not covered by the positive Hankel no-go.  Its
matrix entries were previously handled as finite beta sums.  This note turns
those sums into one exact integral whose large-order phase is visible.

For a polynomial (R\in\mathbf Z[x]), write

\[
 \Lambda_s(R)=sA(R)-B(R),\qquad
 A(R)={1\over e}\int_{-\infty}^{1}R(x)e^x\,dx,
 \quad B(R)=\int_{-\infty}^{0}R(x)e^x\,dx .             \tag{1.1}
\]

Thus

\[
 d\nu_s(x)=
 \begin{cases}
 (s/e-1)e^x\,dx,&x\le0,\\
 (s/e)e^x\,dx,&0\le x\le1
 \end{cases}                                           \tag{1.2}
\]

represents \(\Lambda_s\).  At (s=e+\pi) this is a positive measure, but
the row functions below are signed and therefore do not reduce to the
positive consecutive-Hankel determinant.

## 2. Exact beta-to-Cauchy conversion

Fix integers \(n,L\ge1\) and \(b_P,b_D,q\ge0\), and put

\[
 V_{mk}=B(m+b_P+k+1,q+1),\qquad
 W_{mk}=B(m+b_D+k+1,q+1)                               \tag{2.1}
\]

for (0\le m<L), (0\le k<n).  Let (P_r,D_r\in\mathbf Z[x]), and define
the two-channel matrix

\[
 C_{rk}(s)=\sum_{m=0}^{L-1}\Lambda_s(P_rx^m)V_{mk}
          +\sum_{m=0}^{L-1}\Lambda_s(D_rx^m)W_{mk}.    \tag{2.2}
\]

With the polynomial Cauchy kernel

\[
 K_L(z)=\sum_{m=0}^{L-1}z^m={1-z^L\over1-z},           \tag{2.3}
\]

the beta integral gives the exact identity

\[
 \boxed{
 C_{rk}(s)=\int_0^1\!\int_{-\infty}^{1}
 y^k(1-y)^qK_L(xy)\bigl(y^{b_P}P_r(x)+y^{b_D}D_r(x)\bigr)
 \,d\nu_s(x)\,dy .}                                  \tag{2.4}
\]

No limit or interchange of an infinite series occurs: (K_L) is a
polynomial.  In particular, (2.4) keeps all three pieces needed by the
route in one formula: the exact coefficient matching in \(\nu_s\), the
finite Cauchy lift, and the Catalan (P/D) row coupling.

## 3. One Andreief integral for the determinant

Set

\[
 \Phi_r(y;s)=(1-y)^q
 \int_{-\infty}^{1}K_L(xy)
 \bigl(y^{b_P}P_r(x)+y^{b_D}D_r(x)\bigr)
 \,d\nu_s(x).                                         \tag{3.1}
\]

Then (C_{rk}=\int_0^1\Phi_r(y;s)y^k\,dy).  Andreief's
identity therefore yields

\[
 \boxed{
 \det C_n(s)={1\over n!}\int_{[0,1]^n}
 \det\bigl(\Phi_r(y_j;s)\bigr)_{r,j=0}^{n-1}
 \prod_{1\le i<j\le n}(y_j-y_i)\,d\mathbf y .}       \tag{3.2}
\]

This is not a positive Gram formula: the first determinant is signed.  It
is precisely where a quadratic negative real-place energy may occur.  The
ordinary positive-Hankel countermodel at (s=3) does not determine the
sign or size of (3.2).

## 4. The Catalan rows have exactly two phases

For a row at distance (d\ge1) from the reflection centre, suppressing
its reflection sign \(\epsilon\in\{\pm1\}\), the Catalan pair is

\[
 P=(1-x)^h x^{C-1}T_d(1/x),\qquad
 D=\epsilon(1-x)^h x^{C-1}U_{d-1}(1/x).               \tag{4.1}
\]

Put (z=1/x), (\rho=(z^2-1)^{1/2}),
(\alpha=z+\rho), and (\alpha^{-1}=z-\rho).  The bracket in (2.4)
has the exact two-phase decomposition

\[
 \boxed{
 y^{b_P}T_d(z)+\epsilon y^{b_D}U_{d-1}(z)
 ={1\over2}\left(y^{b_P}+{\epsilon y^{b_D}\over\rho}\right)\alpha^d
 +{1\over2}\left(y^{b_P}-{\epsilon y^{b_D}\over\rho}\right)\alpha^{-d}.} \tag{4.2}
\]

At the centre \(d=0\), the bracket is simply \(y^{b_P}\).  The original
adjacent packet has \(b_D=b_P+1\), while allowing the two nonnegative
exponents to vary independently exposes an additional legitimate design
parameter without changing integer coefficient matching.  Formula (4.2) is the
same two-phase mechanism that makes reflection useful in the Catalan
determinant, now coupled to the exact (e+\pi) kernel.  It identifies the
correct saddle variables ((x,y,\pm)) and the only place where destructive
interference can beat the factorial content.

## 5. What is proved and what remains

Equations (2.4), (3.2), and (4.2) are unconditional exact identities.  They
replace a large beta/Cauchy--Binet sum by a single signed Coulomb-gas-type
integral and hence give a concrete analytic target for MKAS.

They do not prove negative primitive energy.  The remaining real-place
problem is to choose proportional parameters and a contour/chamber
decomposition for which the logarithmic energy of (3.2), after subtracting
the exact content and beta-denominator ledger of Note 1999, is strictly
negative.  A valid proof must also control cancellation between the two
phases in (4.2), rather than estimate their absolute values separately.

Run

    python tools/check-note2000-cauchy-andreief-two-phase.py

for exact finite symbolic checks of all three identities.
