# Audit of the even-coupling to frequency-grid Koszul map

Status: the one-chart coupling differential and the abstract frequency-grid
Koszul signs are exact.  No cited note constructs the chain map between
them.  In particular, the rectangle Koszul lift of Note 90 is a different
Koszul factor and does not close this gap.

## 1. Two Koszul complexes must not be conflated

There are two independent complete intersections in the current model.

1. The amplitude rectangle of Note 90 is

```text
(x^(L+1),y^(L+1)) subset K[x,y].                         (1.1)
```

Its exterior generators are `e_x,e_y`, and Note 90 proves that the cone
gauge derivation lifts to this Koszul resolution.

2. The frequency grid of Notes 86, 87, 91, and 999 is

```text
(P_u,P_v)=(P(u),P(v)) subset K[u,v],
P(X)=product_(m=0)^(B-1)(X-m).                           (1.2)
```

Its exterior generators will be denoted `gamma_u,gamma_v`.

These factors may eventually be tensored, but an explicit chain map on
(1.1) says nothing by itself about the incidence map on (1.2).  Note 94,
Section 2 cites Note 90 for the rectangle lift and then discusses the finite
Weyl--Appell frequency module.  It does not write the frequency-grid Koszul
resolution or its map to the actual coupling columns.

## 2. The exact frequency-grid signs

Fix the order `(gamma_u,gamma_v)` and orient
`omega=gamma_u wedge gamma_v`.  The standard complex is

```text
0 -> S omega --d_2--> S gamma_u direct_sum S gamma_v
  --d_1--> S,

d_1(a gamma_u+b gamma_v)=P_u a+P_v b,
d_2(c omega)=-P_v c gamma_u+P_u c gamma_v.       (2.1)
```

Then `d_1d_2=0` literally.  This is the sign convention of Note 999 and
equation (1.2) of Note 91.

Let `tau` exchange `u` and `v`.  If

```text
tau(gamma_u)=gamma_v,       tau(gamma_v)=gamma_u,          (2.2)
```

then equivariance of (2.1) forces

```text
tau(omega)=-omega.                                         (2.3)
```

Thus chart reflection has no extra sign in degree one and has the exterior
minus sign in degree two.  A different convention is possible only by
simultaneously changing an entire generator; it cannot change one path of
the square independently.

The appeal in Note 1005 to Notes 196--197 is not needed to prove (2.1)--(2.3)
and does not construct the present map: those notes concern a later A3
staircase-hole complex in different variables.  They support the general
exterior-sign convention, not the identification of the current frequency
generators with Hermite coupling columns.

## 3. What Note 86 actually identifies

For a spectral row polynomial `F`, Note 86 gives

```text
F=P_u A+P_v C.                                             (3.1)
```

Its chart interpretation is

```text
P_u A : upper-chart component,
P_v C : lower-chart component.                            (3.2)
```

Below total frequency degree `2B`, the two summands do not intersect.  At
and above degree `2B`, their first abstract ambiguity is exactly

```text
(A,C) -> (A-P_v H, C+P_u H),                              (3.3)
```

which is the image of (2.1), up to replacing `omega` by `-omega`.

This proves the polynomial frequency-grid incidence and its sign.  It does
not identify `A,C,H`, for the actual layer-coupling row columns, as compatible
families for every amplitude pair `(e,d)`.  In particular, Note 86 proves the
second-block decomposition precisely where the term `H` is absent.  It
cannot by itself supply the first nonzero map (3.3).

## 4. The exact one-chart coupling differential

On the lower chart write

```text
A_h^-=P_v^h T_h^-,
C_h^-=P_v^h(T_(h+1)^-+z_- T_h^-).                        (4.1)
```

The Weyl identity gives the strict row-valued equality proved in Note 1006:

```text
A_(h+1)^-
 =P_v C_h^--{z_- P_v+(h+1)P_v'}A_h^-.                    (4.2)
```

Reflection gives, in the upper chart coordinates,

```text
A_(h+1)^+
 =P_u C_h^+-{z_+ P_u+(h+1)P_u'}A_h^+.                    (4.3)
```

