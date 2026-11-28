# T2 joint non-diagonal Newton block

Date: 2026-11-26

## 1. Outcome

The positive self-loop left by the first diagonal Newton shearing can be
separated exactly, but not removed, by an explicit non-diagonal rational
gauge.  For fixed `z>0`, the actual ten-dimensional joint step admits

```text
G(e,z)=D(e)P(z),
D(e)=diag(1,1,e,e^2,1,e,1,1,1,1),                  (1)
```

such that

```text
G(e-2,z)^(-1) T(e,z) G(e,z)
  = e[-12z^2 E_(0,0) + E_(3,1)] + O(1).            (2)
```

Thus the old coordinate self-loop `(3,3)=12z^2 e+O(1)` is no longer mixed
with the other positive entries.  It has become a one-dimensional semisimple
Newton block with multiplier `-12z^2 e`, while the remaining order-one part
is a separate square-zero arrow.

This is the requested block isolation.  It is not a regular-singular
reduction: the scalar order-one block in (2) survives.

Current status:

```text
POSITIVE SELF-LOOP BLOCK-ISOLATED;
ONE-DIMENSIONAL SLOPE-ONE BLOCK SURVIVES;
REGULAR-SINGULAR REDUCTION NOT PROVED.
```

## 2. Actual weighted leading matrix

Let `A_1(z)` be the exact order-one coefficient after the verified diagonal
shearing, so that

```text
D(e-2)^(-1)T(e,z)D(e)=e A_1(z)+O(1).                (3)
```

Direct extraction from the actual joint matrix gives

```text
rank A_1(z)=2,
charpoly A_1(z)=lambda^9(lambda+12z^2).              (4)
```

Its minimal polynomial is exactly

```text
x^2(x+12z^2).                                        (5)
```

Indeed, define the basis-free matrices

```text
Pi(z)=A_1(z)^2/(144z^4),
N(z)=A_1(z)+A_1(z)^2/(12z^2).                        (6)
```

The checker verifies

```text
Pi^2=Pi,        rank Pi=1,
N^2=0,          rank N=1,
Pi N=N Pi=0,
A_1=-12z^2 Pi+N.                                    (7)
```

Consequently the nonzero primary component is intrinsically one-dimensional;
it is not an artifact of the previous coordinates.  Equations (6)--(7) are
the exact minimal Newton-block certificate.

## 3. Explicit non-diagonal gauge

Let `e_i` denote the standard columns.  Define `P(z)` by the ordered columns

```text
p_0 = (0, -z/4, -2z/3-1/(3z), -4z/3, 2, 1, 0,0,0,0)^T,
p_1 = (3/10)e_0-(1/3)e_3,
p_2 = (48/5)e_0+e_1,
p_3 = e_2,
p_4 = e_4,  p_5=e_5, ..., p_9=e_9.                  (8)
```

Then

```text
det P(z)=-2z/5,                                      (9)
P(z)^(-1)A_1(z)P(z)=-12z^2 E_(0,0)+E_(3,1).         (10)
```

The first column in (8) is a right eigenvector for `-12z^2`.  The remaining
columns span the complementary primary component.  The constants `3/10`
and `48/5` normalize its rank-one nilpotent part to the single entry
`E_(3,1)`.

Since `P(z)` is independent of `e`, conjugating the complete expansion (3)
cannot create an order larger than one.  Its order-one coefficient is
exactly (10); no simplification of the lower-order 100 matrix entries is
needed for this conclusion.

## 4. What is and is not obstructed

For any gauge regular and invertible at infinity,

```text
H(e,z)=H_0(z)+O(e^-1),    det H_0(z) != 0,           (11)
```

the transformed order-one coefficient is

```text
H_0(z)^(-1) A_1(z) H_0(z).                           (12)
```

Therefore its nonzero eigenvalue `-12z^2` is invariant.  No gauge of the
class (11) can eliminate the order-one block.  This is a fully elementary
no-go, independent of Levinson theory.

For a scalar rational rescaling `r(e)` of an already isolated one-dimensional
block,

```text
r(e)/r(e-2)=1+O(e^-1),                               (13)
```

so such a rescaling also cannot change the multiplier's order `e^1`.

This audit does not claim a theorem for every singular matrix-valued rational
gauge that is allowed to remix the primary components before exact lower-order
block diagonalization.  A complete no-go for that larger class belongs to a
formal difference-module Newton-slope theorem.  What is proved here is the
explicit block isolation (2), the intrinsic projector (6), and the no-go for
regular-at-infinity gauges.

## 5. Fixed parameter versus a varying positive ray

If the input gauge uses `z` and the output gauge uses a possibly different
`z'`, the exact leading coefficient is

```text
P(z')^(-1) A_1(z) P(z)

(0,0): -12 z^3/z'
(3,0): -4z(z-z')(z+z')/(z')^2
(3,1):  1
(4,0):  24z^2(z-z')/z'
(5,0):  12z^2(z-z')/z'.                             (14)
```

All other entries vanish.  In particular, the first row still contains only
the `(0,0)` entry.  Thus the slope-one quotient remains leading-triangular
even when the two endpoint parameters differ.

On a compact interval

```text
0<z_0 <= z,z' <= z_1,
```

both `P` and `P^(-1)` are uniformly bounded, and

```text
|12z^3/z'| >= 12 z_0^3/z_1 > 0.                     (15)
```

The leakage terms in (14) are `O(|z-z'|)` uniformly on that interval.  This
is the precise compact-interval statement.  It is not yet an accumulated
estimate along the actual slowly varying chain: summing those leakage terms,
and proving four-difference stability, remain open.

## 6. Invertibility

The complete input and output gauges have determinants

```text
det G(e,z)       = -2 e^4 z/5,
det G(e-2,z')    = -2 (e-2)^4 z'/5.                  (16)
```

They are nonzero throughout the established bulk `e>=6`, `z,z'>0`.
Consequently (2) and (14) use genuine invertible changes of variables, not a
projection or quotient masquerading as a gauge.

## 7. Methodological boundary

Equations (1)--(16) are still part of irregular Newton reduction.  The
surviving scalar block has factorial-type rather than regular-singular scale,
so applying a discrete Levinson theorem at this point would be premature.

Canonical-form theory for singular additive difference systems is relevant
to the next exact lower-order block separation.  q-difference slope
filtrations remain analogies, not a substitute theorem for this additive,
two-parameter operator.

Not proved here:

```text
exact all-order block diagonalization of the full step;
removal of the scalar order-one Newton block;
an arbitrary-singular-rational-gauge no-go theorem;
summable slowly-varying-z connection terms;
four-difference uniformity;
any all-B endpoint or Schanuel conclusion.
```

## 8. Reproduction

Run

```text
python computations/check_t2_joint_nondiagonal_newton_block.py
```

The checker reconstructs the actual ten-dimensional operator, extracts its
weighted leading coefficient, verifies (4)--(10), checks the complete
varying-parameter identity (14), and certifies (16).  It does not form the
45-dimensional exterior system or simplify the full transformed lower-order
matrix, keeping peak symbolic work within the actual 10 by 10 leading layer.
