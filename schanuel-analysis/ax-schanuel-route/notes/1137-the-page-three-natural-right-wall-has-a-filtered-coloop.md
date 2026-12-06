# The page-three natural right wall has a filtered coloop

## 1. Purpose and pivot convention

This note advances the actual finite right-wall calculation from `s=2` to
`s=3`, but does not replace the structure by one enormous determinant.  Put

\[
 s=3,\qquad B=19,\qquad R=32,\qquad D=7.
\]

The common lower matrix is `608 x 608`.  Its columns are ordered first by
source shift `u`, then by the intrinsic active-chart packets of Note 1134,
and finally by the declared `(v,a,r)` order inside a packet.  Thus the first
coordinate is the finite Toeplitz filtration and the second is the Hermite
packet filtration.  RREF in this order selects a natural lower pivot.

The same pivot indices occur modulo both good primes

\[
 p_1=1000003,\qquad p_2=1000033.                         \tag{1}
\]

For each prime the lower rank and nullity are

\[
 \operatorname{rank}P=376,\qquad \dim\ker P=232.         \tag{2}
\]

In particular this is not the inverse-packet board ruled out in the other
Note 1136: the packets refine the order in which the actual finite lower
pivot is selected; they are not asserted to be lower pivots by themselves.

## 2. The three actual wall quotients

Let `Y` be the kernel chart obtained from that natural pivot and let

\[
 S_m=W_mY\in\mathbf F_p^{96\times232}\qquad(0\le m<3)   \tag{3}
\]

be the normalized actual wall Schur matrix.  The target row is
`(B+m,2)`.  Over both primes, independently, the ranks are

\[
\begin{array}{c|c|c|c}
m&\text{target}&\operatorname{rank}S_m&
 \operatorname{rank}(S_m\text{ with target deleted})\\ \hline
0&(19,2)&86&85\\
1&(20,2)&91&90\\
2&(21,2)&94&93.
\end{array}                                               \tag{4}
\]

Thus every actual page-three target is a coloop over each tested
characteristic.  This simultaneously supplies the three conditions used in
Note 1135: a target-containing full-rank minor exists, every same-order minor
avoiding the target vanishes, and a target-avoiding minor one order lower is
nonzero.

The target is then reduced against the RREF of the target-deleted wall.  The
first surviving natural coordinate and its coefficients modulo `(p1,p2)` are

\[
\begin{array}{c|c|c}
m&\text{surviving coordinate}&\text{pivot coefficients}\\ \hline
0&(18,0,0,2)&(-2,-2)\\
1&(13,3,2,1)&(-312044,-272491)\\
2&(13,4,1,1)&(126892,-5244).
\end{array}                                               \tag{5}
\]

The latter two numbers are chart-dependent modular pivot factors; two primes
prove that they are nonzero and that the support choice is stable, but do not
determine a small rational number.  We therefore do not advertise a rational
reconstruction from their product modulus.

The first quotient is genuinely a minimal block.  Rebuilding the actual
coefficients and the same lower pivot over `Q`, and reducing the target
against the `85` target-deleted directions, gives exactly

\[
 \boxed{\bar S_0(18,0,0,2)=-2}                           \tag{6}
\]

and zero at every other free coordinate.  Equation (6), not a full
`86 x 86` determinant, is the exact rational certificate needed at level
zero.

## 3. Hermite-depth and packet support

The free kernel coordinates split by Hermite multiplicity as

\[
 (\#v=0,\#v=1,\#v=2,\#v=3)=(97,75,43,17).               \tag{7}
\]

The ranks on cumulative `v` prefixes are

\[
\begin{array}{c|rrrr}
m&v\le0&v\le1&v\le2&v\le3\\ \hline
0&77&85&86&86\\
1&84&91&91&91\\
2&87&94&94&94.
\end{array}                                               \tag{8}
\]

Hence the higher two walls are already complete after the `v=1` packet,
while the base wall needs exactly one further direction in `v=2`.  After
target elimination that direction is the single coordinate in (6), belonging
to `transition_3s` at the terminal shift `u=B-1`.

The complete packet-prefix ranks are

\[
\begin{array}{c|rrrrrrr}
 &\mathrm{sq}_0&\mathrm{sq}_1&\mathrm{sq}_2&T_{2s}&T_{3s}&B_1&B_2\\ \hline
m=0&3&18&46&72&84&85&86\\
m=1&3&19&47&73&88&90&91\\
m=2&3&19&47&73&89&93&94.
\end{array}                                               \tag{9}
\]

These are ranks of cumulative column prefixes, not sums of isolated block
ranks.  They exhibit a filtered block-triangular pattern: each packet can be
adjoined without revisiting an earlier packet, although dependencies inside
and across the diagonal blocks remain.

For completeness, the reduced target supports at levels `1,2` are not sparse.
Their counts by `v` are respectively

\[
 (59,45,28,10),\qquad(57,44,28,10),                      \tag{10}
\]

and their source shifts lie entirely in `13<=u<=18`.  This is useful
negative information: the higher target pivot is a terminal Toeplitz band,
not a scalar Hermite coordinate in this natural chart.

## 4. The induction suggested by `s=2` and `s=3`

Run the same natural order at `s=2`.  The base quotient reduces to the single
coordinate

\[
 (B-1,0,0,s-1)=(10,0,0,1)
\]

with exact factor `1`.  At `s=3` it reduces to
`(18,0,0,2)` with exact factor `-2`.  Both lie in `transition_3s`.  The first
two values therefore support the precise candidate

\[
 \boxed{
 \bar S_0(B-1,0,0,s-1)=(-1)^s(s-1)!,}                   \tag{11}
\]

after all earlier wall directions have been eliminated in the natural
`(u,packet)` order.

Equation (11) is a conjectural all-`s` diagonal formula, not yet a proof.
What (8)--(9) add is a plausible induction mechanism: order by terminal
Toeplitz shift and then by the complete Hermite packet; the base target is the
last one-dimensional diagonal block, while the higher levels occupy a
terminal multi-packet band.  A proof must identify the exact row operations
which turn (9) into a block triangular matrix and derive (11) from the
Stirling leading coefficient.  Merely knowing the packet symbol ranks is not
enough.

## 5. Verification

Run

```text
python tools/check-s3-natural-right-wall-modp.py
```

The checker constructs the actual lower and wall matrices over the two
primes, asserts equality of every structural output except the field-valued
pivot coefficient, and then reconstructs only the minimal level-zero quotient
over `Q`.  It deliberately does not form a giant rational wall determinant.