Equations (4.2)--(4.3), including all coefficient shifts through the star
action of Note 1006, are actual Hermite-row identities.  Modulo the adjacent
baseline strands they imply only

```text
P_v [C_h^-]=0,       P_u [C_h^+]=0.                       (4.4)
```

This is the precise proved meaning of the lower and upper coupling torsion.
For even `h`, it shows why the coupling need not be a new minimal class.  It
does not show that the column itself may be deleted from the presentation.

## 5. Why the standard Koszul block cannot simply be attached

The chart assignment (3.2) suggests

```text
gamma_u -> an upper-chart column,
gamma_v -> a lower-chart column.                           (5.1)
```

If one sends these generators directly to `C_h^+,C_h^-`, the degree-two
Koszul boundary maps to

```text
-P_v C_h^+ + P_u C_h^-.                                  (5.2)
```

But the available identities (4.2)--(4.3) control the opposite pair of
products,

```text
P_u C_h^+,       P_v C_h^-.                               (5.3)
```

No equation in Notes 86, 88, 90, 94, 1005, or 1006 identifies (5.2) with
zero or with a stated baseline boundary.

Swapping the assignment in (5.1) does not solve the problem.  It would make
the two products individually reducible by (4.2)--(4.3), but it contradicts
the upper/lower identification in (3.2), and the two resulting baseline
corrections are reflected columns rather than equal columns.  Their
difference is not zero without an additional overlap map.

Therefore (2.1) is the necessary associated-graded incidence block, but it
is not yet an actual differential on the displayed Hermite generators.

## 6. The missing chain-level datum

There are two equivalent ways to close the gap.

### Quotient-data construction

For every actual coupling relation, compute its spectral polynomials
`F_(e,d)` from Note 86 and perform compatible division (3.1).  One must
show that the resulting upper/lower quotient families are the images of
fixed generator columns and that their ambiguity is exactly (3.3), with a
single `H` compatible across all `(e,d)` and with the Hermite inverse
transform.

### Filtered perturbation construction

Construct actual degree-one columns `Gamma_u,Gamma_v`, obtained from the
coupling columns by triangular baseline and lower-layer corrections, and a
degree-two overlap generator `Omega`, such that

```text
D_2(Omega)=-P_v Gamma_u+P_u Gamma_v
             + lower filtration corrections,
kappa D_2(Omega)=0,                                      (6.1)
gr(D_2)=(-P_v,P_u)^t.                                    (6.2)
```

The correction terms must be written explicitly enough to verify the two
chart reflection rule (2.3) and the shifted identities (4.2)--(4.3).  This
is the differential whose existence is suggested by the `L=4,T=44`
calculation: all coupling columns span, while the odd-only choice loses
sixteen directions.

## 7. Scope of Notes 88, 90, and 94

- Note 88 is rigorous for the second block, where frequency degree is below
  `2B` and the grid intersection generator does not yet occur.  It therefore
  supplies no formula for (6.1).
- Note 90 rigorously lifts the cone transition to the amplitude rectangle
  Koszul complex (1.1).  It neither defines `gamma_u,gamma_v,omega` nor maps
  them to coupling rows.
- Note 94 asserts a tensor-product chain automorphism and then concludes that
  even tails are boundaries.  Its proof does not contain either construction
  in Section 6.  Consequently its use of even-tail exactness is stronger than
  the displayed chain maps justify.

There is also a dependency loop.  The higher-tail transition statement in
Note 89 appeals to the full chain map of Note 94; Note 94 obtains its Hilbert
law from the odd/even Veronese tail series; and the missing identification
(6.1) is precisely what is required to transport that parity statement to
the actual Hermite coupling columns.  The abstract model is consistent, but
it is not an independent construction of the actual map.

## 8. Audit conclusion

What is proved is:

```text
one-chart shifted coupling identities (4.2)--(4.3),
frequency-grid Koszul complex and signs (2.1)--(2.3),
second-block chart splitting before their intersection.
```

What is not proved is the middle arrow identifying the lower/upper even
coupling torsion classes with the two degree-one frequency-grid generators
and producing the actual degree-two overlap boundary.  Until (6.1) is
constructed, the standard Koszul matrix is a correct model differential,
not yet a verified differential for the concrete Hermite columns.
