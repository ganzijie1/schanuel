# T2 B=6--8 central-defect stabilization samples

Date: 2026-11-27

## 1. Verdict

Exact low-memory scans of all 28 kernel-column pairs produce a primitive
same-`B` second Pluecker direction for each of `B=6,7,8`.  Each selected
direction has an actual full-defect preimage, survives the mandatory even-B
changing-mode recovery, has positive actual weighted Gram, and admits the
same coefficient `-1` shear used to absorb the T4 labels at `B=5`.

The samples do not yield a uniform all-`B` formula.  The literal `B=5`
kernel pair `(0,1)` already loses primitivity at `B=6`, where the joint
maximal-minor gcd is 2.  It happens to be primitive at `B=7` and fails again
at `B=8` with gcd 13.  The selected pairs, primitive normalization factors,
source denominators, and literal bottom contents also vary.

```text
B6_COMPLETE_CENTRAL_DEFECT: PASS
B6_SECOND_DIRECTION_PAIR: (0,7)
B6_POST_DEFECT_CHANGING_MODE_STEPS: 1
B6_PRIMITIVE_TARGET_SMITH: (1,1)
B6_SHEARED_SOURCE_DENOMINATOR: 1
B6_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE
B6_LITERAL_BOTTOM_RETURN_SMITH: (1,54)
B6_T4_RELATIVE_COMPARISON_SMITH: (1,18)
B6_LABEL_SHEAR: CONSTRUCTED
B7_COMPLETE_CENTRAL_DEFECT: PASS
B7_SECOND_DIRECTION_PAIR: (2,3)
B7_POST_DEFECT_CHANGING_MODE_STEPS: 0
B7_PRIMITIVE_TARGET_SMITH: (1,1)
B7_SHEARED_SOURCE_DENOMINATOR: 1
B7_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE
B7_LITERAL_BOTTOM_RETURN_SMITH: (1,96)
B7_T4_RELATIVE_COMPARISON_SMITH: (1,32)
B7_LABEL_SHEAR: CONSTRUCTED
B8_COMPLETE_CENTRAL_DEFECT: PASS
B8_SECOND_DIRECTION_PAIR: (1,7)
B8_POST_DEFECT_CHANGING_MODE_STEPS: 1
B8_PRIMITIVE_TARGET_SMITH: (1,1)
B8_SHEARED_SOURCE_DENOMINATOR: 197
B8_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE
B8_LITERAL_BOTTOM_RETURN_SMITH: (1,96)
B8_T4_RELATIVE_COMPARISON_SMITH: (1,32)
B8_LABEL_SHEAR: CONSTRUCTED
FIXED_PAIR_0_1_UNIFORM_PRIMITIVITY: FALSE
FIRST_NAIVE_STABILIZATION_FAILURE: B6_FIXED_PAIR_MINOR_GCD_2
SAMPLE_UNIFORM_RATIONAL_OR_POLYNOMIAL_PATTERN: NOT_ESTABLISHED
ALL_B_STABILIZATION: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

## 2. Construction tested at each sample

For each `B`, let `K_B` be the actual two-row compatibility matrix and
`O_B` the completed central outgoing map from
`missing_coordinate_constraints(B)`.  If `N_B` is the canonical 10-by-8
basis of `ker K_B`, choose two columns `i,j` and form the full-defect source

```text
sigma_(B;i,j)
 = R_B e_0 wedge R_B e_1 wedge N_B e_i wedge N_B e_j, (2.1)
```

where `K_B R_B=I_2`.  The actual full-defect map sends (2.1) to a Pluecker
vector `q_raw`.

For odd `B`, this vector is already in the 10-dimensional bottom incoming
space.  For even `B`, the immediate defect output has dimension eight and
the checker applies the actual `recovery_map(B,color):Q^8->Q^10` before
testing any target property.  Thus the even samples include one genuine
changing-mode propagation step; it is not replaced by the completed
10-coordinate formal output.

Let `p_B^prim` be the primitive actual orbit line obtained from
`actual_integral_frame(B)`, and normalize `q_raw` to `q_B^prim`.  Every one
of the 28 pairs is tested for:

1. rank two of `[p_B^prim,q_B^prim]`;
2. gcd one of its 2-by-2 minors;
3. the literal bottom-return content;
4. integrality of the coefficient `-1` T4 shear after an optimal second
   return row.

The declared pair minimizes the literal bottom content among candidates
satisfying all four conditions, then uses source denominator and column
order as deterministic tie breakers.

## 3. Exact sample table

Write

```text
P_B=[p_B^prim,q_B^prim],
P_B^~=P_B [1 -1;0 1]
     =[p_B^prim,q_B^prim-p_B^prim].                   (3.1)
