# The basic filtered holonomy bound is calibrated away

## The four-function packet

Under the hypothetical rationality

\[
q=(\log2)(\log3)\in\mathbb Q,
\]

consider

\[
1,\qquad L_2=\log(1+z),\qquad
L_3=\log(1+2z),\qquad J_q.
\]

These four functions are linearly independent over \(\mathbb Q(z)\).
Indeed, the monodromies around \(-1\) and \(-1/2\) first prove the
independence of \(1,L_2,L_3,L_2L_3\).  If \(J_q\) belonged to the span of
\(1,L_2,L_3\), differentiating the relation would place

\[
J_q'=\frac{L_2L_3-q}{1-z}
\]

in the differential span of \(1,L_2,L_3\), which contains no
\(L_2L_3\) term.

## A mandatory third prime layer

Write

\[
F=L_2L_3=\sum c_nz^n,
\qquad
J_q=\sum j_nz^n.
\]

For every odd prime \(p\), note 337 proves

\[
v_p(c_{2p})=-2.
\]

Among all \(c_n\) with \(n<3p\), this is the unique coefficient with a
\(p^{-2}\) contribution: two convolution indices can both be divisible
by \(p\) only when they are \(p,p\).  Consequently

\[
v_p\left(\sum_{n=0}^{3p-1}c_n\right)=-2.
\]

Since

\[
j_{3p}
=\frac{\sum_{n=0}^{3p-1}c_n-q}{3p},
\]

and a fixed nonzero rational \(q\) is \(p\)-integral for all sufficiently
large primes, it follows that

\[
v_p(j_{3p})=-3
\]

for every sufficiently large odd \(p\).

The first prime layer is present in \(L_2,L_3,J_q\) at density one.  The
preceding formula forces two additional layers in \(J_q\) at prime
density \(1/3\).  In the denominator-array notation of the CDT basic
theorem, any valid asymptotic profile for the four functions must
therefore contain at least:

- one column with \(b=1\), zero only on the constant function;
- two columns with \(b=1/3\), nonzero only on \(J_q\).

For \(m=4\), the corresponding filtered denominator cost is at least

\[
\begin{aligned}
\tau_4
&\geq
1\left(1-\frac{1^2}{4^2}\right)
+2\cdot\frac13\left(1-\frac{3^2}{4^2}\right)\\
&=\frac{15}{16}+\frac7{24}
=\frac{59}{48}.
\end{aligned}
\]

This is deliberately optimistic: it ignores any second layer occurring
between \(p\) and \(3p\), and all finite exceptional primes.

## Calibration by the three known logarithmic functions

Apply the same CDT holonomy theorem and the same covering map to the
unconditionally independent triple

\[
1,\quad L_2,\quad L_3.
\]

Its denominator array has one \(b=1\) column, zero only on the constant,
so

\[
\tau_3=1-\frac1{3^2}=\frac89.
\]

Write

\[
L=\log|\varphi'(0)|
\]

and let \(B(\varphi)\) be the analytic numerator in the CDT basic bound.
Since the triple really has dimension three, the theorem itself forces

\[
B(\varphi)\geq3\left(L-\frac89\right).
\]

To contradict the independence of the four-function packet, the same
bound would have to give

\[
B(\varphi)<4\left(L-\tau_4\right)
\leq4\left(L-\frac{59}{48}\right).
\]

Both inequalities can hold only if

\[
3\left(L-\frac89\right)
<4\left(L-\frac{59}{48}\right),
\]

or equivalently

\[
L>\frac94=2.25.
\]

But every admissible map is bounded by the exact universal cover from
note 337:

\[
L\leq
\log\frac{4K(1/2)^2}{\pi}
=1.47633596597362\ldots<\frac94.
\]

## Consequence

**THEOREM.**  The basic CDT filtered holonomy theorem cannot separate the
hypothetical four-function packet

\[
1,L_2,L_3,J_q
\]

from the already existing logarithmic triple.  This remains true even
after granting the target packet the optimistic minimal prime-layer cost
\(59/48\).

**BARRIER.**  The \(0.023664\) common-denominator gap in note 337 cannot
be closed merely by inserting the obvious step filtration into the basic
dimension bound.  The analytic numerator is already calibrated from
below by \(1,L_2,L_3\).

**TARGET.**  The remaining opening is a theorem that uses the fact that
\(J_q\) is an integral of \(L_2L_3-q\), not merely a fourth function with
a denominator profile.  The integration-aware and convexity-refined CDT
bounds must be specialized to this rank-four triangular connection.  A
successful inequality has to distinguish the new depth-three extension
from the old logarithmic submodule; a uniform Bost numerator cannot.

