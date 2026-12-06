# The order torus needs a confluent mixed jet to retain the resonance cocircuit

Note 2353 suggests quotienting exponent indices by
`ord_p(2)` and `ord_p(3)` so that a distant resonance rectangle becomes
local.  A plain cyclic quotient is insufficient: all four corners become
the same vertex and their alternating sum is zero.

## 1. Minimal confluent lift

The required local coefficient module is
\[
 J=\mathbb Z[\varepsilon,\delta]/
   (\varepsilon^2,\delta^2),                        \tag{1}
\]
with basis `1,eps,delta,eps*delta`.  Let `N_eps,N_delta` be multiplication
by the two nilpotents and lift the two cyclic returns as
\[
 \tau_2=1+N_\varepsilon,qquad
 \tau_3=1+N_\delta.                                 \tag{2}
\]
Then
\[
 (\tau_2-1)(\tau_3-1)(1)
 =N_\varepsilon N_\delta(1)
 =\varepsilon\delta\ne0.                            \tag{3}
\]
The checker verifies that the two nilpotents commute, square to zero, and
retain exactly one mixed-jet line.

This is the algebraic meaning of a theta lift “crossing the multiplicity”:
the quotient point is retained with two first-order directions instead of
being reduced to a scalar point.

## 2. Exact mixed Bockstein of the resonance weight

Let
\[
 R(m,n)=2^m3^n-1,quad
 o_2=\operatorname{ord}_p(2),quad
 o_3=\operatorname{ord}_p(3).                       \tag{4}
\]
The four-corner return satisfies the exact identity
\[
\begin{aligned}
&R(m+o_2,n+o_3)-R(m+o_2,n)\\
&\qquad-R(m,n+o_3)+R(m,n)\\
&=2^m3^n(2^{o_2}-1)(3^{o_3}-1).                    \tag{5}
\end{aligned}
\]
Thus, at a nondegenerate resonant point,
\[
 v_p(\Delta_{o_2}\Delta_{o_3}R)
 =v_p(2^{o_2}-1)+v_p(3^{o_3}-1)\ge2.                \tag{6}
\]
The two single-return depths become the two edge Bocksteins; their sum is
the depth of the mixed jet.  Exact checks at `p=7,11,31,59` confirm (6).

## 3. Interface with the Tate square

There are now two mixed nilpotent lines with the same cubical orientation:
\[
 N_\varepsilon N_\delta(1)=\varepsilon\delta,
 \qquad
 (\tau_a-1)(\tau_b-1)\Phi=T^2.                      \tag{7}
\]
The desired theta/flattening comparison must send the first line to the
second while the Legendre coefficient comparison sends it to
`log 2 log 3`.  This is precisely the local four-corner map that was absent
from the reduced cyclic quotient.

Higher order lifts alone still need a primitive audit: by LTE, replacing
`o_i` with `p^r o_i` raises both edge depths and the mixed depth by matching
amounts.  The possible gain is therefore the existence and incidence of
many mixed-jet points, not unlimited depth at one point.

The next finite object is the weighted mixed-difference cone on the order
torus with the rank-four jet module (1), followed by its Smith form for the
first primes `7` and `11`.

Checker: `tools/check-note2354-confluent-order-torus-jet.py`.