```

The exhaustive results are:

| `B` | selected kernel pair | recovery steps | normalization of `q_raw` | `den(tau_B^prim)` | `den(sigma_B^q)` | `den(sigma_B^q-tau_B^prim)` | literal return |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | `(0,7)` | 1 | `25128991993577472` | 1 | 1 | 1 | `(1,54)` |
| 7 | `(2,3)` | 0 | `11277462676480` | 1 | 1 | 1 | `(1,96)` |
| 8 | `(1,7)` | 1 | `114533730805279500000000` | 1 | 197 | 197 | `(1,96)` |

Here `tau_B^prim` is constructed from the actual pre-defect four-plane and
normalized so that the full composite defect/recovery map sends it to
`p_B^prim`.  The source denominators are exact entrywise denominators for
the displayed explicit preimages.  As in the B=5 audit, they are controlled
upper bounds for these actual witnesses, not global minima over every
possible affine-kernel preimage.

For every selected pair,

```text
SNF(P_B)=SNF(P_B^~)=(1,1).                            (3.2)
```

At `B=6`, (3.2) is verified only after the real `8->10` recovery.  This is
the first evidence that the second direction can cross a nontrivial
post-defect changing-mode map.

## 4. Actual weighted Gram

Let `c_B` be the final local color: the defect color for odd `B`, and the
recovered color for even `B`.  The checker builds the same actual coordinate
map used in the B=5 metric audit,

```text
C_B = targetFrame(mode=4)^(-1) diagonalGauge(c_B),
G_B^~=(compound_2(C_B) P_B^~)^T(compound_2(C_B) P_B^~). (4.1)
```

No positivity inference is made solely from the standard Gram.  Direct exact
calculation gives a positive first principal minor and positive determinant
for all three samples.  Numerator/denominator bit lengths of the determinant
are recorded by the checker as a compact exact regression fingerprint:

| `B` | numerator bits | denominator bits |
|---:|---:|---:|
| 6 | 602 | 28 |
| 7 | 622 | 31 |
| 8 | 840 | 31 |

The matrices are rational and exact; no floating-point sign test is used.

## 5. Literal bottom return and optimal Smith cost

The literal bottom covectors at each `B` define the primitive ambient row
`beta_B`.  Its restriction

```text
b_B=beta_B P_B
```

has content

```text
content(b_6)=54,
content(b_7)=96,
content(b_8)=96.                                     (5.1)
```

Every integral second ambient row gives determinant divisible by this
content.  Conversely, `P_B` is primitive, so a Bezout second target row lifts
to an integral ambient row and attains the bound.  Therefore the optimal
literal return Smith forms are exactly

```text
B=6: (1,54),            54=2*3^3;
B=7: (1,96),
B=8: (1,96),            96=2^5*3.                   (5.2)
```

The checker chooses the Bezout representative modulo the first row so that,
after the shear (3.1), both rows lie in the row lattice of

```text
C_(3,6)=[1 3;1 6].                                   (5.3)
```

Consequently the fixed-sample label dictionaries

```text
E_0 -> tau_B^prim,
E_1 -> sigma_B^q-tau_B^prim                          (5.4)
```

give integral commuting diagrams.  Their relative comparison Smith forms
are

```text
B=6: (1,18),
B=7: (1,32),
B=8: (1,32),                                  (5.5)
```

because `54=3*18` and `96=3*32`.  These are factorizations of the literal
return owners, not additional charges.  The literal `beta_B` row is never
replaced by a saturated row.

## 6. First failed uniform rule

The B=5 construction used kernel columns `(0,1)`.  Reusing that same pair
gives the following gcds of the joint 2-by-2 minors:

```text
B=6: 2,
B=7: 1,
B=8: 13.                                             (6.1)
```

Thus the fixed-pair rule fails first at `B=6`, before metric or bottom-return
considerations.  The failure is an exact index-two nonprimitivity, not a
numerical rank loss: the pair still has rational rank two.

The successful selected pairs `(0,7),(2,3),(1,7)`, the normalization factors
in the table, and the new denominator 197 at `B=8` show that the current data
do not support a constant-column, constant-denominator, or already identified
low-degree polynomial formula.  Three samples cannot rule out a more subtle
rational or periodic rule, so no no-go theorem against all uniform formulas
is claimed.

The next all-parameter obligation is to construct a canonical pair-selection
rule and prove uniform height bounds, primitive minors, recovery survival,
weighted positivity, and literal return content.  This report supplies only
the exact `B=6,7,8` sample certificates.

## 7. Reproduction

Run:

```powershell
python computations/check_t2_b6_b8_central_defect_stabilization_samples.py
```

The checker holds only small matrices and scans one candidate at a time.  It
does not build a growing totalization or retain all candidate Grams.

