# Cross-base gcds have shifted Legendre resultant certificates, but the bound is too large

There is an algebraic certificate for every pairwise common divisor in
Notes 2318--2320.  Put
\[
 A_m(X)=Q_m(X),\qquad B_n(X)=Q_n(X+1).                \tag{1}
\]
If an integer divides both `Q_m(2)` and `Q_n(3)`, evaluation at `X=2` in a
Bezout identity for `A_m,B_n` gives
\[
 \boxed{
 \gcd(Q_m(2),Q_n(3))mid
 \operatorname {Res}_X(Q_m(X),Q_n(X+1)).}             \tag{2}
\]
This holds with prime-power multiplicities, not merely at the level of
prime support.

For example, the first row is exceptional:
\[
 \operatorname {Res}_X(Q_1(X),Q_n(X+1))=1            \tag{3}
\]
for every `n`, because the root of `Q_1(X)=X+1` is `-1` and
`Q_n((-1)+1)=Q_n(0)=1`.  For higher degrees the resultants quickly acquire
large factors; examples include
\[
 |\operatorname {Res}(Q_2(X),Q_2(X+1))|=11,
 \qquad
 |\operatorname {Res}(Q_4(X),Q_4(X+1))|=11943719.     \tag{4}
\]

The certificate does not by itself prove the required subquadratic overlap.
Standard coefficient-height bounds give
\[
 \log|\operatorname {Res}(A_m,B_n)|=O(mn),            \tag{5}
\]
which is already too large compared with the linear real-place decay of a
single rectangular Padé packet.  Multiplying such bounds over a Ferrers
boundary is worse still.

Thus (2) is useful as a local exact constraint and as a route to a possible
special closed resultant formula, but a generic resultant estimate cannot
close the arithmetic-zero step.  Any improvement must exploit the Legendre
recurrence, Frobenius slopes, or a genuinely small subresultant rather than
the full Sylvester determinant.

Checker: `tools/check-note2321-shifted-legendre-resultants.py`.

