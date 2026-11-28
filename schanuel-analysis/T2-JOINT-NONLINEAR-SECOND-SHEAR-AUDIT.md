# T2 joint nonlinear second-shear audit

Date: 2026-11-25

## Exact result obtained

For the first-shear branch `c=-1/12`, exact RREF of the 200 by 100
homological system gives a 44-dimensional affine solution space.  Setting
its free coordinates to zero produces the rank-three matrix

```text
X[2,0]=28243/4770, X[2,1]=-848/15, X[2,5]=2/53,
X[3,5]=-10/159,    X[4,0]=-1/53,
```

with all other entries zero.  Direct exact arithmetic proves

```text
X^2=0,  det(I+eX)=1,
[A2,X]=0,
A2+[A1,X]+2XA2=0,
X A2 X=X A1 X=0.
```

Thus the shifted inverse is genuinely exact,

```text
(I+(e-2)X)^(-1)=I-(e-2)X,
```

and the nonlinear feedback from the two leading layers vanishes.  This is
strictly stronger than linear compatibility and supplies the first
nilpotent rank-three candidate in the full dense affine space.

## Exact `A0` feedback of the canonical point

This is **not yet an exact second shear**.  If

```text
B(e)=e^2 A2+e A1+A0+O(e^-1),
```

then the exact product contains `-e(e-2) X B(e) X`.  Although the `A2` and
`A1` contributions vanish, its order-two coefficient still contains
`-X A0 X`.  Because `X` has nonzero rows `{2,3,4}` and columns `{0,1,5}`,
only the `3 x 3` subblock with rows `{0,1,5}` and columns `{2,3,4}` is
needed.  Exact Laurent extraction from the calibrated matrix gives

```text
A0[5,(2,3,4)]=(-15,-9,-1/2),
```

with the other six relevant entries zero.  Hence

```text
X A0 X[2,(0,1)]=(-28240/8427,32),
X A0 X[3,(0,1)]=(141200/25281,-160/3),
rank(X A0 X)=1.
```

The canonical free-zero point therefore fails the exact second-shear test:
it regenerates a nonzero order-two term.  This does not rule out the full
44-parameter affine solution space; those parameters must satisfy additional
quadratic equations including `X A0 X=0`.

For comparison, the free-zero point of the `c=-1/24` affine space has four
eigenvalues `-1/2`; its right and shifted-left determinants are
`(1-e/2)^4` and `(1-(e-2)/2)^4`, with singularities at `e=2,4`.  It is not
the preferred global candidate, though this does not exclude other points
in its 43-dimensional affine space.

```text
exact nilpotent candidate on c=-1/12:          yes
exact shifted inverse and determinant:         yes
leading nonlinear A2/A1 feedback removed:      yes
canonical A0 feedback checked:                 yes, nonzero rank one
canonical exact second shear:                  disproved
full affine quadratic system:                  open
full rational order-two cancellation:          open
exact usable order-e gauge constructed:         no
sectorial frame / cap matching / all-B claim:   no
```

The exact lightweight checker is
`computations/t2_joint_nonlinear_second_shear_certificate.py`.
The independently extracted constant-feedback certificate is
`computations/t2_joint_nonlinear_second_shear_a0_feedback.py`.
