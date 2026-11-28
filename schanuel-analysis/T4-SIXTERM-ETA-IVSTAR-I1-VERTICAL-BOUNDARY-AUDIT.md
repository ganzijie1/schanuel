# T4 six-term eta: IV* and I1 vertical-boundary audit

## 0. Verdict

Write the generic-fiber class using the affine functions

```text
u=U/R,  v=V/R,
eta=3{u,v}+7{t,u/v}.
```

On the minimal regular elliptic surface, with K-groups tensored by
`Z[1/2]`, `eta` has
trivial vertical tame boundary at

```text
c(t)^3-27t^7=0:  all seven I1 fibers;
t=infinity:       all seven components of the IV* fiber.
```

The two statements require different arguments.  At an `I1` root the total
space is already regular and the unique fiber component sees `t,u,v` as
units.  At infinity the singular Weierstrass model must first be resolved;
generic-fiber unramifiedness alone would not suffice.

For the `IV*` fiber, put `s=1/t`.  In minimal coordinates its equation and
the two functions are

```text
y^2+s(s^2-8s-3)xy+s^2y=x^3,
u=s^-3 y/x,  v=s^-1/x.                                (0.1)
```

The cubic base change and scaling

```text
s=r^3,  x=r^4 X,  y=r^6 Y
```

give the good model

```text
Y^2+r(r^6-8r^3-3)XY+Y=X^3.                            (0.2)
```

In additive Milnor notation, modulo the already isolated two-primary
diagonal symbols,

```text
eta=6{s,x}-4{s,y}+3{x,y}
   --> 3{X,Y}={X^3,Y}.                                 (0.3)
```

Thus every term involving the ramification parameter `r` cancels.  The
order-three deck action on the good special curve

```text
E0: Y^2+Y=X^3
```

is `(r,X,Y)->(zeta r,zeta^-1 X,Y)`.  The last expression in (0.3) is
invariant, so it descends without dividing by three.  The three fixed points are
`P=(0,0)`, `Q=(0,-1)` and `O`; their quotient singularities are three
`A2` chains.  Direct local-unit calculations below show that (0.3) has
unit tame symbol on both exceptional curves in every chain.  It is also
unramified at the generic point of the central component.  Consequently
all seven `IV*` components have zero boundary in
`K1(k(D)) tensor Z[1/2]`.

This closes only the `IV* + 7 I1` part of the extension problem.  The
`I21` boundary at `t=0`, the two-primary refinement, the global motivic
extension, all local heights and the Schanuel gate are not claimed here.

## 1. The seven nodal fibers

Let

```text
D(t)=c(t)^3-27t^7,  c(t)=1-8t-3t^2.
```

The exact gcd calculation gives `gcd(D,D')=1`, and `D(0)=1`.  Hence every
root `alpha` is nonzero and gives a simple `I1` fiber.  A minimal
Weierstrass fibration with a simple discriminant zero has regular total
space at its nodal fiber.  There is therefore one vertical codimension-one
generic point and no exceptional vertical divisor.

At that generic point, `t=alpha` is a unit.  Neither `u` nor `v` vanishes
identically on the irreducible nodal cubic, so

```text
ord_F(t)=ord_F(u)=ord_F(v)=0.
```

Both tame symbols in `eta` are consequently `1`.  Notice that horizontal
zeros and poles of `u,v` meet the fiber in closed points; they do not change
the valuation at the vertical generic point.

## 2. Minimal coordinates at infinity

The line bundle has degree three.  If `(X_t,Y_t)` are the finite-chart
Weierstrass coordinates, the minimal coordinates at infinity are

```text
x=s^6 X_t,  y=s^9 Y_t.
```

The projective transformation used in the elliptic-fibration audit gives

```text
u=U/R=Y_t/X_t=s^-3 y/x,
v=V/R=t^7/X_t=s^-1/x,
u/v=s^-2 y.
```

Expanding the definition of `eta` gives (0.3):

