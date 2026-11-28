# T2 projective-difference Casoratian frontier

Date: 2026-11-26

## 1. Exact result

Let `L_B=K_BF_B` and

```text
mathcal L_B=[L_B;L_(B+2);L_(B+4);L_(B+6);L_(B+8)].
```

Fix a pair of ambient columns `I`.  Suppose the same projective chart is
legal on all five planes:

```text
m_(B+2j,I)=det(L_(B+2j)[:,I]) != 0,   j=0,...,4.     (1)
```

Normalize each plane by

```text
R_(B+2j,I)=L_(B+2j)[:,I]^(-1)L_(B+2j).
```

After permuting `I` to the first two columns, write `R=[I_2 A]`.  Then an
exact block row-difference elimination gives

```text
det mathcal L_B =
  prod_(j=0)^4 m_(B+2j,I)
  det [ Delta A_B
        Delta^2 A_B
        Delta^3 A_B
        Delta^4 A_B ],                               (2)
```

where `Delta A_B=A_(B+2)-A_B`.  The last matrix is `8 x 8`, with two rows
per difference order.  Equation (2) is an identity over `Q`, not a fitted
recurrence.

Thus the five-plane problem has an exact discrete-Wronskian form in every
common legal chart.

Current status:
`PROJECTIVE DIFFERENCE IDENTITY PROVED; EVENTUAL SIGN OPEN`.

## 2. Proof of the determinant identity

Left multiplication of each `L_(B+2j)` by its chart inverse changes the
stacked determinant by

```text
prod_j m_(B+2j,I)^(-1).
```

The normalized stack has block rows `[I_2 A_j]`.  Replace these five block
rows by

```text
R_0, Delta R_0, Delta^2 R_0, Delta^3 R_0, Delta^4 R_0.
```

This binomial block transformation is lower triangular with identity
diagonal, hence determinant one.  Every difference row has zero in the chart
columns.  Expansion through the top `I_2` block leaves exactly the `8 x 8`
difference determinant in (2).

## 3. Separation from the central consumer

For the convenient chart `I=(0,1)`, legality means the particular fixed
minor

```text
det(L_B[:,{0,1}]) != 0.                              (3)
```

Statement (3) implies `rank(L_BJ)=2`, but is stronger: rank two only requires
one of the six minors among the first four columns to be nonzero.  Therefore
`rank(L_B J)=2 is a separate statement`; it must not be inferred from the
Casoratian difference determinant, and (2) must not be advertised as an
unconditional proof while (3) remains open.

Conversely, even proving (3) for every `B` would establish only the five
chart factors in (2).  The `8 x 8` difference determinant is an independent
five-plane transversality gate.

This explicitly prevents the two outstanding nonvanishing problems from
being conflated.

## 4. Moving chart cover

Because every `L_B` has row rank two, at least one of its 45 Pluecker charts
is legal.  To use (2) uniformly one needs more:

```text
CommonFiveChartCover:
  for every B>=5, there is a pair I such that
  m_(B+2j,I) != 0 for all j=0,...,4.                 (4)
```

Exact finite computation finds that all 45 minors are nonzero for every
`5<=B<=18`, so every chart works on that window.  Their signs, however,
change repeatedly, including within a parity branch.  This is finite evidence
for legality, not a sign cone and not a proof of (4).

If (4) is proved, the 45 identities (2) form a finite projective chart cover.
One may then prove the difference determinant in whichever chart is legal,
without privileging the central fixed minor.

## 5. Finite asymptotic diagnostic

In the `(0,1)` chart, exact rational values at larger parameters suggest

```text
det[Delta A;Delta^2 A;Delta^3 A;Delta^4 A]
  asymptotic to c_parity B^(-25),                    (5)
```

with `c_even>0` and `c_odd<0`.  Selected exact values are:

| `B` | sign | `B^25 |D_B^diff|` |
|---:|:---:|---:|
| 33 | - | about 923 |
| 34 | + | about 292 |
| 41 | - | about 1104 |
| 42 | + | about 300 |
| 49 | - | about 1164 |
| 50 | + | about 282 |

The checker forms the underlying rationals exactly; decimals are display
only.  Earlier values can mimic power `24`, but the extended window turns
`B^24|D|` downward while the power-25 scaling is substantially flatter.
This correction is important: a decay exponent must not be selected from a
short pre-asymptotic window.

Equation (5) is `FINITE ASYMPTOTIC CANDIDATE ONLY`.  Neither convergence nor
the signs of limiting constants have been proved.

## 6. Exact next theorem

A sufficient asymptotic theorem in one chart is:

```text
ParityDifferenceWronskian:
  for epsilon in {0,1}, there are explicit c_epsilon != 0,
  N_epsilon, and eta>0 such that for B>=N_epsilon,

  D_B^diff = c_epsilon B^(-25) + R_B,
  |R_B| <= |c_epsilon| B^(-25-eta)/2.
```

It must be paired with eventual legality of the same chart, or with the
common chart cover (4).  The proof requires entrywise rational asymptotics
for the graph `A_B` through enough orders to survive four differences and
the determinant cancellations.  A leading approximation to `L_B` alone is
not enough: four differences annihilate its first low-order terms.

After the eventual range is proved, the existing exact modular certificates
can discharge the finite exceptions.  Until both parts exist,
`FundamentalCasoratianTransversality` remains open.

## 7. Evidence boundary

Proved algebraically:

```text
the chart-wise determinant identity (2);
the logical separation of chart factors and the difference determinant.
```

Checked exactly only on finite sets:

```text
all 45 chart minors nonzero for 5<=B<=18;
the difference identity on instantiated parameters;
the six large-B rational inequalities in section 5.
```

Not proved:

```text
CommonFiveChartCover for all B;
the B^-25 expansion or either limiting constant;
eventual parity signs;
det mathcal L_B != 0 for all B;
rank(L_BJ)=2 for all B.
```

## 8. Reproduction

Run

```text
python computations/check_t2_projective_difference_casoratian.py --deep
```
