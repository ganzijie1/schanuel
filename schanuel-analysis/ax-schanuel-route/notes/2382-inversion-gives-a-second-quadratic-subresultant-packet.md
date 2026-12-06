# Inversion gives a second quadratic subresultant packet

## Integral inversion isomorphism

Define

\[
 f_2(T)=\prod_{i=1}^M(T-2^i),\quad
 g_3^*(T)=\prod_{j=1}^M(1-3^jT),
\]

and, with a new variable (S),

\[
 f_3(S)=\prod_{j=1}^M(S-3^j),\quad
 g_2^*(S)=\prod_{i=1}^M(1-2^iS).
\]

In the quotient

\[
 \mathcal A_x=\mathbb Z[T]/(f_2,g_3^*)
\]

the relation (g_3^*(0)=1) shows that (T) is a unit: writing
(g_3^*(T)=1+Th(T)), the equation (g_3^*(T)=0) gives
(T(-h(T))=1).  Put (S=T^{-1}).  After multiplication by the unit
(T^{-M}), the two defining relations become

\[
 T^{-M}f_2(T)=g_2^*(S),\qquad
 T^{-M}g_3^*(T)=f_3(S).
\]

The same argument in the reverse direction gives an integral ring
isomorphism

\[
 \boxed{\mathcal A_x\simeq
 \mathcal A_y:=\mathbb Z[S]/(f_3,g_2^*).}
\tag{2382.1}
\]

Consequently the two multiplication presentations

\[
 A_x=g_3^*(C_{f_2}),\qquad A_y=g_2^*(C_{f_3})
\]

have exactly the same Smith factors, not merely the same determinant.

## The six-coordinate content

Let

\[
 Q_x=\operatorname{Sres}_2(f_2,g_3^*),\qquad
 Q_y=\operatorname{Sres}_2(f_3,g_2^*)
\]

and define (H_M) as the gcd of their six coefficients.  Since each
quadratic subresultant coefficient belongs to a second-Fitting determinantal
packet for its presentation, (2382.1) and Note 2381 give

\[
 B_M=d_1\cdots d_{M-2}\mid H_M.
\tag{2382.2}
\]

Thus the single remaining sufficient estimate may be weakened further to

\[
 \limsup_{M\to\infty}\frac{\log H_M}{M^3}
 <\frac{\log6}{3}.
\tag{2382.3}
\]

This two-sided formulation is symmetric in (2) and (3), and its two
Sylvester double-sum expansions see the same resonance scheme from its two
coordinate projections.  It is therefore a more natural target for an
interpolation-determinant proof than either one-sided content alone.

Exact computation through (M=40) gives

\[
 \frac{\log H_M}{M^3}=0.0611,0.1145,0.1324,0.1486,0.1708,
 0.1615,0.1636,0.1692,0.1640,0.1574,0.1581,0.1527
\]

for (M=4,6,8,10,12,16,20,24,28,32,36,40).  For every checked (M),
one coefficient from (Q_x) and one from (Q_y) already have gcd (H_M),
although the successful pair is not fixed as (M) varies.

## Two more low-complexity no-go results

If (Q_x=aT^2+bT+c), then

\[
 \operatorname{cont}(Q_x)^2\mid b^2-4ac.
\]

This bound is formally valid but quantitatively useless: one half of the
logarithmic discriminant, divided by (M^3), rises from (0.8422) at
(M=20) to (0.8736) at (M=44), well above the target (0.5973).

Likewise, if (x,y\in\mathbb Z^3) are the coefficient vectors of (Q_x,Q_y),
then (H_M^2) divides every coordinate of (x\wedge y).  The smallest such
cross determinant has half-logarithmic scale (0.8242M^3) already at
(M=16), and trends upward.  Hence neither the quadratic discriminant nor a
single cross Pluecker coordinate captures the common-content saving.

The needed interpolation determinant must combine the full six-coordinate
primitive vector, or equivalently use a multilevel construction whose
determinant has order higher than two and cancels the common resultant-scale
part before taking its Archimedean norm.
