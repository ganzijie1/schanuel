# T2 five-packet fundamental-gauge Casoratian

Date: 2026-11-26

## 1. Result

The ambient zero-curvature connection is globally gauge-trivial.  There is
an explicit invertible fundamental matrix `F_B` such that, for every legal
integer parameter,

```text
C_B=F_(B+2) F_B^(-1).                              (1)
```

Consequently the five-packet observability determinant is equivalent to a
connection-free five-point block Casoratian.  Put

```text
L_B=K_B F_B,
mathcal L_B=[L_B; L_(B+2); L_(B+4); L_(B+6); L_(B+8)].   (2)
```

Then exactly

```text
O_B^(5)=mathcal L_B F_B^(-1),
det O_B^(5)=det(mathcal L_B)/det(F_B).               (3)
```

The actual cap-generated state simplifies further.  If
`J=[I_4;0]`, then

```text
U_B=F_B J,
X_B=O_B^(5)U_B=mathcal L_B J.                       (4)
```

Thus both remaining questions are now expressed in one fixed coordinate
system: observability is `det mathcal L_B != 0`, and central nonvanishing is
`rank(L_B J)=2`.

This is an all-parameter symbolic reduction, not an all-parameter proof of
either nonvanishing statement.

Current status:
`FUNDAMENTAL-GAUGE REDUCTION PROVED; CASORATIAN NONZERO OPEN`.

## 2. Construction and proof

Write the top graph as

```text
N_B=[I_4;G_B]
```

and introduce the determinant-one shear

```text
E_B=[I_4 0; G_B I_6],       E_B J=N_B.              (5)
```

Let `d=floor((B+1)/2)` be the defect color, and let `R(c,e)` be the proved
invertible regular ambient step.  Define

```text
F_B=R(d-1,e_(d-1)) ... R(2,e_2) E_B,
e_c=2(B-c+1).                                        (6)
```

Equation (6) immediately gives `F_BJ=U_B`, the predefect cap frame.
Moreover

```text
det F_B=prod_(c=2)^(d-1) rho(e_c),                  (7)
```

where

```text
rho(e)=
 e^3(2e-1)^2(e^2-e+1)(2e^2-2e+1)
 (3e^2-3e+2)(6e^2-6e+1)
 -------------------------------------------------- .
 (e-2)^3(2e-3)^2(e^2-3e+3)(2e^2-6e+5)
 (3e^2-9e+8)(6e^2-18e+13)
```

Every factor is positive on the regular range, so `F_B` is invertible.

The definition of `C_B` starts with

```text
H_B=E_(B+2)E_B^(-1)
```

and conjugates it through each common regular square, then left-multiplies
the one extra regular layer of the `B+2` chain.  Induction through those
squares gives exactly (1).  No numerical interpolation is involved.

Telescoping (1) gives

```text
C_(B+2j-2)...C_B=F_(B+2j)F_B^(-1).
```

Multiplication by `K_(B+2j)` proves every block row of (3); (4) then follows
from `U_B=F_BJ`.

## 3. What the reduction removes

The earlier observability matrix mixed three sources of complexity:

```text
moving defect covectors K_B,
the top cap,
and all intervening ambient connections C_B.
```

Equations (2)--(4) absorb the last two into one moving frame.  There is no
long product left in the five-point determinant: it is simply the direct-sum
test for the five row planes `row(L_B),...,row(L_(B+8))` in one fixed
ten-dimensional space.

This also shows why proving only invertibility of every `C_B` was
insufficient.  Invertible transport preserves each plane's dimension but
does not prove that five different transported planes are transverse.

## 4. Block-LU attempt and strict sign no-go

A natural candidate was a fixed leading block chart.  Define

```text
Delta_(B,h)=det(mathcal L_B[0:2h,0:2h]),  h=1,...,5.
```

Exact arithmetic gives the following sign vectors:

```text
B=5:  (+,+,-,-,+)       B=6:  (+,-,+,-,+)
B=7:  (-,-,-,+,-)       B=8:  (-,-,+,+,+)
B=9:  (+,-,+,-,-)       B=10: (+,-,+,-,+).
```

All displayed pivots are nonzero, so this chart does yield a finite block LU
on the checked window.  But the sign vector changes within each parity:
`B=5,7,9` disagree, as do `B=6,8`.  Therefore the candidate that one
parameter-independent diagonal reorientation per parity makes all five
successive `2 x 2` Schur pivots positive is false.  This is a strict exact
counterexample, not evidence about eventual signs.

The failure does not refute a sign-indefinite symbolic LU, a moving chart, or
a five-plane transversality identity.  It rules out only the simplest fixed
signed block-LU cone.

## 5. Correct all-parameter theorem after gauge reduction

The precise target can now be stated without ambient connections:

```text
FundamentalCasoratianTransversality:
  for every integer B>=5,
  row(L_B) direct-sum ... direct-sum row(L_(B+8)) = Q^10.
```

Equivalent proof formats are:

```text
1. a symbolic, possibly sign-indefinite block LU of mathcal L_B;
2. an exterior identity showing
   wedge^2 L_B wedge ... wedge wedge^2 L_(B+8) != 0;
3. a recurrence for the row planes with a nonzero matrix Casoratian;
4. a finite projective-chart cover whose domains cover every integer B.
```

The existing fixed-quotient and all-order Sylvester results suggest that a
single rational moving splitting is unavailable.  Accordingly, a valid
proof may require a parity-dependent asymptotic chart plus finitely many
initial cases.  The finite signs above cannot be used to select that chart
without a separate eventual estimate.

Even after this target is proved, (4) shows that the actual central consumer
still needs the independent theorem `rank(L_BJ)=2` for every `B`.

## 6. Evidence boundary

Proved for all legal parameters by symbolic construction:

```text
C_B=F_(B+2)F_B^(-1);
det F_B is the positive product (7);
O_B^(5)=mathcal L_BF_B^(-1);
U_B=F_BJ and X_B=mathcal L_BJ.
```

Checked exactly only for `B=5,...,10`:

```text
the displayed leading-block charts and sign vectors;
the instantiated matrix identities used as regression tests;
rank(L_BJ)=2.
```

Not proved:

```text
det mathcal L_B != 0 for all B;
eventual legality of the displayed leading chart;
any fixed or moving invariant cone;
rank(L_BJ)=2 for all B.
```

## 7. Reproduction

Run

```text
python computations/check_t2_fundamental_gauge_casoratian.py --deep
```
