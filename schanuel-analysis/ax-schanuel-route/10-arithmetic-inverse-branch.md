# Arithmetic inverse branches

## 1. The algebraic anchor at the origin

Let

```text
Phi(x)=P(x,exp(x)),
P in Qbar[X,Y^{+-1}]^m.
```

Although a simple zero `c` is transcendental in general, the same map has
an exact algebraic value at the origin:

```text
Phi(0)=P(0,1) in Qbar^m.
```

Assume first that

```text
det J_Phi(0) != 0.
```

The local inverse branch `h` at `t_*=Phi(0)` then satisfies

```text
h(t_*)=0,
exp(h(t_*))=1,
```

so all of its initial data are algebraic. If an analytic continuation of
this branch reaches `t=0` with value `h(0)=c`, then the desired point is a
special value at an algebraic endpoint of a differential system with
algebraic initial data.

## 2. The nonlinear Pfaff system

Put `g=exp(h)`. Differentiating `Phi(h(t))=t` gives

```text
partial h / partial t = J_Phi(h)^{-1},
partial g / partial t = diag(g) partial h / partial t.
```

Since

```text
J_Phi(x) = (D_j P_i)(x,exp(x)),
```

the right-hand side is rational in `(h,g)` with coefficients in `Qbar`.
Thus `(h,g)` solves an integrable rational Pfaff system over `Qbar` and has
algebraic initial value `(0,1)` at the algebraic parameter `t_*`.

This is stronger arithmetic structure than an arbitrary local inverse germ.
It is the correct place to seek a special-value theorem.

## 3. Why existing E/G-function theorems stop short

Siegel--Shidlovskii, Beukers' refinement, and the current arithmetic-holonomy
bounds concern solutions of finite-rank linear differential systems, or
equivalently holonomic arithmetic functions. The inverse system above is
nonlinear and is not generally reducible to finite rank.

The one-variable map

```text
Phi(x)=x exp(x)
```

already gives the Lambert inverse `h(t)=W(t)`, with expansion

```text
W(t) = sum_{n>=1} (-n)^(n-1) t^n/n!.
```

This inverse is differentially algebraic but is not a generic G- or
E-function output of a finite-rank linear system. Its coefficient arithmetic
also exhibits the factorial-scale cost introduced by nonlinear inversion.
Therefore it is invalid to classify an arbitrary inverse branch of `Phi` as
a G-function merely because `Phi` is built from polynomials and exponentials.

Arithmetic Gevrey theory describes coefficient growth for broad classes of
differential equations, including nonlinear ones at the formal level, but
the available algebraic-independence theorems for special values again rely
on holonomy/linearity hypotheses. They do not currently imply `IPS` for the
Pfaff system above.

## 4. Two independent global obstructions

Even a future nonlinear special-value theorem would need two additional
clauses.

### 4.1 Branch connection

The inverse germ based at `(t_*,0)` must analytically continue to the chosen
zero `(0,c)`. Nonproper exponential-polynomial maps can have critical and
asymptotic values, and different preimages can belong to different sheets of
the inverse Riemann domain. Local nonsingularity at `0` and `c` does not by
itself put the two germs in the same continuation orbit.

### 4.2 Singular algebraic anchor

The determinant `det J_Phi(0)` may vanish. The origin still gives algebraic
map data, but no ordinary inverse germ starts there. A valid argument would
need a resolution/Puiseux version of the arithmetic initial-value theorem,
or a separate reason that the Khovanskii compression can be chosen regular
at the origin as well as at `c`. No such simultaneous-regularity result has
been proved.

## 5. Precise target

### TARGET NAPH (nonlinear arithmetic Pfaff holonomy)

Let an integrable rational Pfaff system over `Qbar` arise from the inverse of
a numerical exponential-polynomial map as in Section 2. Suppose a branch
with algebraic initial data analytically continues between two algebraic
parameter values and remains nonsingular at the endpoint. Prove a lower
bound for the transcendence degree of its endpoint value, with the only
exceptions coming from rational linear subgroups of the exponential graph.

For an `m`-component endpoint with `Q`-linearly independent additive
coordinates, the required lower bound is `m`.

This target contains the exact arithmetic content of `IPS` in the
regular-anchor, connected-branch case. It is deliberately stated beyond
linear holonomy: restricting it to G/E-functions would omit Lambert-type
inverse branches already present in elementary exponential-polynomial maps.

## 6. Quantitative one-variable test

Let

```text
Omega = W(1),  Omega exp(Omega)=1.
```

Its transcendence follows immediately from Lindemann--Weierstrass: if
`Omega` were nonzero algebraic, then both `exp(Omega)` and `1/Omega` would
be algebraic. This qualitative argument gives no useful irrationality
measure.

For a rational approximation `p/q` near `Omega`, the nonvanishing derivative
of `x exp(x)-1` gives

```text
|Omega-p/q| asymp |p exp(p/q)-q|/q.
```

Thus a finite irrationality exponent for `Omega` requires a polynomial lower
bound for a linear form in `1` and `exp(p/q)` while the rational exponent
itself has height growing with `q`. General effective
Lindemann--Weierstrass estimates prove nonvanishing, but their dependence on
the exponent height is too costly to yield the required `q^{-C}` bound by
direct substitution.

### TARGET W-MU

Prove that `W(1)` has finite irrationality exponent by a centre-uniform
interpolation determinant using the exact equation `Omega exp(Omega)=1`.

`STATUS W-MU-OPEN.` Zudilin explicitly posed whether the Omega constant is
non-Liouville and asked for an irrationality measure. The source describes
the problem as untouched. The present literature screen found no later
primary theorem resolving it; this is a status report, not an impossibility
claim.

The coordinatewise determinant of
`15-coordinatewise-dilation-packet.md` clarifies which half is missing here.
Since `exp(Omega)=1/Omega>1`, its geometric Vandermonde nodes already satisfy
an elementary exponential lower bound. The unresolved step is the
defect-driven construction of sufficiently small nonzero auxiliary forms,
namely the one-dimensional instance of `MDIL-SMALL`.

This target is stronger than the one-variable case of `IPS`, which is
already settled qualitatively, but it tests precisely the quantitative
small-value mechanism isolated by `MDIL-SMALL` without multivariate geometry or
rank-one collision bookkeeping.

## 7. Relation to the dilation determinant

The two active formulations attack complementary halves of the same gap:

- `NAPH` tries to obtain a special-value theorem from algebraic initial data
  and analytic continuation;
- `MDIL-SMALL` in `15-coordinatewise-dilation-packet.md` tries to manufacture
  the missing defect-driven small auxiliary forms directly from integer multiples and
  jet collisions.

A plausible synthesis is to use the algebraic anchor to control denominator
growth of inverse-branch jets, while using the dilation orbit to provide the
many evaluations and rank-one collision structure needed for a determinant
contradiction. Neither half alone currently supplies the required nonzero
lower bound.
