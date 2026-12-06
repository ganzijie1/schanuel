# Hypergeometric-to-Airy confluence pays the turning-point denominator

## Status

- **THEOREM:** a second-order large-parameter equation near a simple turning
  point has an Airy associated graded after the ramified scaling
  (x-x_0=N^{-2/3}\xi\).
- **THEOREM:** for (N=p^k\), this scaling has negative (p)-adic valuation
  (-2k/3\); the integral lattice must pay exactly this denominator.
- **BARRIER:** ordinary hypergeometric confluence supplies an analytic Airy
  limit but not a primitive integral theta-to-Airy map. Its apparent finite
  slope is product-formula neutral unless an additional cancellation theorem
  removes the turning-point denominator.
- **OPEN:** find an integral Rees/nearby-cycle normalization whose extension
  class remains primitive after the ramified scaling.

## 1. Exact turning-point scaling

Consider a large-parameter equation

\[
 y''=N^2q(x)y,
\]

with a simple turning point (q(x_0)=0\), (q'(x_0)=c\ne0\). Write

\[
 x=x_0+c^{-1/3}N^{-2/3}\xi.
\]

Since (d/dx=c^{1/3}N^{2/3}d/d\xi\), one obtains

\[
 y_{\xi\xi}=\left(\xi+O(N^{-2/3}\xi^2)\right)y. \tag{1.1}
\]

The associated graded as (N\to\infty\) is the Airy equation
(y_{\xi\xi}=\xi y\). This is the precise mechanism behind the classical
hypergeometric-to-Airy turning-point limit.

## 2. Integral ledger at a fixed prime

Take (N=p^k\). In a cubic ramified extension containing (N^{1/3}\), the
coordinate scale satisfies

\[
 v_p(N^{-2/3})=-\frac{2k}{3}.                 \tag{2.1}
\]

Thus every first Hasse derivative in the Airy coordinate costs
(2k/3\), and a depth-(r\) jet costs (2kr/3\). Clearing these denominators
is exactly the size of the positive Airy layer one hoped to import. Hence the
bare confluence is determinant-balanced.

If instead (p\nmid N\), the scaling is (p)-adically a unit and preserves
the lattice, but then it supplies no growing fixed-(p) elementary divisor.
The two desired effects cannot be obtained from the scaling alone.

## 3. Consequence for the theta bridge

The Legendre theta/Gauss--Manin equation is a fixed Gauss hypergeometric
system. Reaching Airy requires a growing weight/symmetric-power or another
large parameter followed by (1.1). Therefore confluence can explain the
*analytic form* of the Airy block, but it does not by itself construct the
specialization-sensitive primitive Ext map of Note 822.

A viable confluence bridge would need an extra theorem: after forming the
full Hasse--Bockstein determinant, the (N^{-2/3}) coordinate denominators
must cancel integrally while the nonsplit extension class survives. Without
that determinant-level cancellation, confluence is another product-formula
neutral comparison factor.

