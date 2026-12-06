# Ferrers Gram projections are lower-ideal sums of one-variable Padé increments

The monomial Ferrers machine has an exact decomposition that removes every
matrix inverse from the arithmetic problem.

## 1. One-variable nested projections

In `L^2([1/B,1],dt/t)`, let `V_m=span(t,...,t^m)` and let `R_m(B)` be the
squared norm of the orthogonal projection of `1` onto `V_m`.  The classical
diagonal Padé formula gives
\[
 R_m(B)={P_m(B)\over Q_m(B)},\qquad
 Q_m(B)=\sum_{k=0}^m {m\choose k}^2B^k,               \tag{1}
\]
\[
 P_m(B)=2\sum_{k=0}^m {m\choose k}^2B^k
             (H_k-H_{m-k}).                           \tag{2}
\]
Put `R_0=0` and
\[
 \Delta_m(B)=R_m(B)-R_{m-1}(B)>0.                    \tag{3}
\]
Positivity follows independently of the formula because (3) is the squared
coefficient on the new orthogonal line `V_m minus V_{m-1}`.

## 2. Tensor orthogonalization respects Ferrers lower ideals

Let `lambda` be a Ferrers partition and
\[
 S_\lambda=span\{t^a u^b:1\le b\le\lambda_a\}.       \tag{4}
\]
Choose rational orthogonal generators `phi_a` of the successive lines in
the `t` flag and `psi_b` for the `u` flag.  Since `lambda` is lower closed,
the products `phi_a psi_b` with `(a,b)` in `lambda` form an orthogonal basis
of exactly `S_lambda`.  Moreover their projection coefficients factor.
Consequently the rational Schur root is
\[
 \boxed{
 R_\lambda=
 \sum_{a\ge1}\sum_{1\le b\le\lambda_a}
       \Delta_a(2)\Delta_b(3).}                       \tag{5}
\]
Thus
\[
 \log2\log3-R_\lambda>0                              \tag{6}
\]
is a positive omitted-tail sum.

Equation (5) is exact, not asymptotic.  It was checked against direct exact
Gram inversion for every Ferrers partition of sizes 1 through 8.  It explains
the aspect-ratio behavior in Note 2315 and turns the remaining arithmetic
question into prime valuations and common denominators of the increments
`Delta_m(2),Delta_m(3)`.  Any successful Ferrers family must obtain a common
content surplus in this lower-ideal sum; real-place shape optimization alone
cannot supply it.

Checker: `tools/check-note2316-ferrers-gram-pade-increments.py`.

