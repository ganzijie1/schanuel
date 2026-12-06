# Independent audit certifies the canonical quotient coefficients

## Status

`INDEPENDENT FINITE-FLAT AUDIT / CERTIFIED COEFFICIENTS / MAP STILL OPEN`.
The guard-precision computation of Note 539 has been independently checked at
the two places where an unnoticed convention error could change the answer:

1. traces in the rank-58 kernel algebra were recomputed as traces of explicit
   multiplication matrices, rather than by the Newton sums used in
   `compute_q7_p59_canonical_quotient.py`;
2. the target reduction was counted and compared with the source over
   `F_59`, including an exhaustive search for a short-Weierstrass scaling.

The audit certifies

\[
 v_{59}(N_A)=8,\qquad v_{59}(N_B)=12,
\]

and

\[
 E':y^2=x^3+28274x+152128\pmod {59^3}
\]

in the declared gauge `q^*omega'=59 omega`.  Its reduction

\[
 y^2=x^3+13x+26
\]

is not merely a quadratic twist with the same `j`: it is explicitly
`F_59`-isomorphic to the source reduction `y^2=x^3+24x+1`.

## 1. Independent kernel and trace checks

Let

\[
 W(t)=t^{58}+w_{57}t^{57}+\cdots+w_0
\]

be the output of the guard-precision preparation, with every `w_i` divisible
by 59.  The independent checker reconstructs the formal multiplication series
`[59](t)/t`, reduces its entire available truncation modulo `W`, and obtains
zero in all 58 remainder coordinates modulo `59^15`.  This checks the whole
truncated polynomial remainder, not just the low coefficient equations used
inside the contraction.

Since the Hasse coefficient is `-4 mod 59`, the formal group has ordinary
height one.  A monic degree-58 distinguished factor is therefore the nonzero
connected 59-torsion factor.  Put

\[
 C=(\mathbf Z/59^{15}\mathbf Z)[t]/(W).
\]

Writing `w_0=59u_0`, with `u_0` a unit, the checker forms

\[
 z=\frac {59}{t}
   =-\frac{t^{57}+w_{57}t^{56}+\cdots+w_1}{u_0}
   \in C
\]

and verifies `tz=59`.  From `x=t^{-2}v(t)^{-1}` it then forms the integral
element

\[
 X=59^2x=z^2v(t)^{-1}.                                  \tag{1.1}
\]

For each element `a in C`, the audit constructs multiplication by `a` on the
basis `1,t,...,t^57` and sums its diagonal.  This gives `Tr(X)`, `Tr(X^2)`,
and `Tr(X^3)` without using the Newton recurrence in Note 539.  The resulting
Vélu numerators give the exact valuations 8 and 12 and the same normalized
coefficients `28274,152128 mod 59^3`.

The script

```text
python check-q7-p59-canonical-quotient-independent.py
```

performs all these checks.

## 2. Why the exponents 8 and 12 are correct

Let `A=-7/12`, `B=-5/54`, and let the sums run over the 58 nonzero points of
the canonical kernel.  Standard Vélu normalization has

\[
 A_V=A-5\sum_Q(3x_Q^2+A),                               \tag{2.1}
\]

\[
 B_V=B-7\sum_Q(5x_Q^3+3Ax_Q+2B).                        \tag{2.2}
\]

Equation (1.1) gives

\[
 \operatorname {Tr}(X^r)=59^{2r}\sum_Qx_Q^r.             \tag{2.3}
\]

Consequently

\[
 N_A:=59^4A_V
 =59^4A-5\bigl(3\operatorname {Tr}(X^2)+58\,59^4A\bigr), \tag{2.4}
\]

and

\[
 \begin{split}
 N_B:=59^6B_V={}&59^6B\\
 &-7\bigl(5\operatorname {Tr}(X^3)
 +3A59^4\operatorname {Tr}(X)+2\cdot58B59^6\bigr).
 \end{split}                                               \tag{2.5}
\]

Now audit the coordinate convention.  If the standard Vélu quotient satisfies
`q_0^*omega_V=omega_E` and

\[
 x'=c^2x_V,\qquad y'=c^3y_V,
\]

then `omega'=c^(-1)omega_V`.  The required identity

\[
 q^*\omega'=59\omega_E
\]

therefore uses `c=1/59`.  Hence

\[
 A'=A_V/59^4=N_A/59^8,qquad
 B'=B_V/59^6=N_B/59^{12}.                                \tag{2.6}
\]

This proves that the powers 8 and 12 are not accidental over-division: one
factor `59^4,59^6` clears the scaled traces, and the second implements the
differential-factor-59 target gauge.

The numerators are known modulo `59^15`.  Since their valuations are strictly
less than 15, the valuations are exact.  Division determines `A'` modulo
`59^7` and `B'` modulo `59^3`; reporting both modulo `59^3` is therefore
licensed, with the second coefficient exactly at the available precision.

## 3. Point counts and the twist test

Reduction of the source coefficients gives

\[
 A=24,\qquad B=1\pmod {59},
\]

while the target has `(A',B')=(13,26)`.  Direct Legendre-symbol enumeration
gives

\[
 \#E(\mathbf F_{59})=64,
 \qquad
 \#E'(\mathbf F_{59})=64.                                \tag{3.1}
\]

Thus both Frobenius traces are `59+1-64=-4`.  More strongly, exhaustive search
finds

\[
 u=15\quad\hbox{or}\quad44=-15
\]

with

\[
 u^4=3,qquad u^6=26\pmod {59},
\]

so

\[
 (u^4\cdot24,u^6\cdot1)=(13,26).                         \tag{3.2}
\]

Therefore

\[
 (x,y)\longmapsto(u^2x,u^3y)
\]

is an `F_59`-isomorphism from the source model to the target model.  The two
choices differ by the sign automorphism.  The inverse scaling units are `4`
and `55=-4`.

This is consistent with Frobenius reduction: the source coefficients already
lie in the prime field, so its Frobenius twist is isomorphic to itself.  The
scaling isomorphism is an isomorphism of the two *curve models*; it is not the
reduction of the degree-59 quotient map.  The latter is inseparable modulo 59,
and its differential is zero after reducing `q^*omega'=59omega`.

For comparison, a nontrivial quadratic twist would reverse the nonzero trace
from `-4` to `4` and have 56 points.  Both the point count and the explicit
unit (3.2) exclude the claim that the computed target is only the other twist.

## 4. Certification boundary

**CERTIFIED.**  At precision `59^15`, the distinguished kernel factor, the
integral finite-flat trace calculation, the exact numerator valuations, the
coordinate-scaling exponents, and the target coefficients modulo `59^3` pass
independent checks.  The special fibre is smooth and explicitly isomorphic to
the source/Frobenius-twist curve over `F_59`.

**STILL OPEN.**  A coefficient computation does not provide the full rational
functions of the isogeny in the factor-59 gauge.  It also does not transport
the oriented `Gamma(14)` basis, construct the complete Igusa trivializations,
or evaluate the Poincare-theta jets required for the Katz matrices.  Note 539
is certified at its stated quotient-coefficient stage, not beyond it.
