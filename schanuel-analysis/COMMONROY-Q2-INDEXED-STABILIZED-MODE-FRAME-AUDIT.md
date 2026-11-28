# Common--Roy `q=2` indexed stabilized mode-frame audit

Date: 2026-11-26

## 1. Verdict

The six auxiliary directions of the integral stabilization admit a canonical
mode labelling.  Each mode receives two level-zero directions and one
level-one direction, and the resulting two source blocks have the same
`12 x 12` Spencer lowering.  Their concatenation is exactly the stabilized
endpoint `Phi_st` after permutation of columns.

This does not produce a frame.  Both stabilized mode maps have rank nine
and have the same primitive rank-three kernel `H`.  Hence for every pair of
positive weights and every `P in GL_12(Q)`,

```text
sum_m w_m (C_m P)^T(C_m P)
```

has rank nine.  Near-isometry and a positive lower frame bound are
impossible.

The common kernel is not an accidental rational defect: `H direct_sum H`
is a primitive rank-six sublattice of the fixed stabilized relation owner.
Consequently every added endpoint corner that retains all ten owners must
vanish on `H` in each mode and cannot repair the frame rank.  A successful
mixed-mode corner must change the owner object.

## 2. Canonical indexed maps

Number the auxiliary directions as in the six-dimensional stabilization.
The cross-lowering support forces the partition

```text
mode 0: auxiliary {0,1,5}, levels (0,0,1),
mode 1: auxiliary {2,3,4}, levels (0,0,1).
```

With the original nine `(s,k)` columns first, define

```text
C_0=[B_0,aux_(0,1,5)],
C_1=[B_1,aux_(2,3,4)].
```

The restricted lowering matrices are equal.  They have rank four, cube
zero, preserve multiplier windows, and include exactly the cross-lowering
coefficients of the fixed owner stabilization.  After the corresponding
column permutation,

```text
[C_0 C_1]=Phi_st.                                      (2.1)
```

The exact ranks and Smith factors are

```text
rank(C_0)=rank(C_1)=9,
SNF(C_0)=(1^9),
SNF(C_1)=(1^6,2,2,2).
```

## 3. Common invisible kernel

In the common twelve-coordinate order, a primitive basis of both kernels is

```text
h_1=e_0+e_9,
h_2=e_1+e_10,
h_3=e_3-2e_4+e_11.                                    (3.1)
```

Thus `H=ker_Z(C_0)=ker_Z(C_1)` has Smith factors `(1,1,1)`.  Its filtered
ranks are `(2,3,3)` in windows `(W_0,W_1,W_2)`, and lowering acts by

```text
T h_3=2h_1,  T h_1=T h_2=0.                            (3.2)
```

The two copies `H direct_sum H` lie primitively in `ker_Z(Phi_st)`; the
quotient owner has rank four.  Quotienting each mode by `H` using the first
nine coordinates returns **exactly** the original maps `B_0,B_1` and the
original four-dimensional relation owner.  Therefore this reduction returns
to the earlier typed condition-number bound `>12/5`; it is not a new bypass.

## 4. Fixed-owner corner no-go

Let added mode corners be `D_0,D_1`, with global endpoint row block
`D=[D_0 D_1]`.  Retaining the fixed owner means

```text
D R_st=0.                                               (4.1)
```

Since `(H,0)` and `(0,H)` are columns in the rational and integral span of
`R_st`, equation (4.1) implies

```text
D_0H=0,  D_1H=0.                                       (4.2)
```

Equations (4.2) leave the weighted frame rank at nine regardless of the
number of added target rows, weights, or common invertible preconditioner.
This is the minimal same-object no-go.

## 5. What a mixed-mode corner must change

If owner retention is relaxed, a new common target coordinate contributes
at most two scalar observations of `H`, one per mode.  Since `dim H=3`, at
least two new target coordinates are necessary.  The checker gives a
window-compatible integral rank-only example with

```text
rank [D_0H;D_1H]=3,
rank [D_0 D_1]R_st=2,
SNF_nonzero([D_0 D_1]R_st)=(1,1).                       (5.1)
```

Thus two target coordinates suffice for rank, but necessarily remove at
least two primitive relation-owner directions in this example.  They are a
mixed-mode corner, not an owner-retaining stabilization.

For this relaxed corner and weights `(1,1)`, the Gram determinant is
`145492236`.  Rational LDL whitening gives an explicit common rational
preconditioner with

```text
(99/100)I < G_whitened < (101/100)I,
sum_m ||H_m||_HS^2 < 12(101/100)^2=30603/2500.
```

Its denominator is
`1174906977103920833417663400591311910614876160`.
This metric witness is deliberately not promoted to a supplier: its
lowering commutator has rank seven and it has fifteen window-triangularity
violations.  No lowering-compatible mixed-mode corner/preconditioner is
constructed here.

## 6. Status

```text
SIX AUXILIARY DIRECTIONS HAVE CANONICAL MODE LABELS       CLOSED
INDEXED MAPS RECOVER Phi_st AND COMMON T_st               CLOSED
FIXED-OWNER INDEXED FRAME LOWER BOUND                      REFUTED
QUOTIENT BY COMMON H GIVES NEW BYPASS                      FALSE
MINIMAL RANK-ONLY MIXED TARGET DIMENSION                   2
OWNER-RELAXED METRIC/HS WITNESS                            FINITE ONLY
LOWERING/WINDOW-COMPATIBLE MIXED CORNER                    OPEN
UNIFORM RationalWeightedRoyFrame / G1 / CRC-1 / SCHANUEL  OPEN
```

Machine check:
`computations/check_commonroy_q2_indexed_stabilized_mode_frame.py`.
