# Descent to the unit-leading discriminant still costs 16 per order

## The apparent escape through j

The standard modular discriminant has an integral q-expansion

\[
\Delta=q+O(q^2),
\]

and (j^{-1}=q+O(q^2)).  Their leading coefficient is one, so they might
seem to avoid the factor (16) in the level-two expansion
(\lambda=16q^{1/2}+\cdots).

In the theta generators

\[
X=\theta_3^4,\qquad Y=\theta_2^4,
\qquad F=XY(X-Y),
\]

the classical product identity is

\[
\theta_2^8\theta_3^8\theta_4^8=2^8\Delta.
\]

Since (\theta_4^4=X-Y), this becomes

\[
\boxed{F^2=256\Delta.}
\]

Likewise, with (E_4=X^2-XY+Y^2),

\[
\boxed{
j^{-1}=\frac{F^2}{256E_4^3}.
}

## Ramification and denominator are exactly balanced

The map (X(2)\to X(1)) identifies the three cusps and has cusp
ramification order two.  Accordingly, one order of (\Delta) or
(j^{-1}) represents two orders of the level-two cusp divisor (F).

But the integral change of lattice costs (256=16^2) for those two
orders.  Per level-two vanishing order, the cost is still

\[
\sqrt{256}=16.
\]

Thus pairing adjacent multiplicity levels before descending to (X(1))
does not change the finite/archimedean ledger.  It merely repackages the
same bad-prime factor in a unit-leading q-series.

**THEOREM.** Neither (\Delta) nor (j^{-1}) supplies a unit-leading
integral coordinate for the level-two theta flag at lower cost.  Cusp
ramification and the denominator (256) exactly preserve the factor 16
per (F)-order.

**BARRIER.** Descent along the scalar modular quotient cannot repair the
Green metric failure of Note 395.

**LIVE TARGET.** Any unit-leading coordinate with a genuine saving must
live in a non-scalar local system whose integral lattice shares the cusp
ramification across several horizontal directions.  Scalar modular
functions on (X(1)) and (X(2)) are exhausted by the identities above.
