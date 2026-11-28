# T4 Roy same-label two-theta paired-frame audit

Date: 2026-11-28

## 0. Verdict

Two distinct scalar theta values recover the clean/boundary paired map
exactly, but only when they act on the **same labels, same Roy-short source,
same columns, and same integral target lattices**.

For maps `L,R:S->k^r`, put

```text
Q_theta=L+theta R.                                    (0.1)
```

If `theta_0!=theta_1`, then

```text
[Q_(theta_0)]   [I theta_0 I] [L]
[Q_(theta_1)] = [I theta_1 I] [R],                   (0.2)
```

so

```text
rank [Q_(theta_0);Q_(theta_1)]=rank [L;R],            (0.3)
det [Q_(theta_0)X;Q_(theta_1)X]
 =(theta_1-theta_0)^r det [LX;RX]                    (0.4)
```

for every `2r`-column frame `X`.  Over an integral lattice, the maximal
determinantal divisor is multiplied by
`|theta_1-theta_0|^r`; denominators have the corresponding cost.  Thus
adjacent integral values such as `0,1` are the primitive design.

This does not close the actual paired-frame gate.  The existing adaptive
derivative-conormal theorem controls one packet

```text
Gamma=M(L+R),                                         (0.5)
```

which is only `theta=1`.  The complete-return theorem stacks different
return levels `c`, but those levels change the row maps and labels; it does
not emit `Q_(theta_0),Q_(theta_1)` for the same `L_i,R_i`.  Neither theorem
controls same-label linear matroid parity.

The exact missing channel theorem is equivalently the nonvanishing of

```text
Omega_N(z)^r,
Omega_N(z)=sum_(i in J_N) z_i (L_i|S_short wedge R_i|S_short). (0.6)
```

This condition says that some `r` labels `I` have
`rank [L_I;R_I]|S_short=2r`.  Ordinary rank of one theta layer, ordinary
rank of the union of two layers, or independent row selection at the two
levels does not imply (0.6).

```text
TWO_THETA_FIXED_I_RANK_EQUIVALENCE:                  PROVED
TWO_THETA_FIXED_I_DETERMINANT_SCALING:               PROVED
UNIT_THETA_DIFFERENCE_PRESERVES_LOCAL_PRIMITIVITY:   PROVED
SAME_LABEL_PAIRED_SET_IFF_OMEGA_POWER_NONZERO:       PROVED
ADAPTIVE_GAMMA_SUPPLIES_ONE_THETA_LAYER:             TRUE
ADAPTIVE_GAMMA_SUPPLIES_SAME_LABEL_TWO_LAYER_RANK:   FALSE_CURRENTLY
COMPLETE_RETURN_LEVEL_IS_SCALAR_THETA_ON_SAME_ROWS:  FALSE
TOTAL_TWO_LAYER_RANK_IMPLIES_PAIRED_LABEL_SET:        FALSE
CURRENT_MULTILEVEL_THETA_CLOSES_ACTUAL_PAIRED_FRAME: FALSE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact two-theta equivalence

The block matrix in (0.2) has determinant

```text
det [[I,theta_0 I],[I,theta_1 I]]
  =(theta_1-theta_0)^r.                               (1.1)
```

It is invertible over `k` precisely when the theta values are distinct,
proving (0.3).  Applying (0.2) after restriction to any subspace or after
composition with any column frame proves the same statement there.  This
is important: no generic-position assumption is involved, but the two
layers must be restrictions of the same maps.

If `L,R` are integral and `theta_0,theta_1` are integers, every maximal
minor of the stacked two-theta matrix is multiplied by the same determinant
(1.1).  Hence

```text
Delta_(2r)([Q_(theta_0);Q_(theta_1)])
 =|theta_1-theta_0|^r Delta_(2r)([L;R]).              (1.2)
