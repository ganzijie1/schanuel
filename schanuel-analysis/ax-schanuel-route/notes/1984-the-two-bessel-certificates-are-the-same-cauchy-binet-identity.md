# Note 1984. The two Bessel certificates are the same Cauchy--Binet identity

## 1. Euler--Hankel and Toeplitz forms

Put

\[
 F(x)=\sum_{r\ge0}{(-1)^r x^r\over(r!)^2}=J_0(2\sqrt x),
 \qquad \theta=x{d\over dx},
\]

and define

\[
 \mathcal H_d(x)=\det[\theta^{i+j}F(x)]_{0\le i,j<d}.
\]

The same Bessel kernel also gives the Toeplitz determinant

\[
 \mathcal T_d(x)=\det[J_{i-j}(2\sqrt x)]_{0\le i,j<d}.
\]

These are not merely asymptotically related.  They differ by one explicit
monomial and sign.

## 2. Exact bridge

Let (M=d(d-1)/2).  Cauchy--Binet applied to the discrete moment matrix
gives

\[
 \mathcal H_d(x)=
 \sum_{0\le r_1<\cdots<r_d}
 \Delta(r)^2\prod_{a=1}^d{(-1)^{r_a}x^{r_a}\over(r_a!)^2}.
 \tag{2.1}
\]

Write

\[
 r_a=a-1+\lambda_{d+1-a}.
\]

Then (sum r_a=M+|\lambda|), and the hook determinant identity gives

\[
 {\Delta(r)\over\prod_a r_a!}={1\over h_\lambda}.
 \tag{2.2}
\]

Consequently

\[
 \mathcal H_d(x)=(-1)^M x^M
 \sum_{\ell(\lambda)\le d}{(-x)^{|\lambda|}\over h_\lambda^2}.
 \tag{2.3}
\]

Gessel's Schur--Bessel identity identifies the sum with
(mathcal T_d(x)).  Therefore

\[
 \boxed{\mathcal H_d(x)=(-1)^{d(d-1)/2}
 x^{d(d-1)/2}\mathcal T_d(x).}
 \tag{2.4}
\]

Thus the Toeplitz certificate of Note 1979 and the Euler--Hankel
certificate of Note 1980 are exactly the same positivity mechanism in two
normalizations.

## 3. The quartic square certificates coincide

For (d=4), put (A=J_0(2\sqrt x)), (D=J_1(2\sqrt x)), and
(G=\theta F=-\sqrt xD).  The Toeplitz formula becomes

\[
 \mathcal T_4(x)={1\over x^2}
 \left(4[\sqrt x(A^2+D^2)-AD]^2+D^4\right).
 \tag{3.1}
\]

Multiplication by (x^6), as prescribed by (2.4), gives

\[
 \mathcal H_4(x)=x^2
 \left(4x(xF^2+FG+G^2)^2+G^4\right),
 \tag{3.2}
\]

exactly the square certificate of Note 1980.

This bridge removes an apparent fork in the asymptotic program: there is
only one Bessel limiting invariant.  Any finite-(N) error theorem may be
proved in whichever normalization is more convenient, but its error must
still be controlled after the fourth-order cancellation.

Run

    python tools/check-note1984-bessel-bridge.py

The polynomial equivalence of the two quartic certificates is also checked
independently by Lean in `lean_checks/BesselQuarticBridgeCheck.lean`.
