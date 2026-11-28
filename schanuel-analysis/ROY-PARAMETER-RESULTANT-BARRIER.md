# Roy-parameter barrier for individual curve resultants

## 1. General parameter region

Write Roy's exponents as

```text
t_0,t_1,s_0,s_1,u > 0
```

with

```text
max(1,t_0,2t_1) < min(s_0,2s_1),
max(s_0,s_1+t_1) < u < (1+t_0+t_1)/2.          (R)
```

Let

```text
h=max(1,t_0,2t_1).
```

For the corrected two-logarithm object

```text
A_m(U)=Res_V(G(U,V),P_N(mU+V,3*2^m)),
```

where `G` is fixed, elementary resultant estimates give the exponent scales

```text
deg A_m       = O_G(N^t_0),
log H(A_m)    = O_G(N^h polylog N).             (1)
```

The term `2t_1` in `h` is forced by selecting among more than `deg_W P_N`
distinct values `3*2^m`: one may need `m` of size `N^t_1`, while evaluating
the `W`-degree costs `N^t_1*m`.  The terms `1` and `t_0` come respectively
from the coefficient height and the substitution `(mU+V)^i`.

## 2. Even a Bezout-strength lower bound is too weak

Suppose, optimistically, that the single-logarithm transcendence measure were
replaced by a lower bound with exponent only linear in degree times logarithmic
height:

```text
-log|A_m(log 2)|
  <= O_G(deg(A_m) log H(A_m)).                 (2)
```

This is the scale of a one-variable Bezout/resultant estimate and is much
stronger than the available Cijsouw--Feldman bound.  By (1), its power cost is

```text
N^(t_0+h).
```

Nevertheless every Roy-admissible parameter tuple satisfies

```text
t_0+h >= (1+t_0+t_1)/2 > u.                   (3)
```

### Proof of (3)

It is enough to prove

```text
t_0+2h >= 1+t_1.
```

If `t_1<=t_0+1`, use `h>=1`:

```text
t_0+2h >= t_0+2 >= 1+t_1.
```

If `t_1>t_0+1`, use `h>=2t_1`:

```text
t_0+2h >= t_0+4t_1 > 1+t_1.
```

This proves (3).  The final strict inequality follows from (R).

## 3. Consequence

No choice of Roy parameters can make an individual-resultant argument close
if its lower-bound cost contains the product

```text
degree * logarithmic height.
```

This rules out, throughout the admissible region:

- applying a polynomial transcendence measure independently to each `A_m`;
- a standard one-variable Bezout identity for a fixed pair of resultants;
- an ordinary arithmetic resultant estimate with the same degree-height
  product;
- improving only constants or logarithmic factors in those estimates.

The earlier numerical gap `3.6 versus 1.3` was therefore not an artifact of
the selected tuple.

## 4. Required qualitative improvement

The Roy upper bound has exponent `N^u`, while each of

```text
h, t_0, 2t_1
```

is individually strictly smaller than `u`.  A closing theorem must therefore
replace the product cost `t_0+h` by a maximum-like or amortized cost, such as

```text
N^h + N^t_0 polylog N,
```

or divide the degree contribution among sufficiently many independent small
factors.

This gives a sharp research interface:

> Prove a simultaneous fixed-curve norm/interpolation inequality for the
> family `A_(m,n,k)` whose per-small-factor cost is
> `O_G(N^h+N^t_0 polylog N)`, not
> `O_G(N^(t_0+h))`.

An inequality of that strength, combined with the upper bound in
`LOW-TRDEG-RESULTANT-OBJECT.md`, would leave a strict Roy margin.  Establishing
it without assuming algebraic independence is the current two-logarithm gate.
