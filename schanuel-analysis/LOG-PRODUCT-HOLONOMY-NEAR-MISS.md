# The four-dimensional logarithm-product local system

Keeping `log(2)log(3)` as a product, instead of linearizing it into
dilogarithms, gives a smaller denominator cost and a notably better analytic
budget.  The basic univalent criterion still fails, but the construction
turns irrationality into a precise overconvergent connection problem at
infinity.

## 1. The local system

Put

```text
f(x)=log(1+x),  g(x)=log(1+2x).
```

Then `f(1)g(1)=log(2)log(3)`.  The differential module

```text
1, f, g, f*g
```

has rank four over `Q(x)`.  Indeed, monodromy about `-1` changes only `f`,
and monodromy about `-1/2` changes only `g`; applying these two monodromies to
a putative rational-function relation successively kills the coefficients of
`fg,f,g,1`.

## 2. Exact denominator types

The two logarithms have denominator exponent 1.  Write

```text
f(x)g(x)=sum_{n>=2} c_n*x^n,
c_n=(-1)^n*sum_{k=1}^{n-1} 2^(n-k)/(k*(n-k)).
```

The common denominator exponent of the first `N` product coefficients is
exactly `3/2`.

For the upper bound, primes `p>sqrt(N)` occur to exponent at most one when
`p>N/2`, and at most two when `p<=N/2`; smaller prime powers contribute
`o(N)`.  Thus

```text
log D_N <= theta(N)+theta(N/2)+o(N)=(3/2+o(1))*N.
```

For the matching lower bound, if `p` is an odd prime, the coefficient
`c_(p+1)` has reduced denominator divisible by `p`, since after multiplication
by `p` its two exceptional summands give

```text
2^p+2 = 4 (mod p).
```

If `2p<=N`, the coefficient `c_(2p)` has denominator divisible by `p^2`:
the unique double-pole summand is `2^p/p^2`, whose numerator is `2` modulo
`p`.  Hence

```text
log D_N >= theta(N)+theta(N/2)+o(N),
lim_N log D_N/N=3/2.
```

The type rows are therefore

```text
(0,1,1,3/2).
```

They can be represented in CDT's column format by one column of height `1`
starting at row 2 and one column of height `1/2` starting at row 4.  The
rearrangement cost is

```text
tau=(1*0+3*1+5*1+7*(3/2))/16=37/32=1.15625.
```

## 3. Analytic radii

The universal-cover conformal radius of

```text
C minus {-1,-1/2}
```

at zero is exactly

```text
C_H=Gamma(1/4)^4/(4*pi^2)=4.37687923045...,
log C_H=1.47633596597... > 37/32.
```

This is the first construction in this project whose universal-cover radius
exceeds its rearranged denominator cost.

It does not directly satisfy the univalent theorem.  Any contractible planar
domain containing zero and omitting the nearest puncture `-1/2` has conformal
radius at most `4*(1/2)=2` by the Koebe quarter theorem.  The natural common
slit domain `C minus (-infinity,-1/2]` attains radius 2, and

```text
log 2=0.6931... < 37/32.
```

Thus Theorem 2.7.1 cannot close the argument.  The larger radius is available
only to a non-univalent universal covering map, where Theorem 2.5.1 contains
the full Bost--Charles double integral rather than only the conformal radius.

## 4. Irrationality as an overconvergent connection problem

Move the target `x=1` to infinity by

```text
x=z/(1+z).
```

Then

```text
F(z)=log((1+2z)/(1+z)),
G(z)=log((1+3z)/(1+z)),
```

and

```text
F(infinity)=log 2,  G(infinity)=log 3.
```

Suppose, for contradiction, that

```text
c=log(2)log(3) is rational.
```

The function

```text
H_c(z)=F(z)G(z)-c
```

then has rational Taylor coefficients at zero, belongs to the rational
four-dimensional logarithmic local system with singularities
`{-1,-1/2,-1/3}`, and is holomorphic at infinity with `H_c(infinity)=0`.
Conversely, a rational constant `c` with this property must equal
`log(2)log(3)`.  Therefore

```text
log(2)log(3) is irrational
```

is equivalent to the assertion that the rational Taylor lattice in this
local system has no vector of the form `FG-c`, `c in Q`, vanishing at
infinity.

This is stronger information than mere rank: it combines a rational
structure at zero with an overconvergence and zero condition at another
singular fiber.  The next step is to insert this exact filtration into CDT's
fine bounds (Theorems 6.0.2, 7.1.6, and 8.0.1), which explicitly account for
submodules, integrations, and the Bost--Charles energy.  A rank-only use of
Theorem 2.5.1 cannot prove irrationality because the four functions already
exist unconditionally.

## 5. Why direct insertion into the fine bounds still fails

The target-to-infinity coordinate introduces a third genuine puncture.  The
pair `-1/2,-1/3` alone has exact twice-punctured universal-cover radius

```text
R_pair=2.98621057166...,
log R_pair=1.09400521628... < 37/32,
log R_pair-37/32=-0.06224478372....
```

Deleting the puncture `-1` only enlarges the radius, so this is already a
rigorous upper bound for every analytic disc map avoiding the full singular
set.  The positivity hypothesis in the basic and fine CDT bounds therefore
fails after the target is moved to infinity.

This obstruction is invariant among all Moebius changes that fix the
expansion point and send `x=1` to infinity.  Such a change necessarily has
the form

```text
z=kappa*x/(1-x).
```

It sends the two original punctures to `-kappa/2,-kappa/3`; changing `kappa`
scales the conformal radius and the geometric coefficient denominators by the
same factor.  Hence it cannot improve the arithmetic-analytic margin.

There is also a formal sensitivity obstruction.  Replacing `FG` by `FG-c`
for rational `c` changes only a constant coefficient and preserves:

- the `Q(z)`-linear span together with `1`;
- every asymptotic denominator type;
- all monodromy and meromorphic-continuation data;
- the integration vector in Theorems 6--8.

Consequently the stated CDT rank bounds cannot detect the simple zero at
infinity without an additional construction that converts it into either a
new `Q(z)`-independent branch or an asymptotically growing vanishing
filtration.  Viable next options are a non-Moebius rational pullback whose
ramification improves the puncture geometry, or an extension of the slope
method that includes a second-fiber evaluation filtration.

The companion script `computations/log_product_holonomy.py` verifies the
coefficient denominators, the prime congruences, the exact two-puncture
radius, and all numerical margins.
