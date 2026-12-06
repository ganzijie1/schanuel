# The standalone carrier determinant retains the Eisenstein main height

## 1. What the exact factorization does not imply

Note 419 gives the exact rational identity

\[
 \mathscr D_m=
 \pm2^{-\binom{m+3}{4}}
 q^{E_{m+1}}
 \prod_s w_s(-1/2)^{q_{m,s}}.                           \tag{1.1}
\]

The first two factors are of quartic exponential scale.  It is tempting to
regard the last factor as only the positive
(m^3\log m) theta correction of Note 412.  That inference is false.

Note 412 proves the **relative** metrized estimate

\[
 \log\|w_k\|_1
 \le\log\|P_k\|_1+\log\|S_k\|_1-log d_k+\log k.        \tag{1.2}
\]

The positive theta surplus is the saving (log d_k-log k) relative to the
two Eisenstein input lines.  Equation (1.2) does not remove the main heights
(log\|P_k\|_1+log\|S_k\|_1).  A determinant made directly from primitive
carriers (w_k) still contains them.

## 2. Exact finite-scale diagnosis

Using the exact integral carrier polynomials and rational evaluation at
(\lambda=-1/2), `check-separated-jet-determinant-scale.py` evaluates the
logarithm of (1.1), with the actual value
(q=\log2\log3) used only as a real scale diagnostic.

The total logarithm is negative through (m=20), but becomes positive by
(m=24).  The ratio

\[
 \frac{
   \sum_s q_{m,s}\log|w_s(-1/2)|
 }{
   \binom{m+3}{4}\log2-E_{m+1}\log q
 }
\]

is approximately (0.849) at (m=20), (1.096) at (m=24), and (3.091)
at (m=76).  All carrier values in this test are exact rationals; only the
displayed logarithms and the substitution of the real (q) are numerical.

This finite calculation is not an asymptotic theorem.  It is nevertheless a
decisive audit of the proposed implication: the standalone determinant is
not the small determinant required for a product-formula contradiction.

## 3. The missing determinant-line cancellation

The balanced carrier is the primitive Pluecker coordinate

\[
 P_kS_k'-S_kP_k'=d_kw_k.                                \tag{3.1}
\]

To use the strict surplus of Note 412, the global construction must retain
the source metric in (3.1) and cancel its common Eisenstein main height.  One
needs one of the following equivalent structures:

1. a block interpolation determinant whose Schur/Pluecker quotient contains
   (d_k) but cancels the common (P_k,S_k) boundary coordinates;
2. an integral morphism of determinant lines in which the Arakelov degree of
   the source (\langle P_k,S_k\rangle) is subtracted before convolution; or
3. a normalized spectral block whose Smith denominator pays exactly the
   Eisenstein normalization, with no surviving central Bernoulli numerator
   height.

The direct primitive-carrier columns of Note 417 provide none of these
cancellations by themselves.

## 4. Revised status of the strict lift

Notes 416--419 rigorously close:

- all-weight target nonvanishing;
- explicit integral separated-jet rank;
- cancellation of the transcendental target coordinates;
- unit Newton/Hasse tangential covolume; and
- exact rational factorization of the resulting local determinant.

They do **not** close the global metrized Pluecker-height gate.  The live
target is now sharper than before: combine the unit Laurent-diamond jet block
with a two-input balanced Eisenstein determinant line so that the input main
heights cancel, while the convolved divisor

\[
 \frac13m^3\log m
\]

and the net derivative-corrected surplus

\[
 \frac16m^3\log m
\]

remain.  Only after that cancellation may the quartic critical-wall
comparison of Note 401 be invoked.

