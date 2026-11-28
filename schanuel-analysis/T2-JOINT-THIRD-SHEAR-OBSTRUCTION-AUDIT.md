# T2 joint third-shear obstruction audit

Date: 2026-11-26

## Order-one coefficient after the exact second shear

Let `B=e^2 A2+e A1+A0+e^-1 A_-1+...` be the first-shear operator and let
`X` be the verified rank-two second shear.  From

```text
T=(I-(e-2)X) B (I+eX)
```

the order-one coefficient is

```text
A1'=A1+A0 X-X A0+2 X A1-X A_-1 X.
```

Sparse Laurent extraction from the calibrated rational operator gives a
17-entry matrix of rank four with

```text
charpoly(A1')=lambda^9(lambda+12).
```

In particular `A1'` is neither zero nor nilpotent.  Any constant invertible
gauge only conjugates `A1'`; it cannot lower the maximum order from one to
zero.  This is a genuine obstruction to the constant-gauge step.

## Linear order-`e` third-shear equation

The next constant coefficient is extracted exactly as

```text
A0'=A0+A_-1 X-X A_-1+2 X A0-X A_-2 X+2 X A_-1 X.
```

It has rank nine.  For a proposed polynomial gauge `I+eY`, preservation of
the missing order-two layer and cancellation of order one at first
homological order give

```text
[A1',Y]=0,
A1'+[A0',Y]+2Y A1'=0.                         (1)
```

The complete 200 by 100 rational system (1) has coefficient and augmented
ranks `96/96`, hence a four-dimensional affine solution space.

Compatibility is not admissibility.  In an exact affine basis every
solution has

```text
Y[0,0]=-1/2,   Y[0,j]=0 for j>0.
```

Consequently `(Y^2)[0,0]=1/4` for the entire family, so no square-zero
solution exists.  More decisively,

```text
det(I+2Y)=0,
det(I+(4-2)Y)=0.
```

Thus the right gauge is singular at the actual lattice value `e=2`, and its
shifted left factor is singular at `e=4`.  None of the four-dimensional
linear homological family is a globally usable exact third shear.

## Strict boundary

This excludes constant gauges and every candidate in the complete
linearized `I+eY` homological family.  It does not exclude a genuinely
nonlinear solution in which the quadratic terms `Y A1' Y`, `Y A0' Y`, and
the next Laurent feedback cancel the nominal linear equations differently.
It also does not construct a convergent or sectorial frame, control the
actual 45-dimensional weighted exterior metric, match caps, or prove an
all-`B` endpoint estimate.  Gate E remains open at those interfaces.

The exact lightweight checker is
`computations/t2_joint_third_shear_obstruction.py`; the one-variable Laurent
extraction record is `computations/t2_joint_third_shear_coeff_cache.pkl`.
