# Actual T4 minimal-coupling realization audit

Date: 2026-11-27

## 1. Verdict

The `q=2` five-target-row plus one-source-collar strictification has no
chain-equivalent realization in the currently declared actual T4 cell
library.  The first obstruction is a bidegree/support mismatch, before
height or weighted geometry.

The required block has type

```text
C_min: P_1 tensor F_0 -> E_0,                            (1.1)
```

where `E_0` consists of new degree-zero target cells and `C_min` must have
rank four on `ker Phi_2`.  The available suppliers have the following exact
types:

```text
split four-face:       P_1 tensor F_0 -> nonconstant T_0 block is zero;
global resolution:    P_1 tensor F_0 -> P_0 tensor F_0 is Phi_q tensor I;
dual graph-conormal:  P_1 tensor F_1 -> P_1 tensor F_0 is I tensor [M_f;I].
```

The global-resolution block annihilates `ker Phi_q`; the graph-conormal
identity has total degree `2 -> 1`, not `1 -> 0`; and the split four-face
product has no lower-left incidence at all.  Hence none can supply (1.1),
nor can their declared direct sums do so.

The closest labelled object is the canonical tail coupling in the repaired
literal B/R complexes.  It detects the full production kernel over `Q`, but
is not primitive.  For both B and R, exact regressions through `q=6` give

```text
SNF_nonzero([Phi_q;C_tail,q])
 =1^(5q+5) direct-sum 2^(q+1).                           (1.2)
```

At `q=2` the residual factors are `(2,2,2)`, and the tail row space does not
even contain the previously constructed five-row repair over `Q`.  Moreover
the literal-to-actual role comparison has denominator three and no unit
pivots after clearing.  Thus it cannot be cancelled integrally into the
desired primitive actual cells.

There is an all-`q` explicit algebraic formula for the minimum `2q+1` target
rows in Smith coordinates.  If

```text
U_q Phi_q V_q=diag(1^(r-1),2,0,0),
r=4q+6,       n=6q+6,                                  (1.3)
```

then

```text
C_q=
 [e_(r+1)^T; ...; e_n^T; e_r^T] V_q^(-1)              (1.4)
```

has `2q+1` rows and makes `[Phi_q;C_q]` primitive
injective.  One additional source collar on the old Smith-2 target row
leaves exactly the two top free target directions.  Formula (1.4) is an
all-window construction, but its rows are Smith-coordinate combinations of
production labels.  No existing actual cell owns those combinations.

```text
ACTUAL_SPLIT_FOUR_FACE_LOWER_LEFT_COUPLING: ZERO
GLOBAL_RESOLUTION_PRODUCTION_KERNEL_DETECTION: IMPOSSIBLE
DUAL_GRAPH_CONORMAL_BIDEGREE_MATCH: FALSE
LITERAL_TAIL_Q2_PRIMITIVE_REALIZATION: FALSE
LITERAL_TAIL_RESIDUAL_SMITH_Q2: (2,2,2)
ALL_Q_SMITH_MINIMAL_COUPLING_ROWS: 2q+1
ALL_Q_FORMULA_ACTUAL_LABEL_OWNER: MISSING
ACTUAL_T4_MINIMAL_COUPLING_REALIZATION: NOT_CONSTRUCTED
TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited, or mined.

## 2. Declared-cell type audit

### 2.1 Split signed four-face

In the emitted `q=2` endpoint, degree zero splits as

```text
T_0=(constant face tensor A_0)
    direct-sum (eight nonconstant faces tensor A_0).       (2.1)
```

Degree one splits into the constant-face production/conormal cells and the
face cells.  The literal boundary has block form

```text
d_1=[P  0]
    [0  R].                                               (2.2)
