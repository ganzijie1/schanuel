# Rank condensers and the exponential-node specialization barrier

## 1. Why rank condensers are relevant

The two discrete Roy flows are the commuting automorphisms

```text
sigma_2:(Z,W) -> (Z+U,2W),
sigma_3:(Z,W) -> (Z+V,3W).
```

For one automorphism, matrices of consecutive transforms are Casoratian or
folded-Wronskian matrices.  Rank-condenser theorems show that a determinant
which is nonzero as a polynomial in a formal seed cannot lose all the rank of
an arbitrary coefficient subspace.  The two-flow orbit matrix

```text
(sigma_2^m sigma_3^n P_h)_(m,n,h)
```

is therefore a natural candidate for proving the block incoherence missing
from the curve certificate quotient.

Small exact models support the formal analogy.  For generic symbolic
`Z,U,V`, the `2 x 2` orbit box has nonzero minors on every tested four-monomial
set; apparent numerical zero minors disappear when accidental linear factors
in `Z,U,V` are avoided.  This is evidence about formal nonvanishing only.

## 2. What the folded-Wronskian argument provides

In the usual one-variable construction, a determinant is expanded as

```text
sum_I Plucker_I(M) det(E_I(t)).                (1)
```

Distinct minors `det(E_I(t))` have controlled seed degrees.  A leading seed
degree cannot cancel, so `(1)` is not the zero polynomial.  After choosing a
seed outside the roots, the corresponding map preserves rank.

For the Roy flows, the available numerical seeds have the form

```text
t=2^m3^n,  0<=m,n<=N^s1,
```

and hence

```text
log |t|=O(N^s1).                               (2)
```

To turn formal noncancellation into an archimedean lower bound at the
selected logarithmic point, the leading seed term must dominate all other
Plucker terms.  This requires the seed separation to exceed the coefficient
height of the auxiliary subspace.

## 3. Minimal possible auxiliary height

Let

```text
L=N^(t0+t1+o(1)),  U_target=N^u.
```

The Waldschmidt box condition has the leading form

```text
U_target^2 <= Delta L.
```

Even after optimizing the coefficient-height allowance instead of taking
the conventional `Delta=N`, one must have

```text
Delta >= N^(delta-o(1)),
delta=2u-t0-t1.                                (3)
```

Thus a Plucker coordinate formed from `r` auxiliary vectors can have
logarithmic size on the scale `r N^delta`; a unit gap between seed weights
provides only `r N^s1` in the most favorable determinant comparison.

## 4. Universal inequality

Every Roy-admissible tuple satisfies

```text
delta>s1.                                      (4)
```

Indeed put

```text
h=max(1,t0,2t1),
M=max(h,s1+t1).
```

Roy admissibility gives `u>M`.  If `M=s1+t1`, then
`M>=h>=t0`, and therefore

```text
2M >= (s1+t1)+t0=t0+t1+s1.
```

If `M=h`, use separately `h>=t0` and `h>=s1+t1` to obtain the same
inequality.  In both cases

```text
2u>2M>=t0+t1+s1,
```

which is exactly `(4)` after subtracting `t0+t1`.

For the standard tuple, the optimized height exponent is

```text
delta=2(1.3)-1.2-0.5=0.9,
```

while `s1=0.7`.

## 5. Consequence

The formal rank-condenser theorem can still prove that a suitable orbit
minor is not identically zero in `Q(U,V)`.  It cannot, by leading-term
dominance alone, prove that its specialization at `(log 2,log 3)` is nonzero
or give a useful lower bound there: the coefficient uncertainty is always on
a larger exponential scale than the available seed separation.

The same comparison applies `2`-adically or `3`-adically.  An integer
coefficient of logarithmic height `N^delta` may carry valuation of that
order, while changing a grid index changes the node valuation only on the
`N^s1` scale.

This rules out the direct pipeline

```text
formal folded-Wronskian nonzero
  + choose the largest allowed exponential node
  + leading-term domination.
```

It does not rule out rank condensers as a nonvanishing component.  To become
useful they must be paired with a cancellation-free norm, a positivity
structure, or a height-sharing identity that avoids comparing an individual
seed gap with the full auxiliary coefficient height.

## 6. Generic hitting-set size is also outside the Roy region

The standard folded-Wronskian lossless condenser has at most

```text
r(n-r)
```

bad scalar seeds for a rank-`r` subspace of an `n`-dimensional ambient
space.  Applied without extra structure to the present coefficient box, the
relevant scales are

```text
r=N^(t0+o(1)),
n=N^(t0+t1+o(1)).
```

Thus a generic hitting-set argument requires more than

```text
N^(2t0+t1+o(1))
```

seeds.  The complete two-flow Roy box supplies only

```text
N^(2s1+o(1))
```

distinct pairs, or at most that many distinct scalar nodes `2^m3^n`.

Every Roy-admissible tuple satisfies

```text
2s1<2t0+t1.                                    (5)
```

To see this, admissibility gives `u>1` and
`u<(1+t0+t1)/2`, hence `t0+t1>1`.  It also gives

```text
s1+t1<u<(1+t0+t1)/2,
```

so `2s1<1+t0-t1`.  Finally `t0+t1>1` and `t1>0` imply
`1+t0-t1<2t0+t1`, proving `(5)`.

Consequently the off-the-shelf bad-seed degree bound cannot even guarantee
that the allowed Roy grid contains a rank-preserving specialization.  A
usable condenser must improve the generic `r(n-r)` bound by exploiting the
fixed curve quotient, the rectangular pair of commuting flows, or the
specific exponential-polynomial grading.

## 7. Sources

- V. Guruswami and S. Kopparty, *Explicit subspace designs*, Combinatorica
  36 (2016), 161--185.
- M. A. Forbes, R. Saptharishi and A. Shpilka, *Pseudorandomness for
  multilinear read-once algebraic branching programs, in any order*, and
  the associated folded-Wronskian/rank-condenser development.
- M. A. Forbes and V. Guruswami, *Dimension expanders via rank condensers*,
  LIPIcs APPROX/RANDOM 2015, 800--814.
