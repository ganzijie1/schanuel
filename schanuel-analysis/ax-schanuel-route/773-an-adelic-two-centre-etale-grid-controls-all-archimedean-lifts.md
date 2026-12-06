# 773. An adelic two-centre etale grid controls all archimedean lifts

> **Interface correction (Note 774).**  Sections 1--3 and the exact
> cofactor calculation (4.2)--(4.3) are valid.  The analytic residual
> `y-exp(x)` in (4.4) is not algebraic at an algebraic lift, so its
> `Q^-T` power cannot itself be used in a product formula.  The valid
> transfer requires a scale-dependent algebraic Hermite section whose first
> `T-1` selected jets are already small.  Note 774 gives the corrected
> Taylor estimate and the generic-point no-go statement that prevents an
> exact algebraic residual shortcut.

Note 772 reduced rational two-channel splitting to two nearby algebraic
centres and the determinant of their cofactor vectors.  A naive
single-embedding approximation leaves open the possibility that conjugate
points or other sheets have enormous exponential size.  The number-field
Minkowski lattice removes that problem: approximate simultaneously at every
archimedean embedding.

## 1. Cofactor-adapted finite coordinates

Use Note 434 and enlarge the field of definition to a number field `L`.
After deleting fixed divisors, there is a finite etale map

```text
tau=(t,t_2,...,t_d):W^o -> U subset A_L^d,             (1.1)
```

where `t=C_i/C_j` is a nonconstant cofactor ratio.  At the selected complex
embedding `sigma_0:L -> C`, the generic point `p` lies over

```text
xi_(sigma_0)=tau(p).                                    (1.2)
```

For every other archimedean embedding `sigma`, choose a point
`xi_sigma in U_sigma(C)` and a compact neighbourhood `K_sigma` contained in
the etale open.  At `sigma_0`, choose a small compact neighbourhood of
`tau(p)` on which the selected inverse branch is defined.  Respect complex
conjugation when specifying these targets.

## 2. Simultaneous bounded-conjugate approximation

Let

```text
L_R=L tensor_Q R,
Lambda=the Minkowski image of O_L in L_R.
```

The lattice `Lambda` has a bounded fundamental parallelepiped.  Therefore,
for every `xi in L_R^d` and every positive integer `Q`, there is
`a_Q in O_L^d` such that

```text
||a_Q-Q xi||_sigma <= C_L                              (2.1)
```

at every archimedean embedding.  Put `b_Q^-=a_Q/Q`.
Choose a fixed nonzero `eta in O_L` and define

```text
b_Q^+=b_Q^-+(eta/Q,0,...,0).                           (2.2)
```

Then, uniformly over all archimedean embeddings,

```text
b_Q^+-xi=O_L(1/Q),
b_Q^--xi=O_L(1/Q),                                     (2.3)
```

and

```text
h(b_Q^+)+h(b_Q^-)=O_L(log Q).                          (2.4)
```

For all sufficiently large `Q`, both points lie in every chosen `K_sigma`.

### Proof

Choose a nearest lattice representative to `Q xi` modulo a fixed bounded
fundamental domain, independently in the `d` coordinates.  This proves
(2.1), and (2.2) changes the bound only by the fixed archimedean sizes of
`eta`.  All archimedean coordinates of `a_Q/Q` are bounded, while the finite
denominator divides `Q`; the standard height formula gives (2.4).  Since the
complements of the selected etale neighbourhoods are closed and the target
tuple lies in their interiors, (2.3) gives the last assertion.  QED.

## 3. Algebraic lifts and uniform archimedean control

At `sigma_0`, let `z_Q^+` and `z_Q^-` be the two values of the selected
analytic inverse branch over `b_Q^+` and `b_Q^-`.  They are algebraic points:
each is a root of the finite algebraic fibre of (1.1).  Etaleness gives

```text
||z_Q^+-p||+||z_Q^--p||=O_W(1/Q).                      (3.1)
```

Finite-map height functoriality gives

```text
h(z_Q^+)+h(z_Q^-)=O_W(log Q).                          (3.2)
```

