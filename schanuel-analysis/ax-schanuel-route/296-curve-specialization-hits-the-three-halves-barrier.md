# Rank-three curve specialization hits the three-halves barrier

## Status

- `REDUCTION` treats the first unknown case of the one-column statement
  isolated in Notes 293--295.
- `THEOREM` constructs bounded-degree algebraic points converging to a
  hypothetical rank-three counterexample and makes the available
  simultaneous logarithm estimate uniform along them.
- `BARRIER` computes the exact height exponent supplied by Gaudron's
  simultaneous linear-forms theorem.  It is `3/2`, whereas bounded-degree
  approximation supplies only a fixed polynomial smallness exponent.

## 1. The rank-three counterexample curve

Let `a_1,a_2,a_3 in Qbar` be linearly independent over `Q`, let
`alpha != 0`, and put

```text
y=(exp(a_1 alpha),exp(a_2 alpha),exp(a_3 alpha)).
```

The rank-three instance of WAMS is

```text
trdeg_Qbar Qbar(y_1,y_2,y_3) >= 2.                 (WAMS_3)
```

If this fails, Baker's theorem and Note 295 exclude transcendence degree
zero, so `y` is a generic complex point of an irreducible algebraic curve
`C/Qbar` in `G_m^3`.

Choose a rational function `t in Qbar(C)` which is unramified at the selected
complex point `y`.  After enlarging a fixed number field `K`, it defines a
finite map

```text
t:C -> P^1
```

over `K`.  Write `theta=t(y)`.  On a small disc about `theta`, the selected
sheet gives analytic algebraic functions

```text
x_i(r),  x_i(theta)=y_i,
```

and analytic logarithms `u_i(r)` satisfying

```text
exp(u_i(r))=x_i(r),   u_i(theta)=a_i alpha.
```

## 2. Bounded-degree algebraic approximation

Complex continued fractions over the Gaussian integers give infinitely many
`r=p/q in Q(i)` such that

```text
|r-theta| <= C_theta |q|^(-2).
```

Put `H=|q|` and take the point `x(r)` on the selected analytic sheet.  The
finite-map height inequality gives constants depending only on `(C,t)` with

```text
[K(x(r)):K] <= deg(t),
h(x(r)) <= C_1 log H+C_2.
```

Thus both the algebraic degree and the coefficient field degree remain
bounded, while the logarithmic height is `O(log H)`.

Consider the two algebraic-coefficient logarithmic forms

```text
Lambda_2(r)=a_2 u_1(r)-a_1 u_2(r),
Lambda_3(r)=a_3 u_1(r)-a_1 u_3(r).
```

They vanish at `theta`, so analyticity gives

```text
max(|Lambda_2(r)|,|Lambda_3(r)|) <= C_3 H^(-2).    (2.1)
```

They cannot both vanish at a nearby algebraic point.  If they did, then
`u(r)=beta a`; all three `exp(a_i beta)` would be algebraic.  The rank-two
case of Note 295 forces `beta=0`, and the identity point is avoided by
shrinking the disc.

## 3. Proper rational logarithm spans disappear

Let `T_r` be the smallest rational subspace of `Q^3` whose complexification
contains `u(r)`.  Suppose `dim T_r<3` along an infinite subsequence.  Thus
the lattice of exact logarithmic relations contains a nonzero vector.

A bounded-degree small-basis theorem first gives a polynomially bounded
basis `v_j` of the multiplicative relation lattice, with

```text
v_j.u(r)=2 pi i k_j,   k_j in Z.
```

The integers `k_j` are bounded by `O(||v_j||)` because the selected logarithms
remain in a fixed compact set.  If the multiplicative relation lattice has
rank one, its primitive generator has `k_1=0`, since an exact relation exists.
If its rank is at least two, the combinations `k_j v_1-k_1 v_j` span the
kernel of the period map; at least one is nonzero.  Consequently there is a
nonzero `n(r) in Z^3` with

```text
n(r).u(r)=0,
||n(r)|| <= C_4(1+h(x(r)))^C_5 <= C_6(log H)^C_5.
```

Since `a_1,a_2,a_3` are `Q`-linearly independent, `n.a` is a nonzero
algebraic number.  Liouville's inequality, with the fixed vector `a`, gives

```text
|n.a| >= C_7 ||n||^(-C_8).
```

On the other hand `u(r)=alpha a+O(H^(-2))`, so `n.u(r)=0` gives

```text
|alpha| |n.a| <= C_9 ||n|| H^(-2),
```

contradicting the preceding polylogarithmic lower bound for large `H`.
Consequently

