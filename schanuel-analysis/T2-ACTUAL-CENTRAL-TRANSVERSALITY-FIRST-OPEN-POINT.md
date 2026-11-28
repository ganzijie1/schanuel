# T2 actual central transversality: first open point

Date: 2026-11-26

## 1. Verdict

Let `U_B` be a `10 x 4` frame for the actual pre-defect four-plane selected
by the top cap and all preceding regular transfers, and let

```text
tau_B = wedge^4 U_B.
```

Let `K_B` be the two actual compatibility covectors at the central defect.
The first nonvanishing condition in the typed exterior chain has the exact
small-matrix form

```text
D_B tau_B != 0  <=>  rank(K_B U_B)=2.                (1.1)
```

This equivalence is unconditional for every legal `B>=5`.  It reduces the
open question from a `45 x 210` exterior map to one `2 x 4` rank test on the
actual moving four-plane.

The present outcome is:

```text
exact reduction (1.1):             PROVED;
5<=B<=12 exact regression:         NONZERO;
rank-only implication:             STRICTLY REFUTED;
ACTUAL ALL-B STATEMENT: OPEN.                             (1.2)
```

Thus neither `D_B tau_B != 0` nor its negation is proved for all `B`.  The
finite regression is not extrapolation.  In particular, the all-parameter
ambient theorem `rank D_B=28`, the all-parameter top quotient-rank theorem,
and the all-parameter terminal four-bundle theorem do not by themselves
settle (1.1).

## 2. Exact exterior criterion

Write the completed defect map as

```text
D_B=(wedge^2 T_B) i_(k_(B,1)) i_(k_(B,0)):
       wedge^4 Q^10 -> wedge^2 Q^10,                 (2.1)
```

where `T_B` includes the mandatory recovery for even `B`.  In the odd branch
`T_B` has rank ten.  In the even recovered branch it has rank eight, while

```text
ker T_B intersect ker K_B = 0                       (2.2)
```

because the stacked matrix `[K_B;T_B]` has rank ten.  Hence in both branches
`T_B` is injective on the compatibility space `ker K_B`.  For a decomposable four-vector
`tau(U)=u_1 wedge ... wedge u_4`, the standard contraction identity says

```text
i_(k_1)i_(k_0) tau(U)=0
 <=> k_0|U and k_1|U are linearly dependent
 <=> rank(KU)<2.                                    (2.3)
```

The contracted two-vector lies in `wedge^2 ker K_B`; the injectivity above
therefore shows that `wedge^2 T_B` cannot kill it.  Thus (2.3) proves (1.1).
This argument uses no
choice of Pluecker chart and no numerical sampling.

The checker independently constructs all 210 input four-minors, applies the
two contractions, applies the exact completed outgoing compound, and checks
that the resulting 45-vector is projectively equal to the Pluecker vector
of the actual post-defect two-plane.  This verifies that (1.1) is attached
to the same object as the Q-initial chain, rather than to an abstract local
surrogate.

## 3. What the existing all-parameter theorems prove

The following are genuinely uniform facts:

```text
rank D_B=28 for every B>=5;
rank(QG_2|S_top(B))=2 for every B>=4;
the local terminal C_1 wedge C_3 sector has rank four in both parities;
all regular maps before the defect are invertible.                  (3.1)
```

They imply that the top state stays a four-plane and that the defect has a
large nonzero ambient image.  They do not locate the specified line
`Q tau_B` relative to `ker D_B`.  In concrete terms, quotient rank two does
not determine the vertical two-plane in `ker Q`, while (1.1) is exactly a
pairing of that vertical plane with the two defect covectors.

## 4. LOGICAL NON-IMPLICATION

The checker uses the actual `B=5` compatibility covectors, quotient rows and
completed outgoing map.  Inside the eight-dimensional space `ker K_5` it
chooses a four-plane `U_alt` on which the same quotient has rank two.  Then

```text
dim U_alt=4,
rank(QG_3 U_alt)=2,
K_5 U_alt=0,
D_5 wedge^4 U_alt=0.                                (4.1)
```

Thus even with the actual local defect and the same quotient-rank property,
the selected exterior line can be killed.  This is a strict counterexample
to the inference

```text
ambient defect rank + top quotient rank => actual-line nonvanishing. (4.2)
```

It is not a counterexample to the actual top-cap orbit: `U_alt` is purposely
an alternative four-plane.  Its role is to prove that no combination of the
rank statements in (3.1), without an orbit-specific input, can close the
open point.

## 5. Finite exact regression and boundary

For every `5<=B<=12`, exact rational computation gives

```text
rank(K_B U_B)=2
```

and the exterior image agrees projectively with the actual outgoing
two-plane.  Earlier Q-initial computations cover a wider finite interval,
but no bounded interval proves the all-parameter assertion.

The missing provider is now precise.  One needs one of:

1. an all-parameter factorization or positive certificate for a nonzero
   `2 x 2` minor of `K_B U_B` after choosing a justified vertical frame;
2. a closed parity recurrence/Ore system for the actual vertical Pluecker
   state, with a controlled singular set and nonzero initial data;
3. a proper invariant cone or sign-regular structure that contains the
   actual top-cap orbit and is transverse to `ker K_B` at the defect.

Existing odd/even bordered determinants concern the local map on its full
source frame, not the moving top-cap line.  Existing finite recurrence
exclusions also show that a low-order scalar fit is not presently available.
Accordingly the correct status is OPEN, not proved by ambient rank and not
refuted by any known legal parameter.

## 6. Checker

Run

```text
python computations/t2_actual_central_transversality_open_point.py
```

The script keeps only `10 x 4`, `2 x 10`, `45 x 45`, and `45 x 210`
objects, processes one `B` at a time, and never constructs the growing
global matrix.  Its finite loop is explicitly labelled regression-only.