```

At a prime `p`, a unit difference preserves the paired Smith depth.  A
difference divisible by `p` adds exactly `r v_p(theta_1-theta_0)` to the
top divisor.  For rational theta values, clearing their denominators must
be entered before using (1.2); rational invertibility alone is not an
integral primitive theorem.

For the actual labelled factorization, the desired same-object statement
would be

```text
Gamma_(theta,i)=M_i Q_(theta,i),
i in one fixed label universe J,
theta in {theta_0,theta_1},                            (1.3)
```

with the same diagonal `M_i`, source lattice, target row, and Roy-small
columns at both theta values.  Then a fixed paired set `I` gives

```text
det [Gamma_(theta_0,I)X;Gamma_(theta_1,I)X]
 =det(M_I)^2 (theta_1-theta_0)^r det [L_I X;R_I X].   (1.4)
```

Whether both copies of `det(M_I)` are legitimate gain or one is a repeated
owner depends on the declared two-level local lattice.  Equation (1.4) is
only the raw determinant identity; it does not license double counting.

## 2. Same-label selection is linear matroid parity

Let `l_i,r_i in S_short^*` be the two row covectors at label `i`.  In the
exterior algebra define

```text
Omega(z)=sum_i z_i l_i wedge r_i.                     (2.1)
```

Because each decomposable two-form squares to zero and degree-two forms
commute,

```text
Omega(z)^r
 =r! sum_(|I|=r) (product_(i in I) z_i)
      wedge_(i in I)(l_i wedge r_i).                  (2.2)
```

Therefore the following are equivalent in characteristic zero:

1. some same-label set `I`, `|I|=r`, has
   `rank [L_I;R_I]|S_short=2r`;
2. one coefficient in (2.2) is nonzero;
3. `Omega(z)^r` is not the zero exterior polynomial;
4. the generic skew matrix representing `Omega(z)` has rank at least `2r`.

This is the represented linear-matroid-parity criterion.  It is strictly
stronger than ordinary row rank.  It is also the right place for a genuine
multilevel-theta argument: theta must prove a nonzero paired Pfaffian
coefficient, not merely add more rows.

For two scalar values, labelwise

```text
Q_(theta_0,i) wedge Q_(theta_1,i)
 =(theta_1-theta_0) l_i wedge r_i.                    (2.3)
