# Gamma production-grade to top-colour double-arrow audit

Date: 2026-11-27

## 1. Verdict

For the primitive Gamma cone, no existing production, Gamma, collar,
relation-resolution or split returned-face incidence induces a nonzero map
from the production-grade packet to the two top colour channels.  The exact
cross-block is zero:

```text
pi_top d_q=0,
pi_top d_q [z_0 z_1]=0.                                (1.1)
```

Tensoring with a relation resolution repeats (1.1).  Relation and face
differentials can move a cell already supported on a top production row,
but they do not change the production label and hence cannot create the
missing grade-to-top cross-block.

At fixed `q=1`, the minimum explicit repair is two new augmentation arrows

```text
A_0:Q_0 -> Z e_(2,0,0),
A_1:Q_1 -> Z e_(2,1,0).                               (1.2)
```

More generally every double arrow is `A=i_top B`, `B in M_2(Z)`.  It is a
primitive rank-two arrow exactly when `B in GL_2(Z)`.  Under strict
label-local grade-to-colour pairing, `B` is diagonal, and the primitive
possibilities are precisely `diag(+-1,+-1)`.

The arrows (1.2) are strict chain maps at one fixed maximum window, have
height zero, and admit the primitive coordinate return `(pi_0,pi_1)`.  They
are not induced by the previous endpoint: they are the exact minimum new
external augmentation data.  They cannot be nonzero and adjacent-window
natural, because both old top classes become boundaries at the next window.
Nor is there a uniform bounded-width map from the fixed prefix grades
`Q_0,Q_1` to the moving top degree `q+1`.

Finally, no theorem identifies (1.2) with two Roy-small orbit-jet
functionals or with one actual weighted T2 consumer.  The construction is a
complete algebraic fixed-window repair, not the missing same-object analytic
return.

