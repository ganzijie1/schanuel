# Formal-group monic-contact reformulation of the integer-height gate

Date: 2026-11-28

## 0. Verdict

The literal anchored type-I Hermite--Pade problem is exactly equivalent to
an integral monic high-contact problem for the formal exponential curve

\[
 y=e^z-1.
\]

More precisely, with \(N=\lfloor s^2/2\rfloor\), the target is to find

\[
 F(z,y)=y^s+\sum_{k=0}^{s-1}B_k(z)y^k,
 \qquad B_k\in\mathbf Z[z],\quad \deg B_k<s,
\tag{0.1}
\]

such that

\[
 F(z,e^z-1)=O(z^N)                                      \tag{0.2}
\]

and \(\log H(F)=o(s^2)\).  The change of coordinates is integral,
unimodular, preserves the monic endpoint, and changes logarithmic height by
only \(O(s)\).  Hence it preserves the critical little-\(o(s^2)\) target.

This puts the Pascal/Riccati, finite-difference, Kawashima, and p-typical
coordinates in one exact framework.  It does not by itself construct the
required short monic contact polynomial.

```text
ANCHORED_TYPE_I_TO_MONIC_FORMAL_GROUP_CONTACT:       PROVED
INTEGRAL_UNIMODULAR_EQUIVALENCE:                     PROVED
LOG_HEIGHT_DISTORTION_O_S:                           PROVED
STIRLING_MOMENT_MATRIX:                              PROVED
SHORT_MONIC_CONTACT_POLYNOMIAL:                      OPEN_PRIMARY_GATE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact integral coordinate change

Start with the anchored type-I expression

\[
 G(z)=e^{sz}+\sum_{j=0}^{s-1}P_j(z)e^{jz},
 \qquad P_j\in\mathbf Z[z],\quad\deg P_j<s.
\tag{1.1}
\]

Put \(P_s=1\) and \(y=e^z-1\).  Since \(e^{jz}=(1+y)^j\), define

\[
 B_k(z)=\sum_{j=k}^{s}\binom jk P_j(z).
\tag{1.2}
\]

Then

\[
 G(z)=F(z,e^z-1),\qquad
 F(z,y)=\sum_{k=0}^s B_k(z)y^k.                       \tag{1.3}
\]

The final coefficient is \(B_s=P_s=1\), so (1.3) has exactly the monic
form (0.1).  Binomial inversion gives

\[
 P_j(z)=\sum_{k=j}^{s}(-1)^{k-j}\binom kj B_k(z).     \tag{1.4}
\]

Thus (1.2)--(1.4) are mutually inverse integral unitriangular maps.  In
particular they neither introduce denominators nor weaken the literal
endpoint-one condition.

## 2. Height preservation at the required scale

For coefficient sup height \(H\), both binomial transforms obey

\[
 H(B)\le (s+1)2^s\max(1,H(P)),\qquad
 H(P)\le (s+1)2^s\max(1,H(B)).                       \tag{2.1}
\]

Consequently

\[
 |\log H(B)-\log H(P)|\le s\log2+\log(s+1)+O(1).
\tag{2.2}
\]

The distortion is \(O(s)=o(s^2)\).  Therefore an endpoint-one row of
logarithmic height \(o(s^2)\) exists in the exponential basis if and only
if a monic polynomial (0.1) of logarithmic height \(o(s^2)\) exists.

## 3. Integral Stirling contact matrix

For \(0\le r,k<s\), use the basis monomial \(z^r y^k\).  The normalized
Taylor coefficient is

\[
 [z^h]\,z^r(e^z-1)^k
 =\frac{k!\,S(h-r,k)}{(h-r)!},                       \tag{3.1}
\]

with the usual zero convention.  Equivalently, its \(h\)-th derivative at
zero is the integer

\[
 \left.\frac{d^h}{dz^h}z^r(e^z-1)^k\right|_{z=0}
 =(h)_r\,k!\,S(h-r,k).                               \tag{3.2}
\]

Thus the order-\(N\) contact equations form a rectangular integer Stirling
matrix.  The inhomogeneous column is the identical formula with \(k=s,r=0\).
This is precisely the finite-difference matrix arising from Pascal
transport, now with the anchor visible as monicity in the transverse
formal-group coordinate.

## 4. How the local tools fit

The variable \(y=e^z-1\) is the unit-step difference operator.  More
generally

\[
 y_q=\frac{e^{qz}-1}{q}
\]

is a strict local coordinate over \(\mathbf Z_p\) whenever \(p\mid q\),
with inverse \(z=\log(1+qy_q)/q\).  Hence the p-typical Witt--Newton audit
provides prime-adaptive local coordinates for the same formal curve.

The remaining problem is genuinely adelic and Archimedean: combine those
different local coordinates into one integral monic polynomial while
keeping every coefficient below \(\exp(o(s^2))\).  Local unimodularity does
not supply that global norm estimate.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_formal_group_monic_contact.py
```

The checker verifies binomial inversion, exact polynomial substitution,
the Stirling derivative formula, and endpoint preservation for a range of
small ranks using exact integer arithmetic.
