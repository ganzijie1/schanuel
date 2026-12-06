# Note 2222. Two-marker Hermite separation proves algebraic shifted-Ferrers completion

> **Status correction (Note 2223).**  The marker Hermite separation is
> algebraically correct, but applying it to isolate the beta block is
> impossible: an isolated nonconstant \(Z(\log2)\) block cannot be a
> block of a number-field matrix.  Therefore this note does not prove
> ASFC or the claimed global contradiction.

## 1. Two algebraic marker centers

Adjoin two additive marker variables \(x_0,x_1\) and use two algebraic
centers

\[
 R=(0,1),\qquad B=(1,0).                            \tag{1.1}
\]

The first center carries the shifted relation/Ferrers rows of Note 2221;
the second carries the beta rows of Note 2220.  Their torus coordinates
may be chosen distinct, so the character-separation hypothesis of the
reference interpolation theorem is preserved.

Let \(q=(q_0,q_1)\) have both coordinates even.  Use marker Hasse row
\([u_0^{q_0}u_1^{q_1}]\) at each center and multiply the two prescribed
column families by

\[
 M_R(q)=x_0^{q_0}x_1^{q_1+1},qquad
 M_B(q)=x_0^{q_0+1}x_1^{q_1}.                       \tag{1.2}
\]

All coefficients are integers and the degree shift is one.

## 2. Exact channel separation

At \(R\), the beta marker has zero coefficient in the selected row:

\[
 [u^q]M_B(q')(R+u)=0                               \tag{2.1}
\]

for all even \(q,q'\), because a nonzero coefficient in the \(x_0\)
coordinate at zero would require \(q_0=q'_0+1\), an even--odd
impossibility.  Similarly, at \(B\),

\[
 [u^q]M_R(q')(B+u)=0                               \tag{2.2}
\]

because it would require \(q_1=q'_1+1\).

Thus the relation and beta channel cross-blocks vanish identically, not
only asymptotically.

Within the relation channel, a nonzero entry requires \(q_0=q'_0\) and
\(q_1\le q'_1+1\).  Since both are even, this is \(q_1\le q'_1\).
Ordering by \(q_1\) makes the marker matrix triangular, with diagonal

\[
 [u^q]M_R(q)(R+u)=q_1+1.                            \tag{2.3}
\]

Within the beta channel, ordering by \(q_0\) gives a triangular matrix
with diagonal

\[
 [u^q]M_B(q)(B+u)=q_0+1.                            \tag{2.4}
\]

Consequently the marker determinant is explicit and nonzero.

## 3. The complete prescribed determinant

For every retained marker/transverse packet, use:

* at \(R\), the one-dimensional \(r\)-shifted Ferrers chain of
  Note 2221, with determinant \(\varepsilon_r^m\);
* at \(B\), the Bezout-channel beta block of Note 2220.

Equations (2.1)--(2.4) make their union block triangular before any
kernel completion.  After completing only the ordinary interpolation
quotient, the determinant is

\[
 \boxed{
 \Delta_H=
 \left(\prod_{q\in\mathcal Q_R}(q_1+1)^m\right)
 \left(\prod_{q\in\mathcal Q_B}(q_0+1)^m\right)
 \varepsilon_r^{mB_H}
 \left(\prod_{q\in\mathcal Q_B}\det Z_q(\log2)\right)
 \det D_H.}                                          \tag{3.1}
\]

Every prescribed column is an integer marker monomial times a rational
polynomial column of the original construction.  Hence it belongs to the
algebraic interpolation lattice before the logarithmic analytic rewrite.
No column coefficient contains \(a\), \(\log2\), or another period.

## 4. Density and height

Restricting both marker jet coordinates to even integers loses the fixed
factor \(1/4\), not asymptotic density.  The one-step exponent shifts in
(1.2) erode the weighted simplex by \(O(1/H)\).  Therefore the number
\(B_H\) of disjoint packets remains of the same leading order as in
Note 2220.

The logarithm of the marker diagonal in (3.1) is

\[
 O(B_Hm\log H)=o(B_Hm^2)                            \tag{4.1}
\]

because the beta order is proportional to \(H\).  Marker coefficients
introduce no denominator and no coefficient-height term.  The fixed
factor \(\varepsilon_r^{mB_H}\) also costs only \(O(B_Hm)\).

Thus Note 2220's strict beta gain survives unchanged at leading order.

## 5. ASFC

Sections 1--4 prove the algebraic shifted-Ferrers completion requested in
Note 2221, subject only to the already used reference surjectivity for
the ordinary complement.  The two marker variables form an explicit
Hermite tensor factor; their triangular determinant proves surjectivity
in those directions and does not require a new collision estimate.

Accordingly, if a first nonzero Taylor order \(r\) of a rational
polynomial relation existed, (3.1) would be nonzero, while BPP and the
product formula would force it to vanish for large admissible orders.
The next task is a global audit of this contradiction with all parameter
orders and degree budgets written on one scale.

## 6. Verification

Run

```text
python tools/check-note2222-two-marker-separation.py
```

The checker verifies cross-channel zero, triangular same-channel blocks,
the diagonal formula, and positive-density parity packing.
