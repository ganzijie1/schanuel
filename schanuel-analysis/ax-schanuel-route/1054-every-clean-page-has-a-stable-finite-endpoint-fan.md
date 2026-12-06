# Every clean page has a stable finite endpoint fan

Status: an all-`s` combinatorial description of the columns needed for a
transpose--Smith analysis of the `s`-th clean endpoint page.  It proves the
stable number of generator families, gives a common Newton truncation, proves
that every such column belongs to the prescribed total-degree staircase, and
finds the sharp uniform threshold at which the positive and negative fans
have disjoint endpoint support.  It makes no rank or Smith-normality claim.

## 1. The stable positive fan

Put

```text
B=2L+1,             q_s=B+s,             1<=s<=2L-2.       (1.1)
```

Thus `q_s` is the `s`-th clean page.  For a Newton column write

```text
e=i-j,     r=min(i,j),     a=L-e,     D_+=L-e+r+2v.
```

The positive endpoint fan through the current page consists of the types

```text
(a,r,v),       a+r+2v<=2s+1.                         (1.2)
```

The node triangle `|e|+r<=L` says

```text
0<=a<=2L,       0<=r<=min(a,2L-a).                  (1.3)
```

If `L>=s+1`, the second upper bound in (1.3) is automatic under (1.2):
indeed `a+r<=2s+1-2v<=2L-1`.  Hence the stable type set is simply

```text
F_s^+={(a,r,v): 0<=r<=a, a+r+2v<=2s+1}.            (1.4)
```

Let `k=r+v`.  The inequalities give `0<=k<=s`; for fixed `k` there are
`k+1` choices of `r`, and then

```text
r<=a<=2s+1-2k+r,
```

so there are `2(s-k+1)` choices of `a`.  Consequently

```text
N_s=|F_s^+|
   =2 sum_(k=0)^s (k+1)(s-k+1)
   =2 binom(s+3,3).                                 (1.5)
```

For `s=1` this recovers the eight generators in Note 1050.  Reflection
`(i,j,u,v)<->(j,i,v,u)` gives a second fan of the same size.

## 2. One common `u`-truncation is honest

The depth inequality and `r<=a` imply

```text
r+v<=s.                                             (2.1)
```

For every type in (1.4), take the common range

```text
0<=u<=B-1.                                          (2.2)
```

Then its source valuation satisfies

```text
q_0=r+u+v<=B+s-1=q_s-1.                            (2.3)
```

Thus all `N_s B` columns are genuinely old columns at page `q_s`.  The
larger type-dependent ranges allowed by (2.3) are deliberately discarded;
(2.2) is the rectangular truncation needed for a fixed Toeplitz/Smith
problem.

These columns also lie in the actual total-degree staircase `Lambda_L`, not
only in the ambient source.  First, in both signs of `e=L-a`, (1.2)--(1.3)
give

```text
i+j+v = 2r+|L-a|+v <= L+s.                         (2.4)
```

For `a<=L`, use `r<=a` and
`2r+v-a<=(r+v)<=s`; for `a>=L`, use `a+r<=2L` and
again `r+v<=s`.  Hence, by (2.2),

```text
i+j+u+v<=3L+s<=5L-2.                              (2.5)
```

The number of ambient node columns of total degree strictly greater than
`5L-2` is

```text
binom(L+5,4)-2.                                    (2.6)
```

Indeed, after replacing the four coordinates by their deficits from
`(L,L,2L,2L)`, one counts quadruples of sum at most `L+1`; only the two
violations of the first two caps must be removed.  For every `L>=2`,

```text
binom(L+5,4)-2 > (2L+1)^2 >= D_L,                 (2.7)
```

where `D_L` is the number of columns omitted by `Lambda_L` (Note 1027).
Therefore the omitted upper segment is exhausted before total degree
`5L-2`, proving (2.5) belongs to `Lambda_L`.  Notice that this argument also
works in the nonstable small-`L` range after imposing the true triangle
condition (1.3).

## 3. The sharp support-separation threshold

At page `q_s`, the negative endpoint nearest the origin is

```text
n_- = -(q_s+L-(2s+1)) = -3L+s.                    (3.1)
```

Consider a nonzero coefficient of a positive-fan column.  In the exact
coefficient formula write the two exponential indices as `p,zeta`.  If
`v=0`, the Newton factor forces `zeta=0`, so

```text
n=e+p>=e>=-L>n_-.                                  (3.2)
```

Here `e>=-L` is the node-triangle bound, and
`n_-=-3L+s<=-L-2` is the clean-range bound.  If `v>=1`, then (1.2) gives
`a-r<=2s-1`, while

```text
n=e+p-zeta,       q_s=r+h+p+zeta
```

gives

```text
n=e-q_s+r+h+2p >= L-a-q_s+r >= -L-3s.             (3.3)
```

For `L>=2s+1`, the last quantity is strictly greater than `-3L+s`.
Thus the positive fan vanishes columnwise on every negative endpoint, and
reflection gives the converse vanishing:

```text
L>=2s+1  =>  positive and negative endpoint fans are block separated.
                                                               (3.4)
```

This uniform threshold is sharp.  At `L=2s`, the legitimate type

```text
(a,r,u,v)=(2s-1,0,0,1),       (i,j,u,v)=(1,0,0,1) (3.5)
```

has depth `2s+1` and a nonzero coefficient at the opposite endpoint
`n=-3L+s=-5s`: take `h=p=0`, `zeta=q_s`, and use
`S(q_s,1)=1`.

For each fixed `s`, the clean condition begins at

```text
L_min(s)=max(2,ceil((s+2)/2)).                     (3.6)
```

Therefore, for each fixed `s`, all failures of the separated stable model
lie in the explicit finite interval

```text
L_min(s)<=L<=2s.                                   (3.7)
```

This is not a uniform finite-exception assertion when `s` is allowed to grow
with `L`: the latter half of the clean range remains coupled.  Inside (3.7),
`L<=s` may clip the type set by (1.3), while
`s+1<=L<=2s` already has all `N_s` types but the two endpoint supports can
still couple.  These are finite base cases for any induction in fixed `s`;
they must not be silently absorbed into the stable Smith calculation.

## 4. Consequence for the next Smith problem

For every fixed `s` and every `L>=2s+1`, the positive transpose problem is
a rectangular module with exactly

```text
2 binom(s+3,3) generator families, each multiplied by
1,T,...,T^(B-1).                                   (4.1)
```

All these columns are old, are in `Lambda_L`, and are invisible on the
opposite endpoint fan.  Hence a future local-Smith proof may work on this
finite generator matrix without either enlarging the source or assuming
the unknown central-minor theorem.  What remains is to determine its Smith
exponents and prove that its boundary symbol has the required rank.

## 5. Verification

Run

```text
python tools/check-general-clean-endpoint-fan.py
```

The checker enumerates the stable and clipped type sets, verifies (1.5),
the common truncation and degree bounds, independently counts (2.6), checks
actual staircase membership in small degrees, audits exact endpoint
coefficients around the threshold (3.4), and verifies the witness (3.5).
