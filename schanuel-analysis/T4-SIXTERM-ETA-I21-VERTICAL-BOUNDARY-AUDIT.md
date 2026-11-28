# T4 six-term eta at the I21 fiber: vertical-boundary audit

## 0. Verdict

For

```text
UV(U+V+c(t))=t^7,       c(t)=1-8t-3t^2,
eta=3{U,V}+7{t,U/V},
```

the fiber at `t=0` is a triangle of lines with an `A6` singularity at each
vertex.  Resolving the three local equations `xy=t^7` inserts six curves at
each vertex and gives the expected `I21` fiber.

The vertical tame symbols of `eta` are nontrivial.  On every one of the 21
components the residue is, up to the torsion sign `-1`, the seventh power of
an oriented component coordinate.  Consequently its image in the canonical
winding direction of the rational localization target has coefficient

`7`, not zero.  (Over residue field `Q`, the full `K'_1` can also contain
constant-field terms; no claim that the whole group is one-dimensional is
needed.)  Therefore `eta` itself does **not**
extend across `t=0`, even rationally.  A cycle supported only on the special
fiber cannot change this boundary.  Any repair must replace `eta` by a
different generic-fiber `K2` class with cancelling boundary; producing such
a class while retaining the cup identity with `{t}` remains open.

This is a local obstruction result, not a Schanuel proof.

## 1. The regular model

Put `W=U+V+c(t)`.  At `t=0` the cubic is

```text
U V W=0,                 W=U+V+1.
```

The three vertices and their unit values are

```text
U=V=0:  W= 1,
V=W=0:  U=-1,
W=U=0:  V=-1.
```

Near any vertex the remaining factor is a unit, so the completed local
equation is `xy=t^7` after absorbing that unit.  Its minimal resolution has
six exceptional curves with divisorial valuations

```text
(v(x),v(y),v(t))=(k,7-k,1),       1<=k<=6.
```

Together with the three strict transforms this gives `3+3*6=21` rational
curves in a cycle.  The reduced cycle Laplacian has Smith invariants

```text
1,...,1,21,
```

so the component group is `Phi_0 = Z/21Z` (equivalently the fiber root
lattice is `A20`).

## 2. Tame symbols on the three strict transforms

For a divisorial valuation `v`, use

```text
partial{f,g}=(-1)^(v(f)v(g)) f^v(g)/g^v(f).
```

On `C_U`, the relation gives `U=t^7/(VW)`, while `V,W` are units.  Hence

```text
partial_CU {U,V}       = V^-7,
partial_CU {t,U/V}     = -V^2 W,
partial_CU eta         = -(W/V)^7.                    (2.1)
```

Similarly,

```text
partial_CV eta         = -(U/W)^7,                    (2.2)
partial_CW eta         =  (V/U)^7.                    (2.3)
```

Each displayed ratio is an oriented coordinate on the smooth `G_m` part of
the corresponding component: its divisor is the difference of the two
adjacent nodes.

## 3. The eighteen exceptional components

At the `U-V` vertex write

```text
U=pi^k u,  V=pi^(7-k) v,  t=pi tau,  uv=tau^7.
```

A direct application of the tame formula to the two summands of `eta` gives

```text
partial_Ek eta
 = -u^(7-k) v^-k
 = -(u/tau^k)^7
 = -(U/t^k | Ek)^7,                  1<=k<=6.          (3.1)
```

At the other two vertices, using `U=-1` and `V=-1`, respectively, the same
calculation gives

```text
V-W chain:  partial_Ek eta = -(V/t^k | Ek)^7,          (3.2)
W-U chain:  partial_Ek eta = -(t^k/U | Ek)^7.          (3.3)
```

Thus (2.1)--(3.3) cover all 21 components.  Choosing the orientation of each
component coordinate consistently around the polygon, every restriction is
`+/- z_i^7`.  The sign is torsion after tensoring with `Q`; the exponent is
not.

## 4. Localization obstruction

For a split multiplicative `I_N` fiber there is a canonical rational winding
direction in the boundary target.  Restriction to an oriented smooth
component reads it as the exponent of the coordinate `z` on `G_m`.  This is
the explicit description used by Schappacher--Scholl in *The boundary of the
Eisenstein symbol*, Sections 1 and 3.  Their one-dimensional statement is
made over a finite residue field; here only its coordinate/winding quotient
is used.

Here the restriction is `z^7`, hence

```text
partial_0(eta)=+/- 7 Phi_1 != 0.                       (4.1)
```

The ambiguity is only the orientation sign.  More directly, the Gersten
criterion for the regular surface already fails because (2.1), for example,
is a nonconstant element of `Q(C_U)^*`, rather than `1`.  In particular:

1. being a seventh power does not make a tame symbol trivial;
2. no nonzero integer multiple of `eta` removes this rational boundary;
3. a class supported on the special fiber has zero generic restriction and
   cannot alter the localization boundary of the fixed generic class;
4. an additional generic-fiber symbol could cancel (4.1), but it must also
   have zero horizontal tame symbols and preserve the desired cup class.
   No such correction is asserted here.

The rational three-torsion section `(X,Y)=(0,0)` specializes to the node of
the Weierstrass cubic.  Its component is therefore the nonzero order-three
element of `Z/21`, namely `7` or `14` depending on orientation.  This is
compatible with, but logically distinct from, the winding coefficient in
(4.1).

