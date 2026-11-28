# T2 quadratic-gauge rank-one frontier

Date: 2026-11-26

## Exact decomposition of the quadratic family

For `G(e)=I+eY1+e^2Y2`, the highest-layer solution space has dimension 140.
Fix the canonical rank-six projection `Y2` onto `ker(A1')`.  Eliminating the
first unknown target coefficient gives a 60-dimensional affine space for
`Y1`.  The intrinsic tangent map `delta Y1 -> A1' delta Y1` has

```text
rank 1,
kernel dimension 59.
```

The successful construction used a chosen `10+50` coordinate partition of
this chart.  That partition is not an invariant dynamics decomposition; the
audited invariant statement is the `1+59` split above.  It still replaces a
140-variable Groebner calculation by small exact linear solves.

## A three-layer exact, globally invertible candidate

One small-integral choice in that coordinate chart produces exact rational matrices
`Y1,H0,H1` satisfying

```text
A1'Y2=0,
A1'Y1+A0'Y2=Y2H0,
A1'+A0'Y1+A_-1'Y2=(Y1-4Y2)H0+Y2H1.
```

Thus the `e^3,e^2,e^1` coefficients of

```text
B(e)G(e)=G(e-2)H(e)
```

match exactly.  The gauge has ranks `rank(Y1)=3`, `rank(Y2)=6` and

```text
det G(e)=(e^2+1)^4 q(e)/1224,
q(e)=349e^4-740e^3+2550e^2-2620e+1224.
```

Exact Sturm counting gives no real root of `q`.  Moreover

```text
q(e)-50e^4
 =(e-2)(299e^3-142e^2+2266e+1912)+5048,
```

so `q(e)>=50e^4` for every `e>=2`.  The candidate is globally invertible on
all real, hence all actual, windows.

## Why it is not yet an order-zero frame

The exact inverse has maximum Laurent order one and a rank-one leading
coefficient.  Therefore matching only through `e^1` is insufficient.  With
the extracted `A_-2'`, the remaining constant numerator is

```text
R0=A0'+A_-1'Y1+A_-2'Y2
   -(Y1-4Y2)H1-(I-2Y1+4Y2)H0.
```

If `L=lim_(e->infinity)e^-1G(e)^-1`, then

```text
rank(L)=1,  rank(LR0)=1.
```

Hence the actual transformed rational operator still has an order-one
term.  This candidate is a strict near-solution, not a Birkhoff frame.
The final condition for this chart is the ten-entry rank-one equation
`LR0=0`.

## Conditional weighted-window bound

The determinant lower bound and exact inverse orders give

```text
||G(e)||=O(e^2),  ||G(e)^-1||=O(e).
```

Thus its condition number is `O(e^3)`.  On the actual 45-dimensional
`wedge^2` layer the endpoint condition number is at most `O(e^6)`.  Window
products telescope, so this is an endpoint polynomial cost rather than a
product over every step.  If the final rank-one equation is solved elsewhere
in the 140-dimensional family, this supplies the required polynomial
falling/Birkhoff Gram distortion interface.

At present that statement is conditional: the displayed candidate has
`LR0 != 0`.  The full family is not classified, and no sectorial frame,
cap matching, all-`B` estimate, Gate E closure, or Schanuel proof is claimed.

The exact checker is
`computations/t2_joint_quadratic_gauge_rank_one_frontier.py`.
