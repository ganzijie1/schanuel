# The canonical kernel still needs an integral Velu and Igusa gauge

## Status

`PRECISION AUDIT / NORMALIZATION TARGET`.  Note 532 computes the canonical
subgroup polynomial `W(t)` modulo `59^3`.  This determines the finite flat
subgroup modulo `59^3`, but it does not justify a naive generic-fibre trace
calculation of the quotient to the same precision.  The standard normalized
Velu isogeny pulls back the target invariant differential to the source
differential, whereas the Frobenius quotient on Katz's trivialized ordinary
moduli has differential factor 59.  Passing between these gauges introduces
fourth and sixth powers in the target Weierstrass coefficients.

An integral quotient algorithm can in principle recover the desired target
from `W mod 59^3`.  A calculation which first inverts the formal parameter,
however, must either carry guard precision or prove the cancellations and
the Igusa-period unit.  These checks are the next required input before the
Poincare-theta computation of Note 526.

## 1. Standard Velu gauge

Write

\[
 E:y^2=x^3+Ax+B,
 \qquad A=-\frac7{12},\quad B=-\frac5{54}.                 \tag{1.1}
\]

Let `C` be an odd-order subgroup and choose one point from every pair
`{Q,-Q}`.  For the short Weierstrass equation, Velu's quantities are

\[
 v_Q=2(3x_Q^2+A),
 \qquad
 w_Q=4y_Q^2+2x_Q(3x_Q^2+A)
     =10x_Q^3+6Ax_Q+4B.                                   \tag{1.2}
\]

Put `v=sum v_Q`, `w=sum w_Q`.  The normalized quotient is

\[
 E_V:y^2=x^3+A_Vx+B_V,
 \qquad A_V=A-5v,quad B_V=B-7w,                           \tag{1.3}
\]

and its isogeny `phi_V:E->E_V` satisfies

\[
 \phi_V^*\omega_V=\omega_E.                               \tag{1.4}
\]

Equivalently, summing over all 58 nonzero canonical points,

\[
 v=\sum_{Q\ne0}(3x_Q^2+A),qquad
 w=\sum_{Q\ne0}(5x_Q^3+3Ax_Q+2B).                         \tag{1.5}
\]

These formulas fix the factors of 2, 5, and 7 which a trace implementation
must reproduce.

## 2. Katz's quotient has a different differential gauge

A trivialized ordinary elliptic curve carries an isomorphism

\[
 \beta:\widehat E\simeq\widehat{\mathbf G}_m.
\]

Under this trivialization the canonical subgroup is `mu_59`, and the
quotient map is represented by

\[
 1+T\longmapsto(1+T)^{59}.                                \tag{2.1}
\]

If `beta'` is the induced trivialization on `E'=E/C`, then

\[
 q^*\frac{dT'}{1+T'}=59\frac{dT}{1+T},
 \qquad q^*\omega_{\beta'}=59\omega_\beta.                \tag{2.2}
\]

This is the Frobenius morphism used in Katz's ordinary moduli and in
Sprang's unit-root construction.  Equation (2.2), not (1.4), is the gauge
needed by the depletion term of Note 526.

Let `c_E,c_E'` be the units comparing the chosen short-model differentials
with the Igusa differentials.  The change from `E_V` to the model carrying
`omega_(beta')` has scale

\[
 u=59\,c_E/c_{E'}.                                        \tag{2.3}
\]

Under `x_V=u^2x'`, `y_V=u^3y'`, one has

\[
 A'=A_V/u^4,qquad B'=B_V/u^6.                             \tag{2.4}
\]

Thus the integral quotient theorem contains strong divisibilities of the
normalized Velu coefficients together with a unit-period comparison.  The
unit `c_E/c_E'` is part of the missing Igusa data; setting it to one without
a declared trivialization is not legitimate.

## 3. Why naive traces lose precision

The canonical kernel algebra is

\[
 \mathcal C=O[t]/(W(t)),
 \qquad W(t)=t^{58}+59w_1+59^2w_2\pmod {59^3}.             \tag{3.1}
\]

In the formal coordinate of Note 532,

\[
 x(t)=t^{-2}v(t)^{-1}.                                    \tag{3.2}
\]

The element `t` is not invertible in the finite flat `O`-algebra: its norm,
up to sign, is the constant coefficient of `W`, which has valuation one.
It becomes invertible only in `C[1/59]`.  Expressing `t^{-1}` by the relation
`W(t)=0` divides by `W(0)` and loses at least one digit.  A naive evaluation
of `x^2` and `x^3` can therefore lose up to four and six digits before the
cancellations predicted by (2.4).

Consequently the following inference is invalid without an additional
integrality theorem:

```text
W known modulo 59^3
  => generic-fibre traces of x^2,x^3 known modulo 59^3
  => E' known modulo 59^3.
```

One safe generic-fibre implementation would compute enough guard digits to
recover `A_V mod 59^7` and `B_V mod 59^9`, then divide by the fourth and
sixth powers in (2.4).  This bound is conservative; exact trace identities
may reduce it, but that reduction must be proved rather than inferred from
numerical cancellation.

## 4. Two legal quotient algorithms

There are two rigorous routes.

### 4.1 Integral finite-flat quotient

Construct the quotient of the Weierstrass cubic by the finite flat subgroup
scheme over `O/59^3` without inverting `t`.  Compute its invariant
differential and induced trivialization at the same time.  This route uses
the fact that a finite locally free subgroup of an elliptic curve has an
elliptic quotient and should determine `E' mod 59^3` directly from (3.1).
The implementation must expose integral formulas or a verified elimination
calculation; merely calling the generic trace in `C[1/59]` is not this route.

### 4.2 Guard-precision normalized Velu

Extend the formal-group preparation to the precision required by the
negative powers in (3.2), compute the traces in the generic fibre, verify

\[
 v_{59}(A_V)\ge4,qquad v_{59}(B_V)\ge6,                   \tag{4.1}
\]

and determine the period units in (2.3).  Then apply (2.4) and check:

1. the resulting target discriminant is a unit;
2. the isogeny equations hold modulo `59^3`;
3. the pullback of the declared target differential is exactly (2.2); and
4. reduction of the map is relative Frobenius.

This route is longer but provides an independent audit of the integral
quotient.

## 5. Consequence for the theta matrices

The Frobenius term in the holomorphic moments is semilinear in all of the
following data:

\[
 (E',\beta',\alpha'_{14},\zeta_{14}\mapsto\zeta_{14}^{59}).
\]

The subgroup polynomial supplies the first entry only at the level of a
finite flat kernel.  Before evaluating the Poincare theta derivatives one
still needs:

1. an integral quotient model and isogeny;
2. the induced Igusa trivialization and differential unit;
3. transported primal and dual level-14 structures; and
4. coefficient Frobenius.

Thus Note 532 closes the canonical-kernel computation but not the full
Frobenius cone.  The immediate computational target is an integral
quotient routine satisfying the four checks in Section 4, not an
unqualified trace of the Laurent series (3.2).

## Primary source conventions

The standard formulas (1.2)--(1.4) are Velu's formulas for a general
Weierstrass equation specialized to `a_1=a_2=a_3=0`.  The ordinary-moduli
quotient and induced trivialization in (2.1)--(2.2) are the Frobenius
morphism on Katz's moduli of trivialized ordinary elliptic curves, as
recalled by Bannai--Kings and Sprang.  These sources establish the
geometric conventions; they do not provide the missing numerical Igusa
unit for the present curve.
