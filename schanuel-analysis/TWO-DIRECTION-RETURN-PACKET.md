# A genuinely two-dimensional near-return packet

## 1. Two independent Dirichlet-scale returns

Let

```text
alpha=log(2)/log(3)
```

and let `p_r/q_r`, `p_(r-1)/q_(r-1)` be consecutive continued-fraction
convergents.  Set

```text
v_1=(q_r,-p_r),       v_2=(q_(r-1),-p_(r-1)).
```

Then

```text
det(v_1,v_2)=+-1,                                      (1)
|v_i dot (log 2,log 3)|=O(1/q_r),  i=1,2.             (2)
```

The second estimate for `v_2` follows from the standard convergent bound
`|q_(r-1)alpha-p_(r-1)|<1/q_r`.  Thus, along the subsequence of convergent
denominators, two *independent* integer directions have Dirichlet-scale
small linear forms.  For example,

```text
v_1=(19,-12), v_2=(8,-5), det=1.
```

## 2. Scaling to Roy's box

Fix `0<a<s1/2` and choose `N` along a subsequence such that

```text
q_r asymp N^(s1-a),   L=N^a.
```

For `|h_1|,|h_2|<=L`, put `v=h_1v_1+h_2v_2`.  Equations `(1)`--`(2)` give

```text
||v||=O(L q_r)=O(N^s1),
0<|v dot (log 2,log 3)|=O(L/q_r)=O(N^(2a-s1)).       (3)
```

Nonvanishing follows from multiplicative independence of `2` and `3`.
Hence there are order `N^(2a)` distinct near returns inside the signed Roy
box.  The Schwarz ratio is still

```text
R/|zeta_v| >= N^(2(s1-a)-o(1)),                    (4)
```

so every controlled `D`-jet at every packet point receives the same
critical-scale bonus as in the one-direction construction.

Denominator clearing still costs only

```text
O(B N^s1)=O(N^(t1+s1))=o(N^u)                      (5)
```

per generator.

## 3. Why this escapes the collinear no-go

Because `(L_1,L_2)=(v_1 dot (X,Y),v_2 dot (X,Y))` is a unimodular change of
coordinates, the generators

```text
D^kP(h_1L_1+h_2L_2, 2^m3^n)
```

are genuinely bivariate.  Their ambient polynomial span is no longer
bounded by `A+1`; its natural ceiling is the dimension of bivariate
polynomials of total degree at most `A`, namely order `A^2`.

Modulo a fixed hypothetical curve `G`, the corresponding Hilbert dimension
is only order `A`.  Thus the two-direction packet creates exactly the large
ambient-versus-curve rank separation absent from a collinear packet.

This is still not a proof: one must show that the primitive Smith--Plucker
gain from that rank separation survives coefficient heights, denominator
clearing, and syzygy saturation at exponent `N^u`.  But unlike raw grid
oversampling, the packet couples a critical Schwarz bonus to a genuine
two-dimensional-to-one-dimensional Hilbert compression.

## 4. First exact Smith--Plucker data

`computations/two_direction_return_packet.py` uses the smaller consecutive
convergent directions

```text
(8,-5), (3,-2),  determinant=-1,
```

and the same test curve `V^2-U-1`.  With origin-filtered LLL polynomials and
saturated jet ranges it gives:

```text
(A,B,T) radius generators ambient rank curve rank log(C/A), mult {1,V}
(2,2,5)   1       15          6          5          -1.825751
(2,2,5)   2       40          6          5          -5.574875
(2,2,5)   3       75          6          5          -3.855643
(2,2,5)   4      120          6          5          -2.801602
(3,2,7)   1       21          9          7          -1.980437
(3,2,7)   2       56         10          7          -3.448721
(3,2,7)   3      105         10          7          -2.627428
```

This verifies the predicted ambient-versus-curve rank separation.  It also
rules out a naive monotone area law for the primitive-Plucker gain: the gain
peaks and then recedes after the polynomial span saturates.

The next valid target is therefore not another generator count.  It is an
explicit common-denominator, two-variable confluent transform whose Smith
factors can be bounded before saturation.  Without such cancellation, a
Hadamard bound still pays curve rank times generator height and remains
supercritical.

## 5. Common-denominator finite differences

`computations/two_direction_finite_difference.py` puts the complete square
packet over one denominator and applies

```text
Delta_1^r Delta_2^s F(0,0).
```

The grid-to-difference matrix is integral unipotent, so this operation does
not alter the source lattice.  It only exposes coefficient content that can
contribute to Smith factors.

For `(A,B,T)=(3,2,7)`, radius `3`, directions `(8,-5),(3,-2)`, and `k=0`,
the common denominator is `3^39`.  The main 3-adic content follows

```text
v_3(content_(r,s)) = max(39-10r-4s,0)             (6)
```

through the nonsaturated part of the table.  The decrements `10=2*5` and
`4=2*2` are exactly `deg_W(P)` times the negative 3-exponents of the two
directions.  The offset from the naive denominator `3^42` comes from an
actual factor `3^3` after substituting the extreme linear form into the
highest-`W` coefficient of this particular `P`.

Thus the enormous visible contents are mostly a denominator staircase.  They
repay the common denominator but do not constitute a new asymptotic gain
after primitive normalization.  Any closing Smith estimate must isolate an
*excess* factor beyond this predictable local denominator baseline, most
likely in minors mixing several `k`-levels rather than in separate packet
columns.

## 6. Smith versus Gram decomposition

The quotient identity was split exactly as

```text
log covol(Q)
 = [log Delta(A)-log Delta(B)]
   + 1/2[log det(BB^t)-log det(AA^t)].             (7)
```

For every two-direction sample in Section 4, the first bracket is identical
in the ambient plane and on the curve.  It is `0` for `(A,B,T)=(2,2,5)` and
`log 3` for `(3,2,7)`, independently of packet radius and multiplier degree
tested.  The entire curve advantage `log(C/A)` comes from the second, Gram
bracket.

Thus mixing the available `k`-levels does produce a small Smith factor in one
sample, but not a curve-specific or growing one.  The present packet has no
finite-place excess beyond denominator/content normalization.  Its remaining
potential is archimedean: enlargement of the projection of the constant row
onto the curve-syzygy kernel.

This sharpens the target once more.  A closing theorem must bound the covering
radius of a nonzero certificate coset, or equivalently its adjacent primitive
Gram projection.  Producing many short homogeneous syzygies is insufficient
unless they span the directions needed to shorten that nonzero coset.
