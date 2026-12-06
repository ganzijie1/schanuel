# Multilevel theta splits into an lcm barcode and a multiplicity residual

Let \(P_M\) be the radial-primitive shell product of Note 2390 and write

\[
 R_{M-1}=\prod_{m=2}^{M-1}\Sigma_m.
\]

For each historical shell define

\[
 G_{M,m}=\gcd(P_M,\Sigma_m)
\]

and form the persistent lcm

\[
 L_M=\operatorname{lcm}_{2\le m<M}G_{M,m}.
\tag{2392.1}
\]

Prime by prime,

\[
 v_p(L_M)
 =
 \min\left(v_p(P_M),\max_{m<M}v_p(\Sigma_m)\right).
\tag{2392.2}
\]

The exact cross-ray overlap is

\[
 X_M:=\gcd(P_M,R_{M-1}),
\]

with valuation

\[
 v_p(X_M)
 =
 \min\left(v_p(P_M),\sum_{m<M}v_p(\Sigma_m)\right).
\tag{2392.3}
\]

Thus \(L_M\mid X_M\), and the quotient

\[
 E_M=X_M/L_M
\tag{2392.4}
\]

is exactly the multiplicity which is invisible if one retains only the
highest historical shell.

This gives the canonical two-part theta decomposition

\[
 \boxed{X_M=L_ME_M.}
\tag{2392.5}
\]

It is not an estimate and involves no choice of matching.

## Interpretation

The lcm packet \(L_M\) retains one longest \(p\)-adic bar for each prime.
The residual \(E_M\) records the extra length obtained when the same prime
appears in several old shells.  Hence:

* bounding each \(G_{M,m}\) and multiplying is invalid because it counts
  the same bar repeatedly;
* passing to the lcm is the arithmetic form of a multilevel theta lift;
* \(E_M\) is precisely the remaining “lift through multiplicity” term.

The residual is not supported only on primes dividing \(M\).  For example,
the exact computations contain isolated primes comparable to \(M^2\).
Thus a small-prime LTE argument alone cannot prove its bound.

## Quantitative target

By Note 2390 it is sufficient to prove

\[
 \log L_M+\log E_M
 <
 \left(
 \left(\frac9{\pi^2}-\frac12\right)\log6
o(1)
 \right)M^2.
\tag{2392.6}
\]

The right-hand constant is

\[
 0.738008977\ldots.
\]

Exact computation through \(M=40\) gives

\[
 \max\frac{\log L_M}{M^2}=0.488009\ldots,
\qquad
 \max\frac{\log E_M}{M^2}=0.128755\ldots.
\tag{2392.7}
\]

The maxima occur at small and not necessarily equal values of \(M\).
For \(M\ge20\), the residual is usually zero and otherwise below
\(0.009M^2\) in the checked range.

This separates the final theorem into two realistic statements:

1. a **distinct-bar bound** for the lcm \(L_M\);
2. a **multiplicity-lift bound** \(\log E_M=o(M^2)\).

The second is exactly where LTE and theta lifting belong.  The first is
the genuinely geometric cross-ray exceptional-intersection estimate.

## Verification

Run

    python tools/check-note2392-theta-lcm-and-multiplicity-residual.py
