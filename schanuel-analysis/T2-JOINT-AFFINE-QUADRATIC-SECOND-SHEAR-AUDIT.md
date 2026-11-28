# T2 joint affine-quadratic second-shear audit

Date: 2026-11-26

## Exact solution inside the 44-dimensional affine space

Work on the `c=-1/12` branch.  Let `X0` be the free-zero point of the
44-dimensional affine homological solution space, and let `d0,d1,d7` denote
directions 0, 1 and 7 in the cached exact RREF basis.  On the slice

```text
X(u,v,w)=X0+u d0+v d1+w d7
```

every matrix is supported in

```text
rows {2,3,4} x columns {0,1,5}.
```

The two index sets are disjoint.  Consequently `X^2=0` identically on the
whole slice.  Exact multiplication also gives

```text
X A2 X = 0,   X A1 X = 0
```

identically.  The complete relevant constant subblock has only

```text
A0[5,(2,3,4)]=(-15,-9,-1/2).
```

All six entries of `X A0 X` vanish simultaneously exactly when `w=-48`.
Thus `u,v` remain free and this is a genuine two-dimensional solution plane,
not an isolated numerical point.

Choosing its sparsest point `u=v=0` gives

```text
X[2,0]=563/90,   X[2,1]=-896/15,
X[4,0]=5,        X[4,1]=-48,
```

with all other entries zero.  It has rank two and satisfies

```text
X^2=0,
[A2,X]=0,
A2+[A1,X]+2XA2=0,
XA2X=XA1X=XA0X=0,
det(I+eX)=1.
```

## Exact shifted Laurent certificate

Write the complete first-shear rational operator as

```text
B(e)=e^2 A2+e A1+A0+O(e^-1).
```

Nilpotence gives the exact shifted inverse, not a formal truncation:

```text
(I+(e-2)X)^(-1)=I-(e-2)X.
```

Hence the complete transformed rational matrix is exactly

```text
T=B+eBX-(e-2)XB-e(e-2)XBX.                    (1)
```

The chosen four-entry support makes `XBX` depend only on
`B[{0,1},{2,4}]`.  Direct comparison with the cached calibrated rational
operator gives exact Laurent orders

```text
ord_infinity(B02,B04,B12,B14)=(-2,-1,-1,-1).
```

Therefore `ord_infinity(XBX)<=-1`, and the last term of (1) has order at
most one.  In the linear part, `[A2,X]=0` kills order three and
`A2+[A1,X]+2XA2=0` kills order two.  Equivalently, in the quadratic part
`XA2X=XA1X=XA0X=0` kills orders four, three and two separately.  Thus the
exact shifted identity, including its infinite negative Laurent tail,
proves the order bound; no truncated inverse is being used.

Finally, `(3,2)` is untouched by the sparse shear and its `A1` coefficient
is `-20`.  Thus the maximum order after the second shear is **exactly one**,
strictly below two.

## Boundary

The checker verifies this through the exact Laurent decomposition and the
four rational entries actually read by `XBX`.  It does **not** independently
form and simplify all 100 entries of the final matrix product; that redundant
direct CAS scan timed out and is not claimed.

This constructs a genuine exact second formal shear and disproves the prior
canonical-point obstruction as an obstruction to the affine space.  It does
not classify every solution of the full 44-parameter quadratic system.  It
also does not yet solve the next formal homological layer, prove convergence
or sectorial summability, match caps, or establish the all-`B` endpoint
estimate.  Gate E therefore advances but remains open.

The exact checker is
`computations/t2_joint_affine_quadratic_second_shear.py`.
