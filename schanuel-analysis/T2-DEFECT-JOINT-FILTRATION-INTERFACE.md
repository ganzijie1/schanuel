# T2 central defect and recovery filtration interface

Date: 2026-11-26

## 1. Scope

This audit inserts the actual central defect into the seven-layer regular-bulk
filtration from `T2-FIXED-F-JOINT-EXTENSION-AUDIT.md`.  It constructs two
exact representative local maps:

```text
B=5: odd 4 -> 2 defect,
B=6: even 4 -> 2 defect followed by the mandatory 8 -> 10 recovery.       (1.1)
```

The results are exact for these local interfaces.  They are not interpolated
to arbitrary odd/even `B`, and no global product or all-`B` endpoint claim is
made.

## 2. Exterior local map

Let `K_B` be the two compatibility covectors of the completed deficient
relation and let `T_B` be its completed outgoing solve.  On a pre-defect
four-plane, compatibility and propagation are represented linearly by

```text
D_B=(wedge^2 T_B) i_(K_B,2) i_(K_B,1):
    wedge^4 Q^10 -> wedge^2 Q^10.                    (2.1)
```

For even `B`, replace `T_B` in (2.1) by

```text
R_B projection_8 T_B,                                (2.2)
```

where `R_B` is the literal `8x10` recovery interface written as a `10x8`
map.  Formula (2.1) uses the actual source and target mode frames and the
correct colour gauge on each side.  It is independent of a chosen basis of
the incoming four-plane.

Both maps have shape `45x210`.  Contraction by two independent covectors has
image in `wedge^2 ker K_B`, whose dimension is 28.  Exact modular elimination
at prime `1000003` gives rank 28 in both branches, attaining this structural
upper bound.  Hence the rational local-map rank is exactly 28.

## 3. Seven-layer output interface

The output layers have dimensions

```text
4, 9, 9, 13, 5, 4, 1.                               (3.1)
```

For both representative branches, the row rank of the projection of `D_B`
to each layer equals the full number in (3.1).  Thus the defect/recovery is
not triangularly confined to the terminal four-bundle or its first harmonic
colour extension: every layer is activated locally.

In particular, the terminal sector

```text
U=C_1 wedge C_3                                      (3.2)
```

has exact rank four in both branches.  The central interface therefore does
not annihilate the terminal bundle.  It also does not select a smaller line
or plane inside `U` at these representatives.

The checker records certified nonzero source-sector support for each layer.
Those support lists are finite-field nonzero certificates: every reported
sector is genuinely active over `Q`; sectors not reported are not asserted
to vanish identically for an all-parameter parity family.

## 4. Orientation and denominators

Fix the lexicographic exterior bases and choose the first independent four
source columns of the terminal `4x210` block.  The resulting representative
data are

```text
B=5 odd:
  pivot columns       (23,24,25,26),
  pivot sign          +,
  common denominator  3^12 5^3 7 11^2 31 41 647;

B=6 even recovered:
  pivot columns       (3,4,5,23),
  pivot sign          -,
  common denominator  2^4 3^15 5 11 13^2 17 23 31 41 43 2591.           (4.1)
```

The pivot columns differ, so the signs in (4.1) are canonical coordinate
records for the two maps, not a parity-uniform orientation theorem.  The
denominators are likewise heights in the fixed quotient/flag frame.  They
are not minimum lattice denominators and cannot be identified with a BIR
consumer without a separate integral optimization and endpoint comparison.

The useful strict conclusions are narrower:

1. both branches activate `U` with full rank;
2. recovery introduces genuine 2-primary coordinate denominator content at
   the displayed representative;
3. neither branch respects a proper initial segment of the seven-layer
   filtration.

## 5. Gate consequence

The regular bulk has an orientation-preserving four-dimensional associated
graded terminal bundle and harmonic colour leakage.  The central map does
not kill that bundle, but it mixes all seven layers at once.  Therefore a
global proof must match the complete 28-dimensional defect image to the
regular filtration, or construct a parity-dependent adapted defect frame.
Regular-bulk orientation alone does not cross the central interface.

No all-`B` sign, reciprocal-height, nonlinear-Riccati, or endpoint
transversality result follows from the two local representatives.  Gates E
and H remain open.

## 6. Checker

Run

```text
python computations/t2_defect_joint_filtration.py
```

The checker constructs the exact rational factors (2.1)--(2.2), uses a
low-memory exact modular image for the large maps, computes the rational
terminal blocks and denominators, and reports `all_B_claimed=False`.