```text
T_r=Q^3                                                   (3.1)
```

for all sufficiently large approximants in the sequence.  In particular the
hard case cannot be evaded by choosing algebraic approximants whose logarithms
have an accidental rational dependence.

## 4. Exact Gaudron exponent

Apply Theorem 2.1 of Gaudron to the three logarithms `u_i(r)` and the two
forms above.  In his notation:

```text
n=3,
t=2,
T_u=Q^3,
W_0=K(a_1,a_2,a_3),
s=dim_Q(T_u)-dim_K(W_0)=3-1=2.
```

All coefficient heights and number-field degrees are bounded.  The point
height parameters satisfy `log a_j=O(log H)`.  Optimizing Gaudron's free
archimedean parameter at `e asymp log H` keeps his auxiliary integer `a`
bounded and yields

```text
log max(|Lambda_2(r)|,|Lambda_3(r)|)
   >= -C_10 (log H)^(3/2)/(log log H)^(1/2).        (4.1)
```

Keeping `e` fixed gives a slightly weaker logarithmic factor but the same
decisive power `3/2`.  The power is the dimension ratio

```text
|J|/s = 3/2:
three independent logarithms / two transverse forms.
```

## 5. Why there is no contradiction

The analytic upper bound (2.1) says only

```text
log max |Lambda_i(r)| <= -2 log H+O(1).
```

For large `H`, this is compatible with (4.1), because

```text
(log H)^(3/2)/(log log H)^(1/2) >> log H.
```

Therefore the bounded-degree curve specialization does not prove WAMS_3.
It identifies a sharp threshold for this strategy:

```text
TARGET 296.1 (curve-sensitive logarithm distance)

For algebraic points x of bounded degree on one fixed algebraic curve
C in G_m^3 and a fixed Qbar-line L with no rational direction, prove

  log dist(log x,L) >= -C_C,L h(x)^(1-delta)

for some delta>0.  More generally, a sharp linear estimate

  log dist(log x,L) >= -kappa h(x)+o(h(x))

would suffice along the approximating sequence only if its explicit slope
kappa is smaller than the analytic approximation slope after the height
comparison.
```

The distinction is essential: an arbitrary lower bound of the shape
`-C h(x)` does not by itself contradict (2.1), because (2.1) is also only
exponential-linear in the point height.  The earlier version of this note
incorrectly listed an unspecified linear-height bound as sufficient.

The standard analytic subgroup theorem treats arbitrary algebraic points of
`G_m^3` and pays the ambient ratio `3/2`; it does not use that all points lie
on a fixed curve.  Exact unlikely-intersection theorems for curves control
points lying in algebraic subgroups, not points merely close to the
non-rational Lie line `L`, so they do not supply the corrected Target 296.1.

## 6. Attempts to amplify the approximation

Taking finite differences at several nearby algebraic parameters can make
analytic combinations vanish to high order.  Ordinary `k`-th differences,
however, have coefficient mass at least of binomial scale, which enters the
heights of the resulting algebraic products.  Root-of-unity averaging uses
only linear coefficient mass,

```text
sum_(zeta^k=1) log f(r+delta zeta)-k log f(r)=O(delta^k),
```

but this smallness exists for every algebraic function `f`; its algebraic
height has the same `k log(1/|delta|)` scale.  It cancels the special value
`Lambda(theta)=0` rather than amplifying it.  Isolating one analytic sheet
also causes compositum degree growth.  Hence these filters create no
product-formula surplus.

## 7. Consequence for the main route

Notes 293--295 reduce the final toric cylinder to WAMS, with rank three the
first unknown scalar layer.  The present note shows:

```text
rank-three cylinder
 -> algebraic curve C in G_m^3
 -> bounded-degree algebraic approximants of height O(log H)
 -> two forms of size H^(-2)
 -> Gaudron lower bound with height power 3/2
 -> no contradiction.
```

Thus the next useful theorem is not a better generic Baker constant.  It
must exploit the fixed-curve constraint, or provide a second independent
arithmetic smallness mechanism that changes the dimension ratio.

## Sources

- Eric Gaudron, *Minorations simultanees de formes lineaires de logarithmes
  de nombres algebriques*, Bull. Soc. Math. France 142 (2014), Theorems 1.1
  and 2.1; arXiv:1004.3652.
- Standard height functoriality for finite morphisms of projective curves.
- Gaussian continued fractions / Dirichlet approximation over `Q(i)`.
- Small-basis bounds for multiplicative-relation lattices of bounded-degree
  algebraic numbers, in the form originating with Masser.
