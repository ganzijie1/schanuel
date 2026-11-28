# A five-term dilogarithm family for `log(2)log(3)`

The five-term relation produces a much shorter exact dilogarithmic
representation of `log(2)log(3)`. More generally it gives a two-parameter
family indexed by positive powers of 2 and 3. This note proves that every
member of that natural family still fails the standard arithmetic-holonomy
radius condition.

## 1. A rational five-term identity

In a real branch where the displayed arguments stay below 1, Spence's
five-term relation may be written

```text
Li_2(x)+Li_2(y)-Li_2(xy)
-Li_2(x(1-y)/(1-xy))-Li_2(y(1-x)/(1-xy))
=log((1-x)/(1-xy))*log((1-y)/(1-xy)).
```

Given `A,B>1`, set

```text
x=(1-A)/B,  y=(1-B)/A.
```

Then the two logarithmic arguments are `A,B`, while the last two dilogarithm
arguments are `1-A,1-B`. Consequently

```text
log(A)log(B)
 = Li_2((1-A)/B)+Li_2((1-B)/A)
   -Li_2((1-A)(1-B)/(AB))-Li_2(1-A)-Li_2(1-B).
```

Taking `A=2` and `B=3`, two equal terms cancel and give

```text
log(2)log(3)=Li_2(-1/3)-Li_2(1/3)-Li_2(-2).
```

For arbitrary integers `a,b>=1`, take `A=2^a`, `B=3^b` and divide the right
side by `ab`. This gives a rational G-function with value `log(2)log(3)`.

## 2. Exact geometric normalization

Let `g_1=gcd(A-1,B)` and `g_2=gcd(B-1,A)`. The reduced denominators of the
five dilogarithm arguments have least common multiple

```text
L=AB/(g_1*g_2).
```

The denominator of the product argument is already this number and is a
multiple of the other two nonintegral denominators. After replacing `t` by
`Lx`, all geometric Taylor coefficients are integral up to the fixed factor
`ab`, and the target is `x=1/L`.

The five punctures, before cancellation of duplicate terms, are

```text
B/[L(1-A)], A/[L(1-B)], AB/[L(1-A)(1-B)],
1/[L(1-A)], 1/[L(1-B)].
```

## 3. The denominator exponent remains 2

The signed first moment of the five unscaled arguments is

```text
(A-1)(B-1)(A+B-1)/(AB),
```

which is nonzero. For every sufficiently large prime `p`, Fermat reduction
therefore makes the numerator of the `p`-th scaled coefficient congruent to a
fixed nonzero rational number modulo `p`. Its reduced denominator contains
`p^2`. Together with the upper bound from `lcm(1,...,N)^2`, this proves

```text
lim_N log D_N/N=2.
```

Thus the filtration `1,xH'(x),H(x)` again has types `(0,1,2)` and cost
`tau=13/9`.

## 4. Uniform radius obstruction for all `a,b>=1`

First suppose that the terms with arguments `(1-B)/A` and `1-A` do not
cancel. Two genuine negative punctures are then

```text
-u=-1/[L(A-1)],  -Bu=-B/[L(A-1)].
```

Since `L` is a multiple of `B/g_1` and `g_1<=A-1`, one has `u<=1/B`.
Deleting the other punctures only enlarges the universal-cover conformal
radius. Hempel's twice-punctured-plane estimate gives

```text
R <= 2u*(C_H+log(B-1))
  <= 2/B*(C_H+log(B-1)).
```

The last expression is decreasing for `B>=3`; hence

```text
R <= (2/3)*(C_H+log 2)
  = 3.3800176073...,
log R < 13/9.
```

There is one possible cancellation pattern that affects this chosen pair:

```text
(1-B)/A=1-A,  equivalently B-1=A(A-1).
```

In that case `g_1=1`, `g_2=A`, and hence `L=B`.  The terms with arguments
`(1-A)/B` and `1-B` cannot cancel: equality would require
`A-1=B(B-1)`, which is impossible for `A=2^a,B=3^b` (reduce modulo 8 for
`a>=3`, and check `a=1,2`).  Their punctures have moduli

```text
1/(A-1),  1/[AB(A-1)].
```

Hempel's estimate for this same-ray pair gives

```text
R <= 2/[AB(A-1)]*(C_H+log(AB-1))
  <= (C_H+log 5)/3
  < exp(13/9).
```

Thus cancellation of a displayed five-term singularity does not create an
exception to the obstruction.

Therefore every positive-power member fails the standard CDT
arithmetic-holonomy condition. The exact two-puncture radius is considerably
smaller: a search through `1<=a,b<=12` is maximized by `(1,1)` and `(2,1)`,
with pair upper bound `1.4316547331...`.

This no-go theorem does not cover linear combinations of several five-term
identities arranged to cancel prime moments, or algebraic pullbacks that
change both singularity geometry and denominator filtration.

The companion script `computations/five_term_dilog_search.py` verifies the
identity, denominator formula, first moment, exact pair radii, and bounded
search.

For the general five-term relation and its Bloch-group interpretation, see
D. Zagier, *The Dilogarithm Function*, mirrored as
`literature/zagier-dilogarithm.pdf`.
