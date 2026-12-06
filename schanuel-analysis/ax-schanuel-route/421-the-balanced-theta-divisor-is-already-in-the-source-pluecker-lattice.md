# The balanced theta divisor is already in the source Pluecker lattice

## 1. Source and target contents

Write

\[
 P_k(\lambda)=\sum_ip_i\lambda^i,
 \qquad
 S_k(\lambda)=\sum_is_i\lambda^i,
 \qquad
 W_k=P_kS_k'-S_kP_k'.
\]

There are two distinct integral contents:

\[
 g_k=\gcd_{i<j}(p_is_j-p_js_i),                         \tag{1.1}
\]

the content of the source exterior vector (P_k\wedge S_k), and

\[
 d_k=\operatorname{content}(W_k),                       \tag{1.2}
\]

the content of its Wronskian image.  Every coefficient of (W_k) is an
integral linear combination of the Pluecker coordinates in (1.1).  Hence

\[
 \boxed{g_k\mid d_k.}                                   \tag{1.3}
\]

The Smith gain of the bracket on saturated determinant lines is therefore

\[
 \frac{d_k}{g_k},                                       \tag{1.4}
\]

not (d_k).

## 2. The guaranteed divisor is entirely old

### THEOREM 2.1

For every even (k\ge6),

\[
 \boxed{\operatorname{den}_{\rm odd}(B_{k-4})\mid g_k.} \tag{2.1}
\]

### Proof

Let (p) be an odd prime with (p-1\mid k-4).  The all-weight argument in
Note 410 gives

\[
 P_k\equiv c_pA_p^aLG_2,
 \qquad
 S_k\equiv d_pA_p^aLG_2\pmod p                         \tag{2.2}
\]

for nonzero scalars (c_p,d_p).  Thus the two complete coefficient vectors
are proportional modulo (p).  Every minor (p_is_j-p_js_i) vanishes modulo
(p), so (p\mid g_k).  Von Staudt--Clausen identifies the odd denominator
of (B_{k-4}) with the square-free product of precisely these primes.
\(\square\)

Thus the divisor proved in Note 410 occurs first in the source wedge lattice
and only then in the Wronskian.  It gives no positive lower bound for the
saturated quotient (d_k/g_k).

## 3. Exact finite audit

`check-balanced-source-pluecker-content.py` computes both contents for every
even weight (6\le k\le78), and finds

\[
 \boxed{d_k=g_k}                                        \tag{3.1}
\]

at every tested weight.  At weight 40 both are

\[
 3\cdot5\cdot7\cdot13\cdot19\cdot37=959595.
\]

Equation (3.1) is finite evidence, not an all-weight theorem.  Theorem 2.1 is
already enough to remove the entire guaranteed (m^3\log m/3) divisor after
source saturation.

## 4. Correction to the carrier surplus

Note 411 saturated the target inclusion

\[
 \mathbb ZW_k\subset\mathbb Zw_k
\]

without simultaneously replacing (P_k\wedge S_k) by its primitive source
generator ((P_k\wedge S_k)/g_k).  On saturated lines the bracket is

\[
 \frac{P_k\wedge S_k}{g_k}
 \longmapsto\frac{d_k}{g_k}w_k.                         \tag{4.1}
\]

Therefore Note 412 must use

\[
 \log(d_k/g_k)-\log k,                                  \tag{4.2}
\]

not (\log d_k-log k).  Theorem 2.1 removes the complete proven von Staudt
contribution from (4.2), while the finite range (3.1) leaves only the negative
derivative cost.

### BARRIER 4.1

The balanced adjacent-weight carrier cannot cross the quadratic critical
wall using the divisor proved in Note 410.  Its apparent
(m^3\log m/6) surplus is a source-saturation double count.

## 5. Consequence for the main route

The Laurent-diamond results of Notes 416--419 remain valid rank and
field-of-definition statements and can be reused with another carrier.  What
fails is specifically the arithmetic gain assigned to this balanced
Wronskian carrier.

The live alternatives are now:

1. find a carrier map whose target Smith divisor is absent from its saturated
   source exterior lattice; or
2. return to the multilevel Kummer/spectral block of Notes 402--409, where
   row and column differences create new determinant divisibility rather than
   inherited two-column proportionality.