More importantly, every conjugate and every other point in the two finite
fibres stays in a fixed archimedean compact set.  Indeed, after replacing the
chosen affine models by finite models over the compact base neighbourhoods,
the inverse image of their union is compact.  Regular coordinate functions
are bounded there.  Thus for all archimedean embeddings and all sheets,

```text
|x_i(z)|+|y_i(z)|+|exp(x_i(z))| <= C_W.                (3.3)
```

This is the point missed by a one-place height estimate: height
`O(log Q)` alone would permit an individual conjugate `x_i` of polynomial
size and hence `exp(x_i)` of exponential size.  The simultaneous Minkowski
choice gives the stronger compactness (3.3).

## 4. Exact cofactor determinant and collision size

Normalize the two cofactor components on the chart as

```text
alpha(z)=(t(z),1).                                      (4.1)
```

The two-centre determinant from Note 772 is exactly

```text
Delta_Q
 =det [t(z_Q^-)  1; t(z_Q^+)  1]
 =t(z_Q^-)-t(z_Q^+)
 =-eta/Q.                                               (4.2)
```

In particular,

```text
Delta_Q !=0,
h(Delta_Q)=log Q+O_L(1).                               (4.3)
```

At the selected embedding, put

```text
f_i(z)=y_i(z)-exp(x_i(z)).                              (4.4)
```

Since `f_i(p)=0`, (3.1) gives

```text
f_i(z_Q^+)=O_W(1/Q),
f_i(z_Q^-)=O_W(1/Q).                                   (4.5)
```

Hence every **analytic** residual lying in the `T`-th power of the local
ideal `(f_1,...,f_n)` is `O_W(Q^(-T))`, up to the explicitly charged
coefficient norm.  This statement alone is not an algebraic small-value
certificate: `exp(x_i(z_Q))` is generally transcendental.  It becomes useful
only after an algebraic Hermite section has been shown to have a small
selected jet packet, as formulated in Note 774.

## 5. Saturation cannot be free

Over the localized ring `O_L[1/Q]`, (4.2) may be a unit (after choosing
`eta` to be a unit).  Globally this localization has charged the denominator
`Q`.  If each projective cofactor row `[a_Q:Q]` is cleared integrally, its
two-by-two determinant is, up to sign,

```text
Q eta.                                                  (5.1)
```

For a channel coefficient rank `s`, Note 772 therefore incurs a global
denominator/index scale

```text
s log Q+O_L(s).                                         (5.2)
```

This is not an artefact of the construction.  Two cofactor values that are
`O(1/Q)` apart at one embedding while remaining bounded at every other
embedding cannot have a globally unit difference without compensating
finite or archimedean size, by the product formula.

## 6. The reduced numerical inequality

Suppose a scale-dependent algebraic scalar determinant has the corrected
small-jet property of Note 774 through order `T_Q-1`, two-channel rank
`s_Q`, and total algebraic height/degree slope `H_Q` after all other sheets
and certificate variables are included.  Conditional on that small-jet
input, the grid gives
the three leading scales

```text
selected collision saving:    T_Q log Q,
two-centre saturation charge: s_Q log Q,
remaining global charge:      H_Q log Q.               (6.1)
```

Thus increasing the approximation denominator cannot by itself create a
margin: the decisive condition is the coefficient inequality

```text
T_Q > s_Q+H_Q+o(T_Q).                                  (6.2)
```

Any separated Kummer resultant gain is added to the left side only after
the Fitting transfer of Note 772; any denominator, Bernoulli, cofactor, and
certificate cost belongs to `H_Q`.

This removes uncontrolled conjugate growth from the selected-sheet problem
and leaves a finite small-jet-versus-height ledger.  It proves neither the
small-jet input nor (6.2).

## Status

- `THEOREM`: two algebraic cofactor-adapted centres can approximate the
  selected point at rate `Q^-1` simultaneously with bounded conjugates and
  height `O(log Q)`.
- `THEOREM`: all sheets of the finite etale cover remain archimedeanly
  bounded, while the selected **analytic** residuals are `O(Q^-1)`.
- `THEOREM`: `Delta_Q=-eta/Q`; the rank-`s` saturation charge is exactly of
  scale `s log Q`.
- `REDUCTION`: conditional on the algebraic small-jet packet of Note 774,
  the remaining obstruction is the explicit slope inequality (6.2).