```

The desired map is the missing lower-left block from the 18 production
source labels to new degree-zero target rows.  It is exactly zero in (2.2).
The face unit pivots act on copies of `A_0`; they cannot be retyped as rows
on the production source without a new non-product incidence.

This remains true after tensoring with `Q_H`: tensoring repeats the zero
block and does not create a coupling.

### 2.2 Global resolution attachment

In

```text
Tot(P(q) tensor J_h(F)),                                  (2.3)
```

the degree-one block from `P_1 tensor F_0` is precisely

```text
Phi_q tensor I_(F_0).                                    (2.4)
```

For the saturated production kernel `K_q`,

```text
(Phi_q tensor I)(K_q tensor F_0)=0.                      (2.5)
```

But any successful primitive coupling must restrict injectively to `K_q`,
whose rank is `2q`.  Thus (2.4) cannot supply even the rational kernel
detection, independently of the chosen global Schreyer resolution or Hasse
cutoff.  Relation arrows have domain `P_0 tensor F_1`, a different source
type, and cannot repair (2.5) inside degree one.

### 2.3 Dual graph-conormal

The formal graph arrow

```text
[M_f;I]:F_1 -> F_0 direct-sum F_0^con                    (2.6)
```

solves the dual Hasse cocycle.  After tensoring with production degree one,
its typed block is

```text
P_1 tensor F_1 -> P_1 tensor(F_0 direct-sum F_0^con).    (2.7)
```

This is a total-degree `2 -> 1` differential.  The required coupling (1.1)
is total-degree `1 -> 0` and must lower production degree.  Composing (2.7)
with `Phi_q` gives a two-step path, not a new component of `d_1`; inserting
the composition into `d_1` would be a new mapping-cone differential.

Accordingly the graph identity is useful input for a future new cell, but
is not an existing realization of `C_min`.  The earlier graph-conormal
homology obstruction also forbids declaring it a harmless same-endpoint
arrow without this mapping-cone data.

## 3. Closest labelled tail and its Smith obstruction

The repaired literal B/R complexes have canonical common-label sections
`s_1,s_0`.  Their tail flow is

```text
C_tail=(I-s_0J_0)d_literal s_1.                          (3.1)
```

Unlike the actual split product, this is nonzero.  At `q=2`,

```text
rank C_tail,B=7,       rank(C_tail,B|ker Phi)=4,
rank C_tail,R=10,      rank(C_tail,R|ker Phi)=4.          (3.2)
```

Thus it contains the correct rational phenomenon: all four source-kernel
directions flow into discarded tails.  It nevertheless fails the required
integral condition.  The checked Smith forms are

```text
q       1     2       3         4           5             6
tors    2^2   2^3     2^4       2^5         2^6           2^7,
```

for both faces.  Equivalently, (1.2) holds on this range.  At `q=2`, the
restrictions to the kernel have Smith factors `(1,1,2,2)`; the full stacked
map has three residual factors two.  It is therefore not a primitive graph
of the source and has no integral left inverse.

This tail also lives in the literal repaired label set, which contains 38
high-mode or high-order labels absent from the actual conormal endpoint.
The typed comparison to actual shifted roles divides by three.  Clearing it
produces a controlled 3-isogeny with no unit target pivots, not an integral
based cancellation.  Signed four-face unit pairs cannot remove the
two-primary source defect because their boundary has the disjoint source
type shown in (2.2).

Consequently the closest existing labelled mechanism proves what the new
coupling must do, but does not realize its primitive lattice.

## 4. All-`q` Smith-coordinate construction

The Smith form (1.3) immediately gives a uniform exact formula.  Work first
in Smith source coordinates.  Append rows selecting:

```text
the 2q kernel coordinates r+1,...,n;
the single coordinate r carrying the Smith factor 2.       (4.1)
```

The resulting matrix is a direct sum of unit columns, so

```text
SNF([D_q;E_q])=1^n.                                      (4.2)
```

Transforming back gives (1.4).  Since `V_q` is unimodular, every entry is
integral and the coupling is primitive.  The lower bound is sharp:

```text
rank ker Phi_q=2q                         requires 2q rows;
rank_F2 Phi_q=r-1                         requires one more row. (4.3)
```

After (4.2), the target rank is `n+3`, so the cokernel is free of rank three.
Append one source collar whose boundary is the old Smith-2 target basis
vector.  The two-column local block

```text
[2 1]
[1 0]                                                   (4.4)
```

is unimodular, kills the third complement, and leaves exactly the two
literal zero rows of `Phi_q` free.  Thus the final boundary has Smith form
`1^(n+1)` and free cokernel rank two.

The checker verifies (4.1)--(4.4) for `q=0,...,8`, alongside the actual
Smith form of every `Phi_q`.  The proof is the displayed normal-form direct
sum and is valid for all `q`.

This does not solve actual labeling.  The rows of `V_q^(-1)` can mix every
production label, and the transformed source collar can be a combination of
target labels.  An actual realization must produce these rows by declared
local conormal/face incidence, or prove a new label-local Smith
transformation with the same effect.  The existing three suppliers do not.

## 5. Earliest required new actual cell

The minimum new typed datum is a degree-one non-product arrow

```text
Gamma_q:P_1(q) tensor F_0 -> E_0(q)                     (5.1)
```

with all of the following properties:

1. `rank Gamma_q|ker(Phi_q)=2q` and the stacked boundary is primitive;
2. its row count is at least `2q+1`, unless an existing actual target row is
   proved to supply the mod-two saturation direction;
3. it is label-local and forward-window compatible, rather than defined by
   an uncontrolled global Smith basis;
4. together with one actual contractible collar it leaves the two top
   `Q_H` channels and their moving-frame augmentation unchanged;
5. it extends to adjacent degrees so the complete differential remains
   square-zero and agrees with the dual graph-conormal Hasse cocycles;
6. its literal-to-weighted T2 comparison and evaluation row are carried by
   the same cells.

No current declared cell has type (5.1).  This is earlier than the weighted
Gram comparison and later than the now-solved abstract Smith construction.

## 6. Reproduction

Run

```powershell
python computations/check_t4_actual_minimal_coupling_realization.py
```

The checker reconstructs the actual `144 x 1164` split endpoint, verifies
its zero lower-left block, tests the global-resolution kernel factorization
and graph-conormal bidegree, computes both literal tail Smith forms through
six windows, compares their row spans with the five-row repair, and verifies
the all-`q` Smith-coordinate formula through `q=8`.
