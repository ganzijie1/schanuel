# T2 joint nonlinear third-shear trace obstruction

Date: 2026-11-26

## Complete square-zero equations

After the verified second shear, write

```text
T(e)=e A+A0+e^-1 A_-1+O(e^-2),
A=A1'.
```

Exact sparse Laurent extraction gives

```text
rank(A)=4,  tr(A)=-12,
rank(A0)=9, rank(A_-1)=10.
```

For a proposed third gauge `K(e)=I+eY` with `Y^2=0`, the shifted inverse is
exactly `I-(e-2)Y`.  Expanding the full rational identity, rather than its
linearization, gives the high-order equations

```text
e^3:  -Y A Y=0,
e^2:  [A,Y]+2YAY-YA0Y=0,
e^1:  A+[A0,Y]+2YA+2YA0Y-YA_-1Y=0.           (1)
```

These include both nonlinear feedback terms requested at the third layer.

## Universal trace contradiction

Let `E` denote the left side of the order-one equation in (1).  Cyclicity of
trace and `Y^2=0` give

```text
tr(E)  =tr(A)+2tr(YA),
tr(YE) =tr(YA).
```

Indeed, every quadratic feedback trace contains a cyclic `Y^2` and vanishes;
the commutator trace also vanishes.  If `E=0`, the second identity forces
`tr(YA)=0`, and the first then forces `tr(A)=0`.  But the actual extracted
coefficient has `tr(A)=-12`.  Contradiction.

Therefore **no square-zero matrix `Y` whatsoever** solves the exact nonlinear
third-shear equations.  This strictly strengthens the earlier obstruction
to the four-dimensional linear homological family; it is independent of
support, rank, sparsity, or the values of the free coordinates.

## Boundary and next admissible class

The result excludes every third step whose inverse truncates after
`I-(e-2)Y`.  It does not exclude a nilpotent matrix of index at least three,
a gauge with several polynomial coefficients, or a general rational or
sectorial transformation.  Those classes introduce cubic and higher words
and require a new coefficient ledger; the present trace argument must not be
reported as a no-go for all polynomial gauges.

No actual 45-dimensional weighted metric, sectorial frame, cap matching, or
all-`B` endpoint statement follows.  The exact checker is
`computations/t2_joint_nonlinear_third_shear_trace_obstruction.py`.
