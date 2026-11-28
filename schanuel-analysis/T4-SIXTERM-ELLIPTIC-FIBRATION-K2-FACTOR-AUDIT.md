# T4 six-term elliptic-fibration K2-factor audit

## 0. Verdict

The optimized six-term surface has an explicit elliptic fibration which
factors the coordinate weight-three symbol through an elliptic `K2` symbol.
On the degree-seven cover put

```text
t=xyz,  U=x^7,  V=y^7,  c(t)=1-8t-3t^2.
```

The surface equation becomes

```text
U V (U+V+c(t)) = t^7.                                  (0.1)
```

For fixed `t` this is a plane cubic.  With the flex at infinity as origin it
has the Weierstrass model

```text
Y^2+c(t)XY+t^7Y=X^3.                                   (0.2)
```

Its singular fibers are

```text
t=0:                         I_21,
t=infinity:                  IV*,
c(t)^3-27t^7=0:              seven I_1 fibers.
```

Their Euler numbers sum to `21+8+7=36`, agreeing with the independently
computed surface Euler number.  The trivial elliptic lattice has rank

```text
2 + rank(A_20) + rank(E_6) = 28.
```

Since `28<=rho(S)<=30`, Shioda--Tate gives Mordell--Weil rank in `[0,2]`.
The model has a rational three-torsion section `(X,Y)=(0,0)`; no non-torsion
section is asserted.

Most importantly, over `Z[1/2]` the Milnor symbols satisfy

```text
{U,V,t}=49 {x,y,t}=49 {x,y,z}.                          (0.3)
```

The raw symbol `{U,V}` has nontrivial tame symbols at two flexes, but they
cancel in the explicit integral combination

```text
eta = 3{U,V}+7{t,U/V} in K2(E/Q(t)).                    (0.4)
```

Indeed all tame residues of `eta` are one.  Moreover, over `Z[1/2]`,

```text
eta cup {t} = 147 {x,y,z}.                              (0.5)
```

Thus the coordinate `K3` class is genuinely the cup product of an
unramified elliptic-fiber `K2` owner with the base Kummer class, up to the
explicit integer 147.  This supplies a concrete odd-weight polarized middle
variation `R^1 pi_* Z`, rather than an abstract Tate-only biextension.
Extending `eta` over every singular fiber and constructing its adelic height
remain open.

## 1. Quotient coordinates and descent

The degree-seven cover is

```text
-x^7-y^7+z^7-1+8xyz+3x^2y^2z^2=0.
```

The deck group is `(Z/7)^2`.  The monomial `t=xyz` and the seventh powers
`U=x^7`, `V=y^7` are invariant, so (0.1) descends to the quotient surface.
Indeed `z^7=t^7/(UV)`, and multiplying the cover equation by `UV` gives

```text
t^7=UV(U+V+1-8t-3t^2).
```

The projective cubic

```text
UV(U+V+cR)-t^7R^3=0
```

has the rational flex `O=[1:0:0]`, whose tangent is `V=0`.  Put

```text
[X:Y:Z]=[t^7 R:t^7 U:V].
```

On the generic fiber this transforms the cubic into (0.2), with
Weierstrass coefficients

```text
a1=c(t), a3=t^7, a2=a4=a6=0.
```

## 2. Discriminant and fibers

For `y^2+a1xy+a3y=x^3`, the standard invariants are

```text
c4 = a1(a1^3-24a3),
c6 = -a1^6+36a1^3a3-216a3^2,
Delta = a3^3(a1^3-27a3).
```

Consequently

```text
Delta(t)=t^21(c(t)^3-27t^7).                            (2.1)
```

The degree-seven factor in (2.1) is squarefree over `Q`, so its roots give
seven nodal `I_1` fibers.  At zero, `c4(0)=1` and `ord_0 Delta=21`, giving
`I_21`.

To inspect infinity, use `s=1/t` and the line bundle `O(3)`.  The minimal
local coefficients are

```text
a1=s(s^2-8s-3),  a3=s^2.
```

They satisfy

```text
ord_s(c4,c6,Delta)=(3,4,8),
```