```text
EXISTING_GRADE_TO_TOP_CROSS_BLOCK: ZERO
RELATION_TENSOR_AUTOMATIC_SUPPLIER: FALSE
RETURNED_FACE_CREATES_GRADE_TO_TOP: FALSE
Q1_MINIMUM_NEW_ARROWS_FOR_RANK_TWO: 2
Q1_PRIMITIVE_DOUBLE_ARROW: GL_2(Z)
STRICT_LABEL_LOCAL_PRIMITIVE_PAIR: diag(+-1,+-1)
FIXED_MAX_WINDOW_CHAIN_MAP: TRUE
J0_ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO
UNIFORM_FIXED_PREFIX_LABEL_WIDTH: UNBOUNDED
ROY_SMALL_SAME_OBJECT_DOUBLE_ARROW: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. Existing suppliers

Write the Gamma boundary as

```text
d_q:C_1^Gamma(q)->C_0^Gamma(q)
```

and let `pi_top` select `(q+1,0,0)` and `(q+1,1,0)`.  These are literal zero
rows of the complete Gamma/collar boundary.  Therefore (1.1) holds on every
source vector, not only on the selected grades.

This excludes the existing suppliers as follows.

1. **Production.**  Its ordinary-order-zero support has `t=s`; no source
   with `s<=q` reaches `t=q+1`.
2. **Gamma rows.**  They are new target coordinates indexed by selected
   source labels, disjoint from the top production rows.
3. **Collar.**  Its boundary is `(q+1,1,1)`, a derivative row, not either
   value row.
4. **Relation resolution.**  On `C^Gamma tensor J`, the production part is
   `d_q tensor 1`, whose top projection is zero.  The block
   `1 tensor d_J` retains the production label.  It can act on a pre-existing
   top cell but cannot send a production source grade into one.
5. **Returned faces.**  The signed face differential likewise retains the
   production label.  Its constant-face retraction shows that a hypothetical
   cross-block cannot be manufactured by cancelling among split faces.

Thus relation or returned-face totalization may complete an already supplied
top augmentation, but cannot supply its first nonzero production-label
component.

The checker verifies (1.1) through `q=8` and verifies its tensor repetition
for relation-fibre ranks one, two and three.  The all-`q` assertion follows
from the displayed support types.

## 3. Exact q=1 classification

The two grade vectors `z_0,z_1` have disjoint six-label supports and each has
a unit coefficient on `(s,0,0)`.  Hence their span and both prefixes are
saturated.  The top inclusion and return satisfy

```text
i_top:Z^2 -> C_0^Gamma(1),
pi_top i_top=I_2,
pi_top d_1=0.                                          (3.1)
```

Any new arrow whose image lies in the top channels has a unique matrix
`B`:

```text
A=i_top B.                                             (3.2)
```

Its rank is `rank B`, and its nonzero Smith factors are those of `B`.
Consequently one new arrow has rank at most one; two are necessary.  A
rank-two `A` is primitive precisely when the sole maximal minor satisfies
`det B=+-1`.

Allowing arbitrary `B in GL_2(Z)` mixes grade and colour labels.  If label
preservation requires `Q_s` to map only to colour `s`, then

```text
B=diag(a_0,a_1).
```

Primitivity forces `a_0,a_1` to be units.  This leaves (1.2), up to signs,
as the unique strict label-local repair.  Its entries and inverse entries
have height zero.

These are external degree-zero augmentations from the saturated grade
object, not new degree-one cells in `C^Gamma`.  Adding degree-one cells with
boundary equal to the top rows would instead kill the two desired homology
classes.  A mapping cylinder can package (1.2), but its contraction still
contains (1.2) as newly declared incidence; it does not derive it from the
old cone.

## 4. Chain and relation conditions

Regard `Q_0 direct-sum Q_1` as a complex concentrated in degree zero.  Since
the two top rows are cycles, (3.2) is a chain map:

```text
d_target A=0=A d_source.                               (4.1)
```

After tensoring with a coefficient module `Q_H` concentrated in degree zero,
the same identity holds with `B tensor I_QH`; primitivity and height are
unchanged.

For a nontrivial relation resolution, (4.1) holds only on relation homology
or after choosing a relation cycle representative.  An arbitrary ambient
Roy grade need not be a relation cycle, and non-tangent returned-face terms
must still be completed.  Existing relation/returned-face constructions
prove square-zero of the primal total complex but do not emit the required
dual two-row Roy augmentation.  Hence the principal coefficient model is
closed, while arbitrary-relation same-object descent remains open.

## 5. Adjacent windows and all-q locality

Let `J_0(q)` be the strict adjacent Gamma-cone chain map.  The exact
calculation is

```text
pi_top^(q+1) J_0(q) i_top^q=0,
pi_top^q i_top^q=I_2.                                  (5.1)
```

Thus no nonzero square using the moving top sections can commute **with this
production continuation `J_0(q)`**.  In homology, both old top classes die
after one production step.  This is an absolute obstruction relative to
`J_0`, not an obstruction to replacing `J_0` by a homology-renormalized
transfer.  The latter replacement is audited separately in
`T4-GAMMA-RENORMALIZED-DIRECT-SYSTEM-AUDIT.md` and deliberately kills the
production bulk.

For the fixed production prefix `Q_0,Q_1`, the label distances to top degree
`q+1` are `q+1` and `q`.  Therefore their width is unbounded as `q` grows.
Selecting the tail grades `Q_(q-1),Q_q` keeps width at most two, but changes
the packet at every window and is not prefix-compatible.  Consequently:

```text
fixed maximum q:             valid primitive double arrow;
adjacent moving q along J_0: no nonzero natural double arrow;
all-q fixed-prefix width:    unbounded;
all-q moving-tail width:     bounded but not a fixed prefix.
```

## 6. Same-object and Roy-smallness

The algebraic object keys of (1.2) are explicit: saturated production-grade
lines, the fixed `q=1` Gamma cone, its two literal top colour labels, and the
coordinate return.  What is missing is an analytic identity expressing both
new arrows as bounded combinations of raw Roy orbit-jet evaluations on the
same selected polynomial and relation endpoint.

The existing scalar node-three evaluation descends only to a multiple of
`pi_0`.  The formal two-node `{3,6}` packet has rank two but Smith index three
and no constructed map from its two evaluation rows to (1.2).  The current
weighted T2 consumer is likewise not identified with these two top
coordinates.  Therefore neither source supplies `ROY_SMALL_SAME_OBJECT`.

A valid continuation must construct two covectors on the fully totalized
endpoint, prove their restrictions equal (1.2), control their raw Roy
expansion and inverse height, and identify their exterior Gram with one
actual weighted consumer.

## 7. Reproduction

Run:

```text
python computations/check_t4_gamma_grade_to_top_double_arrow.py
```

The checker uses only matrices of size at most the `q=8` Gamma boundary and
small tensor repetitions.  The excluded Masullo manuscript is not used,
cited, or mined.
