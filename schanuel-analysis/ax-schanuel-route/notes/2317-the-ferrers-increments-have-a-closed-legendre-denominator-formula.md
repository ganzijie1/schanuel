# The Ferrers increments have a closed Legendre-denominator formula

The Padé increments in Note 2316 simplify completely.  Define
\[
 Q_m(B)=\sum_{k=0}^m{m\choose k}^2B^k,
 \qquad R_m(B)=P_m(B)/Q_m(B),                         \tag{1}
\]
with `R_0=0`.  Direct subtraction, equivalently the discrete Wronskian of
the two Padé solutions, gives
\[
 \boxed{
 \Delta_m(B)=R_m(B)-R_{m-1}(B)
 ={2(B-1)^{2m-1}\over mQ_m(B)Q_{m-1}(B)}.}           \tag{2}
\]
This proves positivity without Gram theory and exposes every possible
denominator cancellation.

The denominator sequence is a Legendre specialization and obeys
\[
 mQ_m(B)=(2m-1)(B+1)Q_{m-1}(B)
          -(m-1)(B-1)^2Q_{m-2}(B).                   \tag{3}
\]
In particular, away from primes dividing `m(B-1)`, a prime factor of
`Q_m(B)` cannot simultaneously be hidden in both adjacent terms without
being constrained by (3).  This is the precise entry point for a
prime-block/content theorem.

For a Ferrers partition `lambda`, equation (5) of Note 2316 can now be
written in either telescoped form
\[
 R_\lambda
 =\sum_{a=1}^{\ell(\lambda)}\Delta_a(2)R_{\lambda_a}(3)
 =\sum_{b=1}^{\lambda_1}\Delta_b(3)R_{\lambda'_b}(2). \tag{4}
\]
Thus all internal cancellation in a row or column is already accounted for;
only cancellation among the exposed Legendre denominators remains.

Asymptotically,
\[
 Q_m(B)\asymp m^{-1/2}(1+\sqrt B)^{2m},
 \qquad
 \Delta_m(B)^{1/m}\longrightarrow
 \left({\sqrt B-1\over\sqrt B+1}\right)^2.           \tag{5}
\]
So (2) exactly matches the real-place contraction.  A successful
irrationality construction cannot come from contraction alone: it needs
systematic common content among the `Q_m(2)` and `Q_n(3)` factors in (4).

Checker: `tools/check-note2317-pade-increment-closed-form.py`.

