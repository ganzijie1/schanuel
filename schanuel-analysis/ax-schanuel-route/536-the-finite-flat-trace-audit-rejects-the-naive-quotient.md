# The finite-flat trace audit rejects the naive quotient

## Status

`IMPLEMENTED AUDIT / CANDIDATE REJECTED / QUOTIENT OPEN`.  Starting from
the `W mod 59^3` data of Note 532, this note implements every operation
which can be performed without inverting `t`: passage to `z=t^2`, solution
for the regular coordinate `u=1/x`, trace computation in the rank-29
finite-flat algebra, and construction of the characteristic polynomial of
`u`.  Only then are reciprocal power sums formed for the Velu formulas.

The resulting numerical candidate fails a mandatory special-fibre check.
It is therefore recorded as a rejected diagnostic, not as `E'`.  In
particular, this note does not invent an Igusa gauge or a quotient curve.

**Subsequent resolution.**  This status describes the low-precision route
audited here.  Note 539 later computes the kernel through guard precision
`59^15`, replaces reciprocal traces by the integral element `z=59/t`, and
passes the mandatory Frobenius-reduction check.  The candidate `(885,531)`
remains rejected; the distinct high-precision quotient of Note 539 is not
rejected by this audit.

## 1. Integral finite-flat part

Write

\[
 W(t)=K(t^2),\qquad
 R=(\mathbf Z/59^3\mathbf Z)[z]/K(z),\quad \deg K=29.       \tag{1.1}
\]

The curve equation gives the regular coordinate

\[
 u=1/x=zv,qquad v=1+Az^2v^2+Bz^3v^3.                      \tag{1.2}
\]

Equation (1.2) is solved inside `R`; no inverse of `z`, `t`, or 59 occurs.
The iteration stabilizes after 41 steps.  Traces of powers of `u` and
Newton identities then give its monic characteristic polynomial `L(U)`.
Its first four coefficients, constant term first, are

\[
 (c_0,c_1,c_2,c_3)
 =(100064,73101,158769,183313)\pmod {205379}.               \tag{1.3}
\]

Their 59-adic valuations are `(1,2,1,1)`.  The script checks (1.2), the
rank-29 reduction, all Newton identities, and (1.3).

## 2. What the reciprocal trace would say

If the truncated `W` data could be passed directly to generic-fibre Velu,
the sums over one point from each pair would be

\[
 q_m=\sum_{i=1}^{29}u_i^{-m}=\sum x_i^m.
\]

Cancelling the common factor 59 in `c_i/c_0` gives, modulo `59^2`,

\[
 (q_1,q_2,q_3)=(1475,1881,3359).                            \tag{2.1}
\]

The short-model Velu formulas of Note 535 would then produce

\[
 (A_V,B_V)=(885,531)=(59\cdot15,59\cdot9)\pmod {59^2}.     \tag{2.2}
\]

This is a reproducible computation, but it is not a quotient certificate.

## 3. Mandatory rejection check

Equation (2.2) forces

\[
 v_{59}(j_V)=1,
 \qquad \frac{j_V}{59}=27\pmod {59}.                       \tag{3.1}
\]

On the other hand, quotient by the connected canonical subgroup has special
fibre the relative Frobenius

\[
 E_{\mathbf F_{59}}\longrightarrow E^{(59)}.
\]

Since the coefficients lie in `F_59`,

\[
 j(E^{(59)})=j(E)^{59}=j(E)=7\pmod {59}.                   \tag{3.2}
\]

The values (3.1) and (3.2) are incompatible.  Therefore `(885,531)` must be
rejected.  Neither these coefficients nor `j_V` may be used in Note 526.

This check is stronger than observing an unexpected valuation: it compares
against the functorial special fibre of the finite-flat quotient.

## 4. What the failure localizes

All operations through (1.3) are integral in the finite-flat algebra.  The
first nonintegral operation is division by `c_0`, whose valuation is one.
Thus one guard digit is visibly lost when reciprocal traces are formed.
However, simple one-digit bookkeeping does not repair the contradiction.

The current Note 532 script verifies only the low 58 coefficient equations
used to solve the first three Weierstrass digits.  It does not construct a
unit series `U` and verify

\[
 [59](t)/t=U(t)W(t)\pmod {59^3}                            \tag{4.1}

through a range sufficient for every norm and quotient operation.  The
audit shows that this distinction is operationally material.  At least one
of the following is still required:

1. a full precision-controlled Weierstrass factorization, followed by the
   integral norm construction of the quotient coordinate;
2. an independent modular-polynomial or Satoh computation of the canonical
   root, used to validate the kernel branch; or
3. a theorem and implementation showing exactly how the truncated finite
   flat subgroup algebra controls reciprocal Velu traces.

Until one route passes (3.2), the quotient remains open.

## 5. Guard precision and the Igusa gauge

Conditionally on a certified kernel factor at higher precision, the
`u`-characteristic-polynomial route improves the crude Laurent estimate of
Note 535.  Every low coefficient `c_i` is divisible by 59, so reciprocal
ratios lose one digit, not two or three separately.  To recover

\[
 A_V\pmod {59^7},\qquad B_V\pmod {59^9},                  \tag{5.1}
\]

which are the conservative inputs proposed there for division by fourth
and sixth differential scales, one needs the certified kernel/norm data
through at least `59^8` and `59^10`, respectively.  This is still well
beyond the current `59^3`.

Moreover, Note 535's pure scaling model must itself be verified rather than
assumed: a minimalization may require translations or a general
Weierstrass change.  The acceptable output is a model with unit
discriminant, special `j=7`, an isogeny reducing to relative Frobenius, and
the checked pullback

\[
 q^*\omega_{\beta'}=59\omega_\beta.                       \tag{5.2}
\]

No numerical Igusa unit is determined by the rejected candidate.

## 6. Reproduction

Run

```text
python audit_q7_p59_quotient.py
```

The script exits successfully only when all integral calculations reproduce
(1.3)--(2.2) and the expected rejection `(3.1)!=(3.2)` is detected.  Its
final line is

```text
verdict: REJECT: mandatory special-fibre check fails
```

This is a regression test for the obstruction, not a quotient generator.
