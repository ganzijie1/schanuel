# Common--Roy `q=2` typed mixed-corner closure

Date: 2026-11-26

## 1. Verdict

After the fixed-owner indexed frame no-go, a lowering- and window-compatible
mixed-mode corner does exist if the relation owner is explicitly changed.
Five new target coordinates close under one common nilpotent lowering, are
homogeneous for the source/target window levels, and make the combined
two-mode Gram positive definite.

This is a finite typed rank supplier, not a uniform weighted near-isometry:
the corner changes four of the ten fixed owner directions, with nonzero Smith
factors `(1,1,2,2)`.  Those losses must be saturated and paid on the same
endpoint before the construction can contribute to G1.

## 2. Exact corner

Use the common twelve-coordinate order and the common source lowering `T` of
the indexed stabilized mode maps.  Define five rows in each mode by

```text
D_0=(e_0, e_4, e_8, e_3, e_7),
D_1=(e_1, 2e_5, 0,   0,   0).
```

Give the target rows levels `(0,1,2,1,2)` and define `L` by

```text
L_(0,1)=-1,  L_(1,2)=-4,  L_(3,4)=-2,
```

with all other entries zero.  Direct integer multiplication proves

```text
D_0 T=L D_0,       D_1 T=L D_1,       L^3=0.          (2.1)
```

Every nonzero entry in both modes is supported in its declared source level.
Thus (2.1) is
a genuine common typed lowering closure, not a metric-only appendage.

The first chain is genuinely mixed:

```text
(e_0,e_1) -> (e_4,2e_5) -> (e_8,0),
```

while the second is the mode-zero chain

```text
(e_3,0) -> (e_7,0).
```

The coefficient `2` compensates the unequal mode lowering coefficients: it
makes both first successors use the same target coefficient `-1`.

## 3. Rank and integral data

Append `D_m` to the stabilized mode map `C_m`.  Exact ranks are

```text
rank([C_0;D_0])=11,
rank([C_1;D_1])=10,
rank(sum_m [C_m;D_m]^T[C_m;D_m])=12.
```

The unweighted Gram determinant is

```text
2288515494.
```

More strongly, vertically stack the two enlarged mode maps:

```text
F=[C_0;D_0;C_1;D_1] : Z^12 -> Z^42.
```

Then `rank(F)=12` and every nonzero Smith factor of `F` is one.  Thus the
combined first edge is a primitive integral embedding, not merely a full-rank
real observation.  This closes finite first-edge injectivity for the direct-
sum mode target; it does not supply the four matched exchange edges or their
nonzero square scalar.

The first enlarged mode has nonzero Smith factors `(1^11)`; the second has
`(1^7,2,2,2)`.  Hence every pair of positive real mode weights gives a
positive frame lower bound.  No near-Parseval constant or compatible
preconditioner is claimed here.

## 4. Owner cost

Let `R_st` be the fixed ten-column relation owner and put

```text
D=[D_0 D_1].
```

Then

```text
rank(D R_st)=4,
SNF_nonzero(D R_st)=(1,1,2,2).                        (4.1)
```

The retained kernel inside the old owner has rank six and is primitive.
Thus the construction does not contradict the fixed-owner no-go: it changes
four directions of the rational owner and introduces two 2-primary costs.

The correct next owner is the saturated kernel/image diagram of (4.1), with
the two primary factors charged to the same endpoint defect ledger.  It is
not legitimate to keep the old ten-dimensional owner label.

## 5. Status

```text
LOWERING-COMPATIBLE MIXED CORNER, FINITE q=2          CLOSED
WINDOW-COMPATIBLE MIXED CORNER, FINITE q=2            CLOSED
COMBINED POSITIVE FRAME LOWER BOUND                    CLOSED
COMBINED PRIMITIVE INTEGRAL FIRST EDGE                 CLOSED
OLD FIXED OWNER RETAINED                               FALSE
OWNER LOSS SMITH FACTORS                               (1,1,2,2)
COMPATIBLE RATIONAL NEAR-ISOMETRY / HS MOMENT          OPEN
UNIFORM q,N SATURATED OWNER COST                       OPEN
G1 / CRC-1 / GATE I / SCHANUEL                         OPEN
```

Machine check:
`computations/check_commonroy_q2_typed_mixed_corner_closure.py`.
