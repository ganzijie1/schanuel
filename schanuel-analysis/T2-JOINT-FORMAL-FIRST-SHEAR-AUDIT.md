# T2 joint formal first-shear audit

Date: 2026-11-25

## Scope and calibrated operator

This audit uses the actual joint-bulk coordinate step

```text
T(e,z)=F_(e-2)^(-1) D_(1+z/e) F_(e-2) M_e,   z!=0.
```

The older non-diagonal reproducer accidentally used `F_e` at the second
colour-conjugation slot.  Its reproducer is corrected here.  The leading
`e^3,e^2,e` matrices at `z=1` are unchanged by that correction, but all
subsequent back-substitution in this audit uses the calibrated operator.

This is a formal joint-bulk calculation only.  It does not treat the top
cap, defect/recovery, bottom cap, sectorial matching, or endpoint pairing.

## Exact high flag

Write the positive part initially as

```text
T(e,1)=e^3 H3+e^2 H2+e H1+lower orders.
```

The sparse matrices extracted from the full rational step satisfy

```text
rank H3=rank H2=1,
H3^2=H2^2=H3 H2=H2 H3=0,
[H1,H3]=36 H3,
[H1,H2]=24 H2+9 H3.                         (1)
```

Thus the two high nilpotent layers form a triangular module for the
homological adjoint action.  The number `36` suggests a linearized shear,
but the full difference conjugacy is nonlinear because negative-order
terms feed back through a polynomially growing gauge.

## Exact first shear

Put

```text
G_c(e)=I+c e^2 H3.
```

Since `H3^2=0`, its shifted inverse is exact.  Full rational
back-substitution, rather than truncation to (1), gives the order-three
residual

```text
H3 (12c+1)(24c+1).                            (2)
```

Consequently there are two exact branches

```text
c=-1/12,   c=-1/24.                           (3)
```

For each branch, an entrywise audit of the transformed ten-dimensional
matrix shows that every order-three entry vanishes and that the maximum
remaining order is two.  This is the first constructive non-diagonal
reduction of the actual joint-bulk step.  It replaces the earlier purely
scalar Gamma candidate at the highest layer.

## Next-layer boundary

On the branch `c=-1/24`, try the smallest continuation `I+eX` where `X` is
supported only in the six entries occupied by the surviving order-two
source/target rectangle.  The row-three equations require simultaneously

```text
x31=-736/45,    x31=-148/9,
```

whose difference is `4/45`.  Hence this same-support continuation is
impossible.  This is a precise ansatz failure, not a general resonance
theorem: a denser `10 x 10` order-one shear, a different first branch, or a
block-valued formal frame can still work.

## Exterior induction and exact status

Any invertible ten-dimensional formal gauge `G` induces `Lambda^2 G` on the
45-dimensional state, with inverse `Lambda^2(G^-1)`.  Therefore no separate
45-dimensional formal construction is needed after a complete vector frame
is obtained.  Polynomial degree and coefficient height at each finite
truncation at most double under this induction.  This observation does not
control convergence, conditioning along the real chain, or cap matching.

```text
actual joint operator calibrated:                  yes
order-three layer removed by explicit shear:       yes, two branches
maximum remaining order after first shear:         2
minimal same-support continuation on c=-1/24:      impossible
general order-two homological equation:             open
eight-dimensional centre block and resonances:      open
complete ten-dimensional formal frame:              open
sectorial/analytic matching and all-B endpoint:      open
```

The lightweight exact certificate is
`computations/t2_joint_formal_first_shear.py`.  It verifies the sparse
graded identities, (2)--(3), the recorded branch orders, and the restricted
next-layer incompatibility without rebuilding the expensive rational step.
