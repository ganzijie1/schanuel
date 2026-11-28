# Optimization of the generalized two-log common kernel

## 1. The two-parameter family

For the endpoints `1/3,1/2`, put

```text
phi(t)=t(t-1/3)(t-1/2).
```

The balanced common kernel used previously is the `A=2,B=3` member of

```text
K_n(t)=C^n phi(t)^(A n)/(t-1)^(B n),
0<B<3A.
```

The Laurent exponents around `t=1` range from `-Bn` to `(3A-B)n`.
Consequently its optimistic moving-denominator width is

```text
W(A,B)=max(B,3A-B).
```

Any fixed-prime clearing needed at the rational endpoints can only increase
the arithmetic cost, so this width gives the most favorable possible budget
for this family.

Write `x=B/A` and

```text
F_x(t)=log|phi(t)|-x log|t-1|.
```

The critical equation is

```text
(t-1)phi'(t)-x phi(t)=0.                 (1)
```

For `0<x<3`, (1) has one root `alpha` in `(0,1/3)`, one root `beta` in
`(1/3,1/2)`, and one root `gamma` in `(1,infinity)`.  Its discriminant is

```text
(x^4-6x^3+93x^2-332x+2268)/1296 > 0
```

on this interval.  The main residue mode is governed by `gamma`.

The root locations are elementary: the left side of (1) has alternating
signs at `0,1/3,1/2`, is negative at `1`, and tends to positive infinity.
The discriminant is positive because on `0<x<3` its numerator is bounded
below by `2268-81-332^2/(4*93)>0`.  These three sign changes therefore
account for all roots.

## 2. Which endpoint saddle controls the error

Set `u=t/(1-t)`.  A direct calculation gives

```text
phi(t)/(1-t)^3 = u(2u-1)(u-1)/6.
```

The intervals `(0,1/3)` and `(1/3,1/2)` become `(0,1/2)` and `(1/2,1)`.
The cubic on the right has equal absolute values at `u` and `1-u`, whereas

```text
|phi(t)|/(1-t)^x
 = |u(2u-1)(u-1)| (1+u)^(x-3)/6.
```

For `x<3`, the last factor is strictly larger at `u` than at `1-u` when
`0<u<1/2`.  Hence the maximum on the first interval is strictly larger than
the maximum on the second.  The error mode is always governed by `alpha`,
not by a saddle switch.

Define the one-step analytic log-gap

```text
g(x)=F_x(gamma(x))-F_x(alpha(x)).
```

The kernel gap is `A g(x)`, while its optimistic width is
`A max(x,3-x)`.

## 3. Exact optimization

Since `alpha` and `gamma` are stationary points, the envelope theorem gives

```text
g'(x)=log((1-alpha)/(gamma-1)).           (2)
```

For `x>=3/2`, differentiate `g(x)/x`.  After inserting (2), all powers of
`|t-1|` cancel:

```text
x g'(x)-g(x)=log(|phi(alpha)|/phi(gamma)) < 0.
```

Indeed `phi(gamma)>phi(1)=1/3`, while for `0<alpha<1/3` each factor makes
`|phi(alpha)|<1/3`.  Thus `g(x)/x` is strictly decreasing.

For `x<=3/2`, differentiation of `g(x)/(3-x)` gives the numerator

```text
(3-x)g'(x)+g(x)
 = log( R(gamma)/R(alpha) ),
R(t)=|phi(t)|/|t-1|^3.
```

For `gamma>1`, all three factors in

```text
R(gamma)=gamma/(gamma-1)
         * (gamma-1/3)/(gamma-1)
         * (gamma-1/2)/(gamma-1)
```

are greater than one.  For `0<alpha<1/3`, the corresponding three factors
are respectively less than `1/2,1/3,1/2`, so `R(alpha)<1/12`.  The derivative
is therefore positive.

It follows rigorously that

```text
g(x)/max(x,3-x)
```

has its unique maximum at `x=3/2`.  The balanced exponent ratio already used
in the project is optimal throughout the entire two-parameter family.

At `x=3/2`, the critical polynomial is

```text
18t^3-41t^2+19t-2,
```

and its relevant roots give

```text
alpha = 0.151493790702734375...
gamma = 1.693089740719700668...
g(3/2) = 5.9598244036474308969...
maximal gap/width = g(3/2)/(3/2)
                  = 3.9732162690982872646...
```

## 4. Consequence for algebraic relations

For a polynomial relation of degree `d`, the naive Hadamard denominator
width is `d W(A,B)`, while cancellation of its leading mode gives only the
one-step gap `A g(B/A)`.  Therefore every member of this generalized kernel
family satisfies the optimistic bound

```text
analytic gap / degree-d arithmetic width
 <= 3.9732162690982872646... / d.
```

Taking a power of the relation multiplies numerator and denominator of this
ratio by the same amount, as proved in `MULTILOG-COMMON-KERNEL.md`.

This is a family-wide no-go theorem: changing only the zero multiplicity and
pole order cannot produce an all-degree algebraic-independence argument.  A
successful construction must introduce genuinely independent mode
cancellations, a cheaper symmetric-tensor lattice, or additional variables
whose global arithmetic is not measured by this Laurent width.

The companion script `computations/generalized_kernel_budget.py` recomputes
the roots, the optimum constant, and an integer scan.
