# The direct CDT Apery-Hadamard specialization to log(2)log(3) fails analytically

The Calegari--Dimitrov--Tang logarithm-product construction does specialize
algebraically to `log(2)log(3)`.  However, its 17-function holonomy argument
cannot reach this specialization.  A second singularity lies so close to the
filled modular cusp that even the largest possible inner disc map misses the
necessary denominator threshold.  This is an analytic obstruction independent
of the parity and linear-independence details of the specialization.

## 1. The target is exactly the `(a,b)=(3,2)` specialization

CDT use

```text
eta_a = (1/2) log((a+1)/(a-1)).
```

Thus

```text
eta_3 = (1/2)log 2,
eta_2 = (1/2)log 3,
eta_3 eta_2 = (1/4)log 2 log 3.
```

If `log(2)log(3)` were rational, their Hadamard-product combination

```text
P_ab = H(3,x) star H(2,x) - eta_3 eta_2 A(3,x) star A(2,x)
```

would therefore have rational Taylor coefficients and the required recessive
or overconvergent branch.  This is the correct mechanism for making the
hypothetical value relation visible; unlike replacing `FG` by `FG-c`, it can
create a function independent of the pure comparison module.

## 2. The obstructing singularity

The four Hadamard singularities before symmetrization are

```text
x=(a +/- sqrt(a^2-1))(b +/- sqrt(b^2-1)).
```

After CDT's quotient coordinate `y=x^2/(x-1)`, the smallest branch is the one
made overconvergent.  For `(a,b)=(3,2)`, another genuine singularity is

```text
x_1=(3-2sqrt(2))(2+sqrt(3))
   =0.6403186876478954889...,
y_1=x_1^2/(x_1-1)
   =-1.1399202785096382066....
```

The remaining two non-small singularities are approximately
`4.3419613074` and `22.8001743164`; the pure module also has its modular
singularities.  The single value `y_1` already forces failure.

## 3. A sharp universal derivative upper bound

CDT write their Hauptmodul in the cusp-filling coordinate as

```text
h(q)=-256 q product_(n>=1) (1+q^n)^24.
```

There is a positive real `q_1` with `h(q_1)=y_1`.  Since every factor in the
product is greater than one,

```text
q_1 < |y_1|/256 < 1.14/256 < e^-1.
```

Any admissible inner map `psi:D->D` whose image avoids `y_1` under `h` must,
in particular, omit `q_1`.  The curvature `-1` hyperbolic density of the
punctured disc gives the exact covering derivative at zero

```text
rho(D minus {q_1},0)
  =2 q_1 log(1/q_1)(1-q_1^2).
```

The function `q log(1/q)(1-q^2)` is increasing on the interval in question.
Consequently every such `psi`, and `phi=h o psi`, satisfy

```text
|phi'(0)|
 <=256 rho(D minus {q_1},0)
 <2(1.14) log(256/1.14)
 <12.35,

log|phi'(0)| < 2.514.
```

High-precision evaluation gives the much more precise diagnostic values

```text
q_1                         =0.00404049151850945655...
rho(D minus {q_1},0)        =0.04453671336597626644...
256 rho                     =11.4013986216899242...
log(256 rho)                =2.43373603398827534....
```

## 4. Comparison with the arithmetic cost

The 17-function CDT logarithm module has, before any extra cost caused by the
even parameter `b=2`, the denominator threshold

```text
tau = 1032659/242760 = 4.253826824847586....
```

Their holonomic bound requires `log|phi'(0)|>tau`.  The universal analytic
upper bound `2.514` is already smaller by more than `1.7`.  Hence:

> Even granting the `(3,2)` specialization the optimistic denominator type
> and all required functional independence, the direct 17-function CDT
> Apery-Hadamard construction cannot prove the irrationality of
> `log(2)log(3)`.

This explains quantitatively why the published theorem needs the two integer
parameters to be extremely close.  In that regime all three non-small
singularities move far from the filled cusp; for `(3,2)`, `y_1` remains close
enough to impose a fatal conformal-size cap.

The companion script `computations/cdt_target_specialization.py` reproduces
the singularities, modular inverse, punctured-disc radius, and threshold gap.

