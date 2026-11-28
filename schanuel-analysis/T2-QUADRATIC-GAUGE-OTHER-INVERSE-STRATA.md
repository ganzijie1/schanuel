# T2 quadratic gauge: other inverse-order strata

Date: 2026-11-26

## Scope

This note separates three different assertions that must not be conflated:

1. membership in the 140-dimensional highest-layer linear family;
2. solubility of the first three exact intertwining layers;
3. cancellation of the final transformed order-one term.

Only the second assertion holds for the previously known candidate, and its
final cancellation still fails.  The new order-zero and order-two witnesses
below establish the geometry of other inverse strata, but do not close the
third layer.

## The 140-dimensional top family

For

```text
G(e)=I+eY1+e^2Y2
```

the two highest necessary equations are

```text
AY2=0,
A^2Y1+ACY2=0.                                      (1)
```

Their coefficient matrix has rank `60` in `200` entries, hence nullity
`140`.  Since `rank(A)=4`, every point of (1) has `rank(Y2)<=6`.

The inverse order is the largest partial index minus two for

```text
Y2+tY1+t^2I,  t=e^-1.
```

It is therefore a Smith--McMillan stratum, not a function of `rank(Y2)`
alone.

## A deterministic order-zero top point

Take the canonical rational nullspace basis `b_0,...,b_139` of (1), as
returned by exact row reduction, and set

```text
(Y1*,Y2*) = sum_i (((37i^2+17i+11) mod 13)-6) b_i.       (2)
```

Exact computation gives

```text
rank(Y1*)=9,  rank(Y2*)=6,
deg det(I+eY1*+e^2Y2*)=14,
ord_infinity (I+eY1*+e^2Y2*)^-1 = 0.                    (3)
```

Thus the highest-layer family genuinely meets the inverse-order-zero
stratum.  Because `im(Y2*)=ker(A)`, (1) also implies that the second exact
layer

```text
AY1*+CY2*=Y2*H0
```

is soluble.

The third layer is much sharper.  Column by column, `(H0,H1)` must solve

```text
[ Y2*       0 ] [H0] = [AY1*+CY2*       ],
[ Y1*-4Y2* Y2*] [H1]   [A+CY1*+DY2*].                  (4)
```

For (2), the coefficient and common-image augmented ranks in (4) are
`14/16`.  (The separately vectorized `200x201` consistency system has ranks
`140/141`; that weaker presentation must not be confused with the dimension
of the span of all ten right-hand-side columns.)  Hence
this order-zero point is not a three-layer solution.

## A complete affine-line obstruction

Let `(Y1^0,Y2^0)` be the known globally real-invertible order-one candidate
and join it to (2):

```text
(Y1(t),Y2(t))=(Y1^0,Y2^0)+t((Y1*,Y2*)-(Y1^0,Y2^0)).    (5)
```

The candidate has third-layer block ranks `13/13`; the endpoint (2) has
`14/16`.  Solubility of (4) forces every `15x15` minor of its augmented
matrix to vanish.  Two explicit minors, using rows

```text
2,3,5,6,7,8,10,11,12,13,14,15,16,17,18
```

and columns respectively

```text
0,...,13,20
0,...,12,14,20
```

have exact polynomial gcd

```text
t^6.                                                    (6)
```

Consequently, `t=0` is the only three-layer-soluble point on the entire
line (5), even after extending the coefficient field algebraically.  This
is a global obstruction on one explicit line, stronger than a tangent
obstruction, but it is not a no-go for the other 139 directions.

## Explicit order-two points in every lower rank

Choose the following integer basis of the five-dimensional space
`ker(A) intersect ker(AC)`:

```text
u1=(0,0, 38, -69,0,51, 0, 0,  0, 0)^T,
u2=(0,0,-54,  73,0, 0,17, 0,  0, 0)^T,
u3=(0,0, 84,-106,0, 0, 0,17,  0, 0)^T,
u4=(0,0,-96, 143,0, 0, 0, 0,102, 0)^T,
u5=(0,0,-60,  83,0, 0, 0, 0,  0,51)^T.
```

For `1<=r<=5`, let `U_r=[u1 ... ur]`, let `V_r^T` consist of the first
`r` coordinate rows, and set

```text
Y1^(r)=0,  Y2^(r)=U_r V_r^T.
```

Every point is rational, has `rank(Y2^(r))=r`, satisfies (1), is invertible
for every real `e`, and has inverse order two.  The exact determinant and
second-layer image ranks are

```text
r   det(I+e^2Y2^(r))                   rank(Y2) / rank[Y2 | CY2]
1   1                                  1 / 2
2   1                                  2 / 4
3   84e^2+1                            3 / 4
4   1836e^4+227e^2+1                   4 / 6
5   1836e^4+227e^2+1                   5 / 6
```

Thus each selected lower-rank point fails before the third layer.  For
`r=1`, `Y2^2=0` and the inverse is literally `I-e^2Y2`.  The
`rank(Y2)=0` stratum is the affine-gauge case already excluded by the
coefficient/augmented rank `50/51` theorem.

These witnesses do **not** prove that the complete rank-`2,...,5` strata
fail the second layer.  Other points with nonzero `Y1` remain unclassified,
as does the full rank-six third-layer locus.

## Gate E status and reusable method

The useful replacement for an unbounded 140-variable Groebner calculation
is now a three-stage stratified test:

```text
top linear family
 -> Smith--McMillan inverse-order stratum
 -> 20x20 third-layer block image condition
 -> final LR0 condition.
```

Determinantal minors give global certificates on selected affine slices,
while image-rank pairs give exact pointwise stopping certificates.  Neither
authorizes extrapolation to a whole rank component.  Gate E remains open
because no order-zero point has yet passed the third-layer block, none of
the selected lower-rank points passes the second layer, and the known
three-layer point still has nonzero `LR0`.

The exact checker is
`computations/t2_quadratic_gauge_other_strata.py`.
