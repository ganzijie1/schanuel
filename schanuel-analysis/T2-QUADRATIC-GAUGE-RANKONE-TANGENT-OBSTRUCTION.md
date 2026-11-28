# T2 quadratic-gauge rank-one tangent obstruction

Date: 2026-11-26

## Algebraic stratification

Write

```text
B(e)=eA+C+e^-1D+e^-2F+O(e^-3),
G(e)=I+eY1+e^2Y2.
```

The highest two necessary equations have rank 60 in the 200 entries of
`(Y1,Y2)`, hence give the established 140-dimensional top family.  Introduce
target coefficients `H0,H1`.  Its next exact stratum is

```text
AY2=0,
AY1+CY2=Y2H0,
A+CY1+DY2=(Y1-4Y2)H0+Y2H1.                 (1)
```

For an inverse-order-one chart, write

```text
G(e)^-1=eL+M+e^-1N+e^-2P+O(e^-3).
```

The leading inverse jet is certified without rational-function sampling by

```text
Y2L=0,
Y2M+Y1L=0,
Y2N+Y1M+L=0,
Y2P+Y1N+M=I.                                (2)
```

The final order-one obstruction in this chart is

```text
R0=C+DY1+FY2-(Y1-4Y2)H1-(I-2Y1+4Y2)H0,
L R0=0.                                     (3)
```

Equations (1)--(3), together with the nonvanishing minor selecting the
inverse-order-one chart, are the requested finite algebraic system.  They do
not require a 140-variable Groebner basis.

## Exact tangent system at the real-invertible candidate

Let `delta G=e deltaY1+e^2 deltaY2`.  Since

```text
delta(G^-1)=-G^-1(delta G)G^-1,
```

remaining in the inverse-order-one stratum to first order is exactly the
vanishing of its `e^4,e^3,e^2` coefficients:

```text
L deltaY2 L=0,
L deltaY2 M+M deltaY2 L+L deltaY1 L=0,
L deltaY2 N+M deltaY2 M+N deltaY2 L
 +L deltaY1 M+M deltaY1 L=0.                (4)
```

The `e^1` coefficient then gives

```text
deltaL=-(L deltaY2 P+M deltaY2 N+N deltaY2 M+P deltaY2 L
         +L deltaY1 N+M deltaY1 M+N deltaY1 L).              (5)
```

Linearizing (1), (3), and using (4)--(5) produces one exact rational matrix
problem in 400 variables `(deltaY1,deltaY2,deltaH0,deltaH1)`.  Its audited
ranks and dimensions are:

```text
rank[tangent to (1) and inverse stratum] = 210,
extended admissible tangent dimension   = 190,
gauge projection dimension              = 120,
target-coefficient fibre dimension      = 70.
```

The derivative of `LR0` adds 16 independent conditions modulo that tangent
space.  Its homogeneous kernel has dimension 174, projecting to 104 gauge
directions with the same 70-dimensional target fibre.

## Strict first-order obstruction

The current candidate has `rank(LR0)=1`, so it is not a point of the zero
locus.  The correct affine Newton question is whether an admissible variation
can satisfy

```text
delta(LR0)=-LR0.                              (6)
```

For (6), the exact coefficient and augmented ranks are

```text
226 / 227.
```

Thus no first-order correction inside this inverse-order-one chart cancels
the present obstruction.  The 174-dimensional homogeneous kernel is not a
solution branch through the candidate; it is only the kernel of the
obstruction derivative at a non-solution.

This is a rigorous local branch obstruction, not a global no-go for the full
140-dimensional family.  Another component, another inverse-order stratum,
or a finite displacement can still contain an exact quadratic gauge.  No
weighted/sectorial frame, Gate E closure, or Schanuel conclusion is claimed.

The exact low-memory checker is
`computations/t2_joint_quadratic_rankone_tangent.py`.