which is Kodaira type `IV*`.  The fiber root lattices are `A_20` and `E_6`.
Together with the fiber and zero-section hyperbolic plane, they give the
rank-28 trivial lattice that was previously seen as 27 resolution curves
plus a polarization.

The point `(0,0)` on (0.2) has tangent `Y=0`, which meets the cubic there
with multiplicity three.  It is therefore a rational section of exact order
three on the generic fiber.

## 3. Symbol factorization

Since `t=xyz`, multilinearity gives

```text
{x,y,t}={x,y,xyz}={x,y,z}
```

after inverting two; the repeated-entry corrections are 2-primary.  Taking
seventh powers in the first two slots gives

```text
{U,V,t}={x^7,y^7,t}=49{x,y,t}.
```

Equation (0.3) follows.  The factor 49 is not a new mysterious denominator:
it is exactly the order of the deck group and is compatible with the
seven-primary circuit/quotient lattice already in the ledger.  At `p=3`,
`1/49` is integral and the invariant projector is harmless.

The divisors of the affine functions `U/R`, `V/R` on the generic cubic are
supported at its three flexes `O=[1:0:0]`, `P=[0:1:0]`,
`Q=[1:-1:0]`:

```text
div(U/R) = -O+2P-Q,
div(V/R) =  2O-P-Q,
div(U/V) = -3O+3P.
```

Local expansion of the cubic gives

```text
partial_(O,P,Q) {U,V}   = (t^7,t^-7,1),
partial_(O,P,Q) {t,U/V} = (t^-3,t^3,1).
```

Therefore the residues of (0.4) are

```text
(t^(21-21),t^(-21+21),1)=(1,1,1).
```

There are no other zeros or poles of `U,V`, so localization proves that
`eta` is an integral `K2` class on the smooth generic elliptic curve.  Its
cup product with `t` is

```text
3{U,V,t}+7{t,U/V,t}=3*49{x,y,z},
```

because the second term has a repeated `t` and is 2-primary.  This proves
(0.5).  Since the coordinate normal function has nonzero rank-two
derivative, `eta` is nonzero rationally.

This factorization changes the height search.  The corrected fiber class `eta`
lives in the `K2`/elliptic-regulator setting and its Abel--Jacobi realization
uses the polarized odd-weight local system `R^1 pi_*Z`.  Cupping with the
base unit `t` restores the desired weight-three surface class.  A valid
terminal must still:

1. extend `eta` over the `I_21`, `IV*` and seven `I_1` fibers and compute all
   vertical localization terms;
2. build the dual elliptic `K2` normal function or an equivalent self-dual
   three-weight extension;
3. compute its canonical local heights at `2,3,7,97180927`;
4. prove a positive rank-two pullback on the coefficient-label lattice; and
5. attach its top symmetric theta layer to CommonRoy.

The rational three-torsion section alone has zero Neron--Tate height and
cannot supply the positive terminal.

## 4. Gate status

```text
ELLIPTIC_FIBRATION_EQUATION:                 EXPLICIT
WEIERSTRASS_MODEL:                           EXPLICIT
SINGULAR_FIBERS:                             I21 + IV* + 7 I1
TRIVIAL_LATTICE_RANK:                        28
MORDELL_WEIL_RANK_INTERVAL:                  [0,2]
RATIONAL_THREE_TORSION_SECTION:              YES
COORDINATE_K3_AS_ELLIPTIC_K2_CUP_BASE_UNIT:  YES, factor 147 over Z[1/2]
INTEGRAL_CORRECTED_GENERIC_FIBER_K2_CLASS:   EXPLICIT
SINGULAR_FIBER_VERTICAL_EXTENSION:           OPEN
ELLIPTIC_ADELIC_HEIGHT_TERMINAL:              OPEN
SCHANUEL_PROVED:                             FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_elliptic_fibration_k2_factor.py
```

The checker verifies the cubic and Weierstrass transformations, all
invariants and fiber orders, the squarefree seven-fiber factor, the
Shioda--Tate rank interval, the flex divisor/tame table, and the symbol
coefficients 49 and 147.
