# Diagonal Padé smallness is exactly reciprocal to its integral height at leading order

## Status

- **THEOREM:** the leading Padé error coefficient times the integral normalization height is exactly `1/(2n+1)`.
- **BARRIER:** scalar diagonal Padé supplies no `n log n` surplus after its own coefficient lattice is charged.
- **REDUCTION:** a Schanuel determinant needs an independent finite-place or multi-conjugate gain; Padé can provide the archimedean carrier but not the strict inequality.

## 1. Exact leading remainder

For the integral polynomials of Notes 781--782,

\[
 E_n(z)=P_n(z)-e^zP_n(-z)
 ={(-1)^{n+1}z^{2n+1}\over n!}
   \int_0^1t^n(1-t)^ne^{tz}\,dt.                    \tag{1}
\]

At `z=0` the beta integral is

\[
 \int_0^1t^n(1-t)^n,dt={n!^2\over(2n+1)!}.
\]

Therefore

\[
 [z^{2n+1}]E_n(z)
 =(-1)^{n+1}{n!\over(2n+1)!}.                        \tag{2}
\]

The constant coefficient, and natural integral height scale, of `P_n` is

\[
 c_n=P_n(0)={(2n)!\over n!}.                         \tag{3}
\]

Multiplying (2) and (3) gives the exact identity

\[
 \boxed{
 c_n[z^{2n+1}]E_n(z)={(-1)^{n+1}\over2n+1}.}         \tag{4}
\]

## 2. Uniform bounded-centre form

For `z` in a fixed compact set, the beta probability measure gives

\[
 e^{-|z|}{n!^2\over(2n+1)!}
 \le
 \left|\int_0^1t^n(1-t)^ne^{tz}dt\right|
 \le
 e^{|z|}{n!^2\over(2n+1)!}                           \tag{5}
\]

when `z` is real; the upper bound holds for complex `z`, while a complex
lower bound requires excluding cancellation.  In every case the standard
upper estimate is

\[
 \log|E_n(z)|
 \le -\log c_n-log(2n+1)+(2n+1)\log|z|+O_z(1).       \tag{6}
\]

At a fixed nonzero bounded centre, Padé smallness cancels its own integral
coefficient height to leading `n log n` order.  The uncharged remainder is
only logarithmic (plus the centre-dependent exponential term).

## 3. Arithmetic interpretation

For a rationality proof of `e^alpha`, a hypothetical fixed denominator of
the target does not grow with `n`; then the extra factor `1/(2n+1)` in (4)
is enough to force a nonzero integer below one.  This is why the critical
balance still proves irrationality.

For the present route, however, one must also pay for at least one of:

- algebraic specialization height and all conjugate embeddings;
- a positive-dimensional circuit coefficient field;
- a terminal partial Pluecker lattice;
- the radial ordinary/Hasse exchange charge.

Each is larger than `O(log n)`.  Hence (4) proves that diagonal Padé cannot
pay any of them from an uncounted factorial reserve.

## 4. Compatibility with the previous no-go results

The same criticality appears in three equivalent forms:

1. Note 786: adjacent residuals have a unit Bezout relation;
2. Note 787: every finite Hasse prolongation is a unit gauge;
3. Note 788: an integral Pascal/block realization multiplies back the
   terminal Cauchy saving.

Equation (4) is the one-row metric version.  Together these statements
close scalar diagonal Padé as the source of the strict arithmetic surplus.

Padé remains useful as a selected-complex comparison column and as an
explicit exponential-period carrier.  A successful proof must pair it
with a divisor that is independent of (3)--(4), such as a genuine
theta/Kummer successive-quotient Fitting divisor surviving saturation and
the circuit Schur complement.

