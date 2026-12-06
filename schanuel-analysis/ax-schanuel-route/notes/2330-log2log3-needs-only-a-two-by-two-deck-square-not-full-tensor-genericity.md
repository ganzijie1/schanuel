# log2 log3 needs only a two-by-two deck square, not full tensor genericity

Notes 2271--2272 formulate the missing input as tensor-period faithfulness.
For the auxiliary target `log2 log3`, the exact required fragment is much
smaller.

Put
\[
 x=\log2,\qquad y=\log3,\qquad T=2\pi i,             \tag{1}
\]
and suppose hypothetically that
\[
 F(x,y)=xy-q=0,qquad q\in\mathbb Q.                 \tag{2}
\]
Let `tau_1,tau_2` be the two pure deck translations
\[
 \tau_1(x,y)=(x+T,y),
 \qquad \tau_2(x,y)=(x,y+T).                         \tag{3}
\]
The mixed finite difference is
\[
 \boxed{
 (\tau_1\tau_2F)-\tau_1F-\tau_2F+F=T^2.}            \tag{4}
\]
Therefore, if the relation (2) propagated only to the four points of one
`2 by 2` deck square, (4) would force `T^2=0`, an immediate contradiction.

This gives a minimal conditional theorem:

> If algebraic relations of tensor degree two among the two Kummer periods
> are stable under one mixed square of their integral deck action, then
> `log2 log3` is irrational (indeed transcendental relative to `Q`).

No genericity of every tensor power is needed for this particular target.

The relation to Note 2329 is exact.  The two logarithm/flattening columns
are the two first-difference directions in (3), and their Bockstein is the
Tate square (4).  Saturating the ordinary Bloch complex deletes those
columns and therefore deletes the very mixed difference that gives the
contradiction.

For the determinant program, the revised acceptance criterion is now
finite and testable: construct an integral four-corner packet whose
primitive reductions represent
\[
 F,\quad\tau_1F,\quad\tau_2F,\quad\tau_1\tau_2F,      \tag{5}
\]
with one common arithmetic zero estimate.  The alternating sum must retain
the nonzero Tate-square coefficient rather than becoming a square basis
factor.  Such a packet would prove the auxiliary irrationality statement
and supply the exact discrete-deck module required by the isolated
Ax--Schanuel intersection.

Checker: `tools/check-note2330-mixed-deck-square.py`.

