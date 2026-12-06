# The canonical 59-quotient in the Igusa differential gauge

## Status

`VERIFIED COMPUTATION / QUOTIENT COEFFICIENTS / MAP TRANSPORT OPEN`.  The
canonical kernel of Note 532 has now been extended to guard precision
`59^15` using a fast p-adic Weierstrass-preparation algorithm.  Scaled traces
in its finite-flat algebra satisfy the exact divisibilities predicted by
Note 535 and give the canonical quotient, in the gauge

\[
 q^*\omega_{E'}=59\omega_E,
\]

as

\[
 \boxed{E':y^2=x^3+28274x+152128\pmod {59^3}.}             \tag{0.1}
\]

The computation is reproducible in about twenty seconds and contains
coefficientwise kernel, trace, differential-scaling, discriminant, and
Frobenius-reduction checks.  The full rational map, transported level-14
points, and complete Igusa trivialization remain to be computed.

## 1. Fast preparation through guard precision

Write

\[
 F(t)=[59](t)/t=U(t)W(t),qquad
 W=t^{58}+w(t),\quad w\in59\mathbf Z_{59}[t]_{<58}.        \tag{1.1}
\]

Splitting a finite truncation of `F` as an ordinary polynomial loses the
high-degree coefficients divisible by 59 which contribute to later digits
of `W`.  Instead the script solves

\[
 U=F_{\ge58}-\operatorname {shift}_{58}(Uw),qquad
 w=U^{-1}F_{<58}\pmod {t^{58}}.                            \tag{1.2}
\]

Both maps are 59-adic contractions because `w` is divisible by 59.  FLINT
performs the rational formal logarithm and reversion; (1.2) performs the
integral preparation.  At precision three it reproduces every coefficient
of `w_1,w_2` from the independent standard-library calculation of Note 532.

At precision fifteen the constant coefficient begins with base-59 digits

```text
44, 41, 46, 40, 48, 7, 32, 35, ...
```

and the low 58 coefficients of `F-UW` vanish modulo `59^15`.

## 2. Integral replacement for negative powers

In the algebra

\[
 \mathcal C=(\mathbf Z/59^{15}\mathbf Z)[t]/(W),           \tag{2.1}
\]

the parameter `t` is not a unit.  If `W(0)=59u_0`, however, the element

\[
 z=59/t
 =-\frac{t^{57}+w_{57}t^{56}+\cdots+w_1}{u_0}            \tag{2.2}
\]

is integral.  The implementation verifies `tz=59` in (2.1).  Since

\[
 x(t)=t^{-2}v(t)^{-1},
 \qquad X=59^2x=z^2v(t)^{-1}\in\mathcal C,                \tag{2.3}
\]

all required traces can be taken integrally.  Newton sums for `W` compute
`Tr(X)`, `Tr(X^2)`, and `Tr(X^3)` without adjoining any canonical point.

## 3. Velu sums and the factor-59 gauge

For the 58 nonzero kernel points, put

\[
 v=\sum(3x_Q^2+A),qquad
 w_V=\sum(5x_Q^3+3Ax_Q+2B).                               \tag{3.1}
\]

The normalized Velu target is

\[
 A_V=A-5v,qquad B_V=B-7w_V.                              \tag{3.2}
\]

Scaling its target parameter so that the differential pullback is 59
divides `A_V,B_V` by `59^4,59^6`.  Using `X=59^2x`, the resulting integral
numerators are

\[
 N_A=59^4A-5\bigl(3\operatorname {Tr}(X^2)+58\,59^4A\bigr), \tag{3.3}
\]

\[
 N_B=59^6B-7\bigl(5\operatorname {Tr}(X^3)
 +3A59^4\operatorname {Tr}(X)+2\cdot58\,B59^6\bigr).      \tag{3.4}
\]

The computation gives

\[
 v_{59}(N_A)=8,qquad v_{59}(N_B)=12.                     \tag{3.5}
\]

Therefore

\[
 A'=N_A/59^8=28274\pmod {59^3},qquad
 B'=N_B/59^{12}=152128\pmod {59^3},                       \tag{3.6}
\]

which proves (0.1).  Precision `59^15` is exactly the conservative guard
precision needed for the second quotient in (3.6).

## 4. Independent checks

Reduction of (0.1) gives

\[
 E'_{\mathbf F_{59}}:y^2=x^3+13x+26.                     \tag{4.1}
\]

The script verifies

\[
 \Delta(E')=7\ne0\pmod {59},
 \qquad j(E')=7=j(E)^{59}=j(E)\pmod {59}.                 \tag{4.2}
\]

Thus the target is smooth and has the required Frobenius reduction.  These
checks are independent of the coefficientwise `F=UW`, `tz=59`, and
divisibility checks.

Run

```text
python compute_q7_p59_canonical_quotient.py
python compute_q7_p59_canonical_quotient.py --json
```

from this directory.  The current machine takes about twenty seconds.

## 5. Remaining Frobenius data

Equation (0.1) closes the quotient-curve coefficient step of Note 526 in a
declared differential gauge.  The following remain:

1. compute the normalized Velu coordinate functions and scale them to give
   the full map `q:E->E'` modulo `59^3`;
2. verify the full differential identity, not only its leading scaling;
3. transport an oriented symplectic `Gamma(14)` basis through `q` and the
   dual isogeny;
4. construct the full formal-group trivializations, whose first derivative
   has been fixed here; and
5. evaluate the translated Poincare theta jets on both fibres.

The verified quotient makes these finite computations.  It does not solve
the separate horizontal-rank-two and circuit-comparison problems of Notes
534 and 531.