```

Hence the two-theta parity form is just
`(theta_1-theta_0)Omega(z)`.  Scalar theta reveals the existing paired
channel; it cannot create one when `l_i wedge r_i=0` on the Roy-short
space.

## 3. Audit of the current adaptive Gamma theorem

The adaptive selected-level theorem proves that the one-layer packet

```text
Gamma_i=M_i(L_i+R_i)                                  (3.1)
```

has restriction rank `N^(9/5+o(1))` on `S_short`.  It can therefore select
`r` actual Roy-small columns and `r` row labels with a nonzero Gamma minor.
This is a theorem about the covectors `l_i+r_i`.

No second packet with the same labels and covectors `l_i+theta R_i` for a
different theta is emitted.  More fundamentally, high rank of the sums
does not control (2.1).  If

```text
r_i=l_i for every i,                                  (3.2)
```

then `Q_theta=(1+theta)L` can have full rank for every
`theta!=-1`, while every `l_i wedge r_i` is zero and no paired label exists.
The adaptive Gamma rank theorem is compatible with this countermodel.

Even proving full ordinary rank of the union of two theta packets is not
enough to select complete label pairs.  Row-rank selection may take one row
from many labels and leave their partners dependent.  Section 5 gives an
exact rank-four example.

Thus the adaptive theorem supplies the columns needed *after* a paired
channel exists, but does not currently prove the paired channel.

## 4. Audit of complete-return and existing multilevel theta

The proved complete-return theorem uses distinct values `c_j` and maps

```text
R_(c_j):P |-> P(Z,c_j).                               (4.1)
```

Their common kernel is the product ideal
`product_j(W-c_j)`, giving the large rank lower bound `qK-T`.  These are
different evaluation nodes and different return rows.  They are not two
scalar combinations of one fixed pair `(L_i,R_i)` as in (0.1).

The distinction is visible in the existing no-go: complete returns have
`q=A+1` coordinates per level and can beat the Roy-short codimension, while
one stable top-conormal read has only one coordinate per level and its
stack rank is at most `K`.  If complete-return levels were a two-theta
presentation of the required clean/boundary pair, this separation would
contradict (0.3).  It instead proves that the current levels change the
channel rather than invertibly repackage it.

The principal-conormal theta placement does put ordinary Roy jets into
separate associated-graded grades with the same raw columns.  However, the
current theorem is a one-column based factorization.  It does not prove on
`S_short` that the boundary and clean covectors at each selected production
label have nonzero parity form (2.1), and ambient ordinary theta rows are
not the graded extraction map.  Thus it supplies a correct language in
which a second channel could be built, not `Omega(z)^r!=0` itself.

The CommonRoy period-return frame likewise normalizes different return
lattices separately.  They are not nested, their diagonal image does not
own the product of level indices, and no same-label theta pencil is
constructed.  Independent nonzero return at several levels therefore does
not imply (2.2).

## 5. Exact countermodels

### 5.1 Every theta layer has high rank, paired rank is zero

Let `S=k^d` and take labels `i=1,...,d` with

```text
l_i=e_i^*,       r_i=e_i^*.                           (5.1)
```

For every `theta!=-1`, the packet `Q_theta` has rank `d`.  The union of any
two nonexceptional theta layers also has rank `d`.  But

```text
l_i wedge r_i=0
```

for every label, so the maximum same-label paired size is zero.  This
refutes any implication from separate adaptive-rank theorems.

### 5.2 Total stacked rank `2r` need not contain `r` label pairs

For `r=2`, let `S=k^4` and use three labels whose two theta rows are

```text
label 1: (e_1^*,e_2^*),
label 2: (e_3^*,0),
label 3: (e_4^*,0).                                   (5.2)
```

The union of all six rows has rank four, equal to `2r`.  Yet labels
`{1,2}` and `{1,3}` have rank three, while `{2,3}` has rank two.  No two
complete labels form a paired frame.  Setting

```text
L_i=Q_(0,i),       R_i=Q_(1,i)-Q_(0,i)               (5.3)
```

realizes (5.2) as a literal two-theta pencil.  Therefore even optimal total
stacked rank does not replace matroid parity.

### 5.3 Changing labels between theta levels is insufficient

Take two disjoint label sets, one spanning through `Q_(theta_0)` and the
other through `Q_(theta_1)`, with every unused partner zero.  Each level can
have rank `r`, and their union rank `2r`, while no label contributes two
independent rows.  Reusing the rational exterior space does not repair the
missing paired owner.

## 6. Minimal same-channel theorem

The smallest theorem by which multilevel theta would close the actual
paired-frame gate is:

```text
RoySameLabelTwoThetaChannel(N):
  emit one based integral Roy-short source S_short,Z and one label set J_N;
  emit integral row pairs (L_i,R_i) on that same source and their declared
    local lattices before choosing columns;
  emit theta_0,theta_1 with nonzero, locally controlled difference and
    Q_(theta,i)=L_i+theta R_i on the same row target for every i;
  prove Omega_N(z)^r!=0 for r=N^(3/5+o(1));
  choose one coefficient I whose paired Pfaffian/minor is nonzero and emit
    2r actual simultaneous Roy-small integral columns X on that same I;
  bound theta transition, primitive content, source saturation, and the
    exterior-kernel-contraction metric costs subcritically;
  retain one copy of every finite gain unless two independent level
    lattices and their product-formula ownership are separately proved.
```

The algebraically weakest core is `Omega_N(z)^r!=0`.  A stronger but easier
to check sufficient form is a filtered block initial minor with `r`
disjoint label pairs whose leading `L` and `R` pivots are units.  Either form
must be proved after restriction to `S_short`; ambient or literal-origin
rank is insufficient.

## 7. Reproduction

Run

```powershell
python computations/check_t4_roy_same_label_two_theta_paired_frame.py
```

The checker verifies (0.2)--(1.2), the labelwise wedge scaling, the exterior
parity criterion on finite packets, and both strict countermodels in
Section 5.