```text
3{u,v}+7{s^-1,s^-2y}
 =6{s,x}-4{s,y}+3{x,y}.                               (2.1)
```

Substitution of `s=r^3,x=r^4X,y=r^6Y` in (2.1) gives

```text
18{r,X}-12{r,Y}
+(-18{r,X}+12{r,Y}+3{X,Y})
=3{X,Y}={X^3,Y}.
```

This is an actual cancellation of vertical parameter symbols, not an
inference from the generic elliptic tame table.

## 3. The three A2 quotient charts

The special curve of (0.2) is smooth.  The action fixes exactly `P,Q,O`.
Near each point choose the indicated parameter of `E0`; together with `r`
it has quotient weights `(1,-1)` modulo three.  The minimal resolution of
each quotient has two exceptional valuations, represented by the interior
rays `(2,1)` and `(1,2)`.  Crucially, use the invariant presentation
`{X^3,Y}`, not the non-invariant function `X` by itself.

At `P`, take `q=X`.  The equation gives

```text
X^3=Y(Y+1),  Y+1=1 at P.
```

Thus `X^3` and `Y` have the same positive order along either exceptional
valuation, while their quotient is the unit `Y+1`, reducing to `1`.
Their tame symbol is therefore a sign times a power of `Y+1`; its class
vanishes after tensoring the target K-group by `Z[1/2]`.

At `Q`, again take `q=X`.  The second entry `Y` is a unit reducing to
`-1`, whereas `X^3` has positive order.  Hence

```text
partial {X^3,Y}=a power of -1.
```

This is two-primary and vanishes in `K1 tensor Z[1/2]`.

At `O`, put

```text
w=1/Y,  q=X/Y.
```

The curve equation becomes `w+w^2=q^3`, and

```text
X^3=(1+w)/w^2,  Y=1/w.
```

The powers of `w` cancel in the tame symbol, leaving only a power of the
unit `1+w`, which reduces to `1`.  Thus both exceptional residues vanish.
At the
generic point of the good special curve, `X,Y` are units; hence the central
quotient component also has residue one.  These are the six exceptional
plus one central components of `IV*`.

The coefficient three in (0.3) is equally important: it changes the
apparently non-invariant `{X,Y}` into the invariant `{X^3,Y}`.  The use of
the quotient charts is important because pullback to good reduction by
itself would only show that a possible boundary is killed after ramified
base change.  The three local calculations rule out that hidden boundary
on the resolution (away from the explicitly retained two-primary signs).

For background on minimal Weierstrass equations, Tate's algorithm and
Kodaira symbols, see the implementation-level description in
[Sage's elliptic local-data source](https://sources.debian.org/src/sagemath/10.10-3/src/sage/schemes/elliptic_curves/ell_local_data.py/)
and the elliptic-surface overview in
[Chao Li's notes](https://www.math.columbia.edu/~chaoli/docs/EllipticSurfaces.html).
The actual boundary conclusion here is obtained from the displayed local
equations, not delegated to those references.

## 4. Gate status

```text
ETA_7_I1_VERTICAL_BOUNDARY:        ZERO
ETA_IVSTAR_VERTICAL_BOUNDARY:      ZERO IN K1 TENSOR Z[1/2]
IVSTAR_COMPONENTS_CHECKED:         1 CENTRAL + 3x2 A2 EXCEPTIONAL
GENERIC_TAME_IMPLIES_VERTICAL:      NOT USED
ETA_I21_VERTICAL_BOUNDARY:          OPEN IN THIS AUDIT
TWO_PRIMARY_VERTICAL_REFINEMENT:    OPEN
GLOBAL_MOTIVIC_EXTENSION:           OPEN
ADELIC_HEIGHT:                      OPEN
SCHANUEL_PROVED:                    FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_eta_ivstar_i1_vertical_boundary.py
```

The checker verifies squarefreeness and nonzero roots of the seven-fiber
polynomial, the minimal infinity equation, the cubic good-reduction base
change, the exact exterior-symbol cancellation, the good special curve,
the three local identities and the `1+3*2=7` component count.
