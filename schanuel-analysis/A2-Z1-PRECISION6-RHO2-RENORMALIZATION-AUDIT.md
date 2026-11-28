# A=2, z=1: precision-six rho=2 renormalization audit

Date: 2026-11-27

## 0. Result

Put `R_6=F_2[q]/(q^6)` and retain the 133 states from the precision-five
closure.  At residue `rho=2` the general 133-state closure fails at the new
boundary layer: there are five external source states and 38 nonzero
coefficient entries of gap five.  Nevertheless every one of those five
sources has zero constant term.  Consequently the external layer vanishes
on the actual determinant orbit in `R_6`.

The resulting special-orbit identity is

```text
x_(14+4j)^(6) = q^j x_14^(6)  in R_6^133,  j>=0.       (0.1)
```

This proves that `H_22` is nonzero at relative degree five, repairing the
precision-five loss.  It does not prove all-order nonvanishing: fixed
precision six becomes blind from `H_26` onward.

## 1. Exact cutoff-five transition

The coefficient-aware bottom matching calculation at cutoff five has
candidate widths between 17 and 20.  Its nonzero entries are

```text
kind       gap  entries
internal    0      95
internal    1      40
internal    2      88
internal    3     109
internal    4     310
internal    5     114
external    5      38.
```

The 38 external entries use exactly five source states.  Direct normalized
determinants give constant coefficient zero for all five.  The certified
four-step support-age recurrence translates their zero-reduced-cost matching
graphs literally, so this zero constant coefficient persists at every later
phase.  As their transition gap is five, their complete contribution is zero
modulo `q^6`.

The transition record is identical in the birth phase and the first two
stable phases.  The cohort quadratic bound excludes later cohorts at gap at
most five; after the one-time birth correction the boundary data are
translation invariant.  Thus this is an all-order statement about the
actual orbit, not an inference from a long finite scan.

It is important that the unrestricted statement is false:

```text
ExpandedBoundaryClosure(5) on arbitrary 133-vectors       FALSE;
ExpandedBoundaryClosure(5) on the actual rho=2 orbit      TRUE.
```

## 2. Precision-six anchor and output

At `r=14`, the valuation histogram in degrees `0,...,5`, followed by zero,
is

```text
(0,2,60,21,12,3,35).
```

The cutoff-five transition and independent direct determinants agree in all
133 coordinates and give

```text
x_18^(6)=q x_14^(6),
x_22^(6)=q^2 x_14^(6).
```

The precision-six Hasse output functional has nine nonzero coordinates and
is four-step invariant.  Therefore

```text
ell_2 x_14^(6) = q^4,       (H_18)
ell_2 x_18^(6) = q^5,       (H_22)
ell_2 x_22^(6) = 0 mod q^6. (H_26)                    (2.1)
```

So the first return missed at precision five is now recovered exactly.

## 3. Renormalized orbit and its boundary

Define `y_j=q^(-j)x_(14+4j)` only as a filtered quotient where this division
is justified by the displayed valuation.  Equation (0.1) says

```text
y_j = x_14^(6) mod q^(6-j).
```

This is a shrinking-precision identity.  It is not a single vector identity
in a fixed truncated ring after division.  Indeed high-precision direct
determinants show that `y_0` and `y_1` first differ in degree five.  Thus the
stronger assertion that the renormalized vector is exactly stationary is
false already at the first lift.

Independent 64-digit determinants give the finite valuation table

```text
n       18  22  26  30  34  38  42  46
ord of normalized H_n
         4   5   6   7   8   9  10  11.
```

This is strong finite evidence for linear drift, but it is **not** promoted
to an all-order theorem.  A valid all-order proof now needs either a
variable-precision filtered transfer or a recurrence for the successive
leading forms.  Merely choosing any fixed precision will always lose the
orbit after finitely many returns.

## 4. Consequence for binary strictness

The audit advances `BinaryDoubleHasseStrictness` as follows:

```text
rho=2 H_22 relative coefficient q^5                    NONZERO;
rho=2 fixed-precision-six actual orbit                  PROVED;
rho=2 linear valuation drift                            FINITE EVIDENCE;
rho=2 all-order leading-form nonvanishing               OPEN;
BinaryDoubleHasseStrictness                             OPEN.
```

The next correct object is not simply precision seven.  It is the filtered
sequence

```text
q^(-j)x_(14+4j) mod q^L
```

for a fixed residual window `L`, together with all external states whose gap
is at most `j+L`.  One must prove that its leading output remains one.

## 5. Status

```text
precision-six rho=2 anchor/output                     CONSTRUCTED;
cutoff-five general 133-state closure                    FALSE;
five external source states                         IDENTIFIED;
external contribution to actual orbit mod q^6            ZERO;
actual-orbit x_(14+4j)=q^j x_14 mod q^6              PROVED;
H_22 normalized q^5 coefficient                     NONZERO;
fixed-precision route to all-order nonvanishing       REFUTED;
variable-precision leading-form recurrence               OPEN;
BinaryDoubleHasseStrictness                              OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Fast contract check:

```powershell
python computations/check_a2_z1_precision6_rho2_renormalization_audit.py
```

Independent exact reconstruction (roughly three minutes on the current
machine):

```powershell
python computations/check_a2_z1_precision6_rho2_renormalization_audit.py --recompute
```
