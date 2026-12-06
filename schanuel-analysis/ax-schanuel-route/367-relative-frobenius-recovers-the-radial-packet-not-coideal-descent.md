# Relative Frobenius recovers the radial packet, not coideal descent

## The algebraic power supports

Assume

\[
q=(\log2)(\log3)\in\overline{\mathbb Q}
\]

and put

\[
W_q=\{y_1=2,\ y_2=3,\ x_1x_2=q\}.
\]

The coordinatewise power map sends this curve to

\[
[k]W_q=
\{y_1=2^k,\ y_2=3^k,\ x_1x_2=k^2q\}.
\]

Every support has geometric degree two.  In particular, this family is
better than a positive-dimensional pure toric support, whose degree under
$[k]$ grows like a power of $k$.  The points

\[
(k\log2,k\log3,2^k,3^k)
\]

are genuine exponential points on these algebraic supports.

This is exactly the relative radial packet of Notes 47, 51, and 182.  Its
mixed Hilbert ledger has a strict parameter region: after quotienting by
automatic equations, one can impose many radial jets while retaining a
large source kernel and an analytic gain of order

\[
NT\log(T/L).
\]

Thus the power supports are not useless.  They already underlie the
strongest quantitative Ax--Schanuel/auxiliary-function branch in the
project.

## Power propagation is weighted-homogeneous

Introduce an algebraic coordinate $Q$ for the varying product value and
write

\[
P=XY-Q.
\]

Scaling only the first logarithm forces $Q$ to scale with it:

\[
(X,Y,Q)\longmapsto(kX,Y,kQ).
\]

Its infinitesimal generator is

\[
E_1=X\partial_X+Q\partial_Q,
\qquad E_1P=P.
\]

Scaling both logarithms gives

\[
E_{12}=X\partial_X+Y\partial_Y+2Q\partial_Q,
\qquad E_{12}P=2P.
\]

Hence every power/Frobenius direction preserves the relation ideal by
weighted homogeneity.  It never lowers the logarithmic degree.

By contrast, a Betti/Kummer translation has generator

\[
\delta_X=Z\partial_X,
\qquad
\delta_XP=ZY.
\]

This degree-lowering term is what would contradict $P=0$.  Weighted Euler
stability gives only another copy of $P=0$ and is tautological.

The identities are checked in
`check-power-orbit-euler-stability.py`.

## Arithmetic size of the packet

Although the geometric degree of $[k]W_q$ stays bounded, its arithmetic
presentation does not: the constants $2^k,3^k$ have height linear in $k$,
and pulling a Laurent box back under $[k]$ changes its toric filtration
from $L$ to $kL$.  The radial Hilbert and height ledgers of Notes 177 and
182 already include these terms and still leave a conditional strict
margin.

Choosing Frobenius-return exponents $k=1+hp^r$ adds $p$-adic closeness of
size $r\log p$, but $\log k=r\log p+O(1)$.  Note 274 proves that this local
gain is exactly critical relative to the power-map complexity.  Therefore
Frobenius return supplies no extra surplus beyond the existing radial
packet.

## Consequence for exceptional intersections

The union of radial flows starting on $W_q$ is Zariski dense in the full
ambient group (Note 52).  Consequently there is no low-dimensional
$R$-stable algebraic obstruction containing the whole support.  This is
the correct geometric input for a relative $D$-property argument.

What remains unresolved is pointed: the abundant radial-jet kernel may
still lie entirely in the hyperplane of sections vanishing at the identity
anchor.  Later determinant calculations reduce this to a primitive
partial-Hasse/Plucker maximum-slope problem; Note 271 shows that the raw
factorial content is of the same leading size as the analytic collision
gain.

**THEOREM.**  Relative Frobenius does not create a new arithmetic operator
for the logarithm product.  After algebraizing its changing product value,
it is precisely the weighted radial/power packet already studied, and its
infinitesimal action preserves $XY-Q$ rather than producing the required
first-order coideal boundary $ZY$.

**REFINED TARGET.**  A successful arithmetic correspondence must have a
non-Euler, degree-lowering component on the Kummer relation while retaining
the bounded-degree relative supports.  Equivalently, it must mix power
motion with a genuine Betti translation, not merely rescale the Tate
weights.