## 5. Logarithmic admissibility is not compact extension

The nonzero boundary in (4.1) does not by itself violate admissibility.  After
shrinking around `t=0`, `eta` spreads to a higher Chow class on the smooth
punctured family.  The regulator construction for a family of higher Chow
cycles produces (after an integral multiple if necessary) an admissible
higher normal function on the punctured base.  In this interpretation,
`+/-7 Phi_1` is its nonzero singularity class and logarithmic growth datum;
it is not a claim that the normal function extends nonsingularly over zero.

Thus the statuses are different:

```text
admissible normal function on Delta*:       YES, by the algebraic regulator theorem
nonsingular extension over Delta:           NO, winding is nonzero
motivic class on the compact regular model: NO, vertical tame residue is nontrivial
```

This use of admissibility relies on the standard higher-cycle regulator
theorem (for example the formulation by Brosnan--Pearlstein--Schnell: a
higher Chow cycle in a smooth projective family determines, after a multiple,
an admissible higher normal function).  The checker verifies the algebraic
boundary, not the analytic theorem.

## 6. Level-three Eisenstein cancellation test

Let the three rational torsion sections be `O,P,-P`, meeting components
`0,7,14`.  The rational degree-zero divisor space on this subgroup splits
under inversion as

```text
even line:  (-2,1,1),
odd line:   ( 0,1,-1).
```

For `n=1`, the Schappacher--Scholl boundary is proportional to the `B3`
pairing with the component labels.  Directly,

```text
B3(0)=0,   B3(1/3)=1/27,   B3(2/3)=-1/27.
```

Therefore

```text
boundary(even line)=0,
boundary(odd line)=2/27 != 0.                               (6.1)
```

The elliptic dilogarithm part of `eta` is odd (`D_E(-P)=-D_E(P)`) and was
computed previously as a nonzero multiple of `D_E(P)`.  Hence within the
regulator-detected rational level-three Eisenstein sector, cancelling the
boundary necessarily cancels the odd normal-function component; the only
boundary-zero line is even.  It cannot preserve the already computed odd
normal function of `eta`.

The normalization check is explicit.  The raw `{U,V}` diamond divisor is

```text
(-3,6,-3)
 = (3/2)(-2,1,1) + (9/2)(0,1,-1).                         (6.2)
```

Its odd part therefore gives `9 D_E(P)`, and its `B3` pairing is `1/3`.
Multiplication by the coefficient `3` in `eta` gives odd coefficient `27/2`,
regulator `27 D_E(P)`, and normalized `B3` pairing `1`.  The explicit total
vertical winding computed in Sections 2--4 is instead `7`, because `eta`
also contains the decomposable correction `7{t,U/V}` and because the
Schappacher--Scholl Eisenstein symbol carries its own nonzero normalization
constant.  No equality between the numbers `1` and `7` is asserted; only
their nonvanishing and the injectivity on the one-dimensional odd line are
used.

This is exactly a no-go only inside the one-dimensional **odd level-three
Eisenstein sector**.  It does **not** prove that no motivically invisible
correction exists in a larger `K2` group: a decomposable correction, a
regulator-kernel class, a higher-level torsion sector, or a non-Eisenstein
class could in principle cancel the boundary while leaving the desired cup
class.  Nor has an algebraic equality excluding an even level-three
contribution to every possible cup representative been proved.  Those
possibilities remain open.

## 7. Consequence for the proof program

The earlier generic-fiber statement remains correct: `eta` has trivial
horizontal tame symbols and

```text
eta cup {t}=147{x,y,z}       over Z[1/2].
```

What fails is the stronger claim that this particular owner is integral
over the `t=0` degeneration.  Since the odd level-three Eisenstein line has
no kernel, the next viable search must use a decomposable, higher-level,
regulator-kernel, or non-Eisenstein generic `K2` class with boundary
`-7 Phi_1` and cup with `{t}` equal to zero.

```text
I21_REGULAR_MODEL:                  EXPLICIT
ALL_21_VERTICAL_TAME_SYMBOLS:       EXPLICIT
I21_COMPONENT_GROUP:                Z/21
ETA_I21_RATIONAL_BOUNDARY:          NONZERO, winding +/-7
ETA_EXTENSION_ACROSS_T0:            OBSTRUCTED
SPECIAL_FIBER_ONLY_CORRECTION:      IMPOSSIBLE
ADMISSIBLE_LOG_NORMAL_FUNCTION:     YES, with nonzero singularity
LEVEL3_ODD_BOUNDARY_KERNEL:         ZERO
LEVEL3_BOUNDARY_ZERO_LINE:          EVEN, loses detected odd regulator
EISENSTEIN/WINDING_NORMALIZATION:   NOT IDENTIFIED (nonvanishing only)
BOUNDARY-CANCELLING_GENERIC_OWNER:  OPEN
SCHANUEL_PROVED:                    FALSE
```

## 8. Reproducibility

Run

```text
python computations/check_t4_sixterm_eta_i21_vertical.py
```

The checker verifies the strict-component exponents, all three families of
exceptional-component formulas, the `I21` count, the Smith invariants and
determinant of the reduced cycle Laplacian, the nonzero winding, and the
order-three subgroup of the component group.  It also verifies the exact
`B3` values and the even/odd level-three boundary decomposition.
