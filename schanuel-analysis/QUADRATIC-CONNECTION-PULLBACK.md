# A quadratic pullback that survives every two-puncture test

The Moebius change sending the evaluation point to infinity misses the CDT
radius threshold by about `0.06225`.  A ramified quadratic pullback can lower
the denominator cost and change the puncture geometry simultaneously.  One
explicit candidate survives all pairwise conformal-radius obstructions.

## 1. The pullback

Set

```text
X(z)=z^2/(z^2-3z+1).
```

Then `X(0)=0` and `X(infinity)=1`.  Define

```text
F(z)=log(1+X(z))
    =log(2z^2-3z+1)-log(z^2-3z+1),

G(z)=log(1+2X(z))
    =log(3z^2-3z+1)-log(z^2-3z+1).
```

At infinity, `F` and `G` tend respectively to `log 2` and `log 3`.  Hence, if
`c=log(2)log(3)` were rational, `F(z)G(z)-c` would have rational Taylor
coefficients at zero and vanish at infinity.

## 2. Exact denominator types

For `k=1,2,3`, factor formally

```text
1-3z+kz^2=(1-alpha_k*z)(1-beta_k*z)
```

and put `S_k(n)=alpha_k^n+beta_k^n`.  These are integers satisfying

```text
S_k(0)=2, S_k(1)=3,
S_k(n)=3S_k(n-1)-kS_k(n-2).
```

The logarithm coefficients are

```text
[z^n]F=-(S_2(n)-S_1(n))/n,
[z^n]G=-(S_3(n)-S_1(n))/n.
```

Their first moments vanish.  For every sufficiently large prime `p`, Fermat
reduction gives integral `p`-th coefficients, while the `2p`-th coefficients
retain one factor `p` in the denominator.  Thus each logarithm has exact
denominator exponent `1/2`.

For the product, at degree `2p+2` the two exceptional convolution terms give

```text
p*[z^(2p+2)](FG) = 4 (mod p),
```

and at degree `4p` the double exceptional term gives

```text
p^2*[z^(4p)](FG) = 2 (mod p).
```

The complementary upper bound follows by separating primes at `N/2` and
`N/4`; smaller prime powers contribute `o(N)`.  Therefore the exact types are

```text
(0,1/2,1/2,3/4),
tau=(3/2+5/2+7*(3/4))/16=37/64=0.578125.
```

Direct computation through `N=500` gives `log D_N/N=0.72144` for the product,
consistent with convergence to `3/4`.

## 3. Genuine singularities

After all cancellations, the six finite singularities are the roots of

```text
z^2-3z+1,
2z^2-3z+1,
3z^2-3z+1.
```

Explicitly they are

```text
(3+-sqrt(5))/2,
1/2, 1,
1/2 +- i*sqrt(3)/6.
```

For every one of the 15 puncture pairs, Agard's elliptic-integral formula was
used to compute the exact universal-cover conformal radius of the corresponding
twice-punctured plane.  The smallest pair bound is

```text
R_pair=2.993516806...,
log R_pair-37/64=0.518323885... > 0.
```

It comes from the pair `(3-sqrt(5))/2` and
`1/2+i*sqrt(3)/6`.  Thus no two-puncture deletion can disprove the required
positivity `log R>37/64`.

This is only a necessary screening result.  The full plane with all six
punctures can have a substantially smaller universal-cover radius.  Also,
Koebe's theorem gives a univalent radius at most
`4*(3-sqrt(5))/2=1.52786... < exp(37/64)`, so a successful application must
be genuinely multivalent.  The next decisive computation is the hyperbolic
density at zero of the full six-punctured plane, preferably with a certified
uniformization or a rigorous comparison domain.

## 4. Search provenance

The candidate arose from the integer family

```text
X_(a,b,c)(z)=(a*z^2+b*z)/(a*z^2+c*z+1),
```

which always sends `0` to `0` and infinity to `1`.  A bounded search over
`|a|<=12`, `|b|,|c|<=30` first used Hempel bounds, then exact Agard radii for
the surviving candidates.  The case `b=0` is arithmetically preferred because
both logarithms lose their first moment.  The search is evidence for candidate
selection, not a global optimality theorem.

The companion script `computations/quadratic_connection_pullback.py` verifies
all exact recurrences, denominator congruences, finite denominator growth, and
the 15 pair radii for the selected candidate.

## 5. Full-domain numerical screening

To estimate the missing full-domain radius, the script
`computations/punctured_liouville_fem.py` solves

```text
Delta u=exp(2u)
```

on a triangulated plane with small circles removed around every puncture and a
large outer circle.  The metric `exp(u)|dz|` has curvature `-1`; cusp
asymptotics supply the truncated Dirichlet boundary values, and the estimated
covering radius is `2/exp(u(0))`.

For the candidate `c=-3`, varying the puncture radius from `0.08` to `0.015`,
the outer radius from `5` to `10`, and the mesh from roughly 5,000 to 41,000
vertices produced

```text
1.50 < R_FEM < 1.57,
-0.17 < log(R_FEM)-37/64 < -0.12.
```

A common-resolution scan of `c=-5,...,5` in
`X=z^2/(z^2+cz+1)` also put every candidate below the threshold; the largest
observed radius was about `1.62`, versus `exp(37/64)=1.78269...`.

These computations are strong evidence that the quadratic family fails after
all punctures are imposed.  They are not a proof: the finite cusp and outer
boundary truncations currently have no rigorous error enclosure.  A certified
Liouville/accessory-parameter computation, or a comparison theorem giving an
upper bound below `exp(37/64)`, remains required before H18 can be closed.
