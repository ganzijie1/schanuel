# The cusp Green contraction is cancelled by the integral 16

## The tempting cusp nome

At the target (\lambda=-1/2), choose the inverse modular parameter

\[
\tau=1+1.170159377303134\ldots i.
\]

The modular transformation (\tau_1=-1/\tau) sends the cusp
(\lambda=1) to the standard cusp (\lambda=0).  Its nome is

\[
q_1=e^{\pi i\tau_1},
\]

with

\[
|q_1|=0.21190863378402882568\ldots .
\]

The transformed lambda value is checked numerically to be

\[
\lambda(\tau_1)=1-(-1/2)=3/2.
\]

If the cusp Newton flag of Note 394 could be normalized directly in
powers of (q_1), its combination with the Gauss--Manin boundary would
have the attractive factor

\[
|q_1|\frac{\log864}{2}
=0.7164178238342802\ldots<1.
\]

This would give quadratic-in-level archimedean contraction.

## The integral theta coordinate charges 16 at every order

However, the standard theta expansion at this cusp is

\[
1-\lambda=16q_1+O(q_1^2).
\]

Consequently the order-(s) Hasse functional in the nome differs from
the integral algebraic cusp functional by the leading factor (16^s).
For the full Newton flag the determinant cost is

\[
16^{S_m},
\qquad S_m=\frac{m(m+1)}2.
\]

It occurs at exactly the same quadratic scale as the hoped-for Green
contraction.  The corrected one-level factor is

\[
16|q_1|\frac{\log864}{2}
=11.46268518134848\ldots>1.
\]

Thus the sign reverses decisively after the integral lattice is restored.
The numerical inversion and both factors are checked in
`check-cusp-nome-cost.py`.

This is the analytic version of the cancellation found in Note 374:
passing from the normalized cusp generator to the global theta generator
costs (Y=16Z).  The same bad-prime factor reappears once per multiplicity
level.

**THEOREM.** The standard Green/nome metric at the cusp (\lambda=1)
cannot make the Smith-normalized mixed determinant of Note 394 contract.
Its apparent factor (0.7164\ldots) omits the mandatory integral leading
coefficient (16).

**BARRIER.** Ordinary modular uniformization does not supply free analytic
smallness.  Its cusp capacity is exactly tied to the 2-adic theta lattice.

**REVISED LIVE TARGET.** A useful analytic coordinate must have unit
leading coefficient in the relevant integral local system, or its finite
cost must be shared across several independent directions instead of paid
once per level.  Possible remaining carriers are an ordinary (p)-adic
unit-root quotient, a higher-rank semistable local system, or a Green
kernel whose divisor is not the standard theta cusp divisor.
