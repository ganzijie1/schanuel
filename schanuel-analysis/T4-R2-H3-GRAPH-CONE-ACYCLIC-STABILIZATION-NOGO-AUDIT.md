# T4 r=2, H=3 graph-cone acyclic stabilization no-go audit

Date: 2026-11-27

## 1. Verdict

The graph-conormal completion

```text
d_graph=[J;I],             H_h=(h,-hJ)
```

does create the desired dual cocycle. It cannot, however, be added to the
actual relation endpoint as a harmless `Cone(id)` stabilization. An honest
acyclic stabilization contains both the new identity target and its partner
source. The dual equation on that partner source forces the conormal
correction to vanish, after which the original defect `hJ` remains.

This is a cohomological obstruction, not a height problem. Contractible
stabilization preserves `H^0` and therefore cannot turn a non-cocycle into a
new scalar cocycle with prescribed restriction.

```text
GRAPH_ONLY_DUAL_COCYCLE                              PROVED
GRAPH_ONLY_PRESERVES_ORIGINAL_HOMOLOGY                FALSE
CONE_ID_IS_ACYCLIC_AND_OWNER_NEUTRAL                  PROVED
CONE_ID_CREATES_POSITIVE_ROY_COCYCLE                  FALSE
ACTUAL_LABELLED_IDENTITY_RETURN_ARROW                 OPEN
ACTUAL_ROY_SAME_OBJECT_LEFT_ROW                       OPEN
SCHANUEL_PROVED                                       FALSE
```

## 2. Exact finite calculation

Use the two `6 x 6` relation prolongations `J_1,J_2` from the normalized SKI
audit and put

```text
J=[J_1 J_2]: Z^12 -> Z^6.
```

For the selected six-term ambient row

```text
h=(1,2,-3,0,-2,2),
```

the graph-only complex has

```text
G=[J;I_12]: Z^12 -> Z^18,
epsilon_graph=(h,-hJ),
epsilon_graph G=0.
```

But `rank(J)=5` and `rank(G)=12`, so over `Q`

```text
original [J]:       (dim H1,dim H0)=(7,1),
graph-only [J;I]:   (dim H1,dim H0)=(0,6).
```

The graph-only replacement is not a stabilization: it destroys seven source
homology classes and creates five additional target classes. Its determinant
line cannot be identified with the original one by declaring the added rows
contractible.

## 3. Why the honest Cone(id) does not work

The acyclic stabilization is

```text
D_stab=diag(J,I_12): Z^12+Z^12 -> Z^6+Z^12.
```

Apply the unimodular source shear

```text
S=[I 0; I I],             det(S)=1.
```

Then

```text
D_stab S=[J 0; I I].                                  (3.1)
```

The first source block visibly contains the desired graph arrow. However, if
`epsilon=(h,q)` is a scalar cocycle, its value on the second source block of
(3.1) is `q`. Hence

```text
epsilon D_stab S=0
  implies q=0 and hJ+q=0
  implies hJ=0.                                      (3.2)
```

For the positive Roy row, `hJ` is nonzero. The graph correction `q=-hJ`
kills the first block but evaluates to `-hJ` on the partner block. No source
or target unimodular shear changes this conclusion, since it only changes the
basis of the same boundary image.

This is the required explicit dual computation. The argument does not use
primal square-zero as a substitute.

## 4. Determinant class and owner

`Cone(id_12)` has canonical based torsion `1`. Therefore its determinant line
is canonically trivial, the source shear in (3.1) also has determinant `1`,
and an honest stabilization would preserve the determinant class and the
owner `a=3` with zero finite cost. Precisely that owner-neutral construction
does not create the needed cocycle.

Dropping the partner source yields the graph-only complex and solves the dual
equation, but changes homology as shown in Section 2. There is then no proved
owner-preserving determinant comparison.

Replacing the identity by `3I` does not repair the characteristic-zero dual
equation and is not integrally acyclic. Its degree-zero homology has order

```text
3^12
```

in this model. More generally, with `c` relation blocks and total jets
`|alpha|<=H-1`, the return rank is

```text
n_ret=c binom(H-1+r,r),
```

so `Cone(3I)` carries torsion `3^n_ret`. For fixed `r=2,c=2` and
`H=N^(32/25+o(1))`, its logarithmic cost has power `64/25`, far above
`u=27/20`. This rankwise cost must not be confused with the single `log 3`
consumer-isogeny charge from the normalized SKI comparison.

## 5. The exact missing square

An actual solution cannot be a freely adjoined contractible pair. It must
locate inside the existing labelled endpoint a map

```text
C_return:L_existing -> J_relation
```

whose dual row image contains `-hJ`, while all other existing source columns
are simultaneously killed. Equivalently, one must solve

```text
q C_return=-hJ,
q C_partner=0,                                      (5.1)
```

with the same `q`, where `C_partner` denotes every other column incident to
those returned coordinates. In a literal `Cone(id)` pair, `C_partner=I`, so
(5.1) is impossible. The current arbitrary-resolution Hasse totalization
provides relation prolongation and lowest-jet augmentation, but no labelled
subquotient has yet been shown to satisfy (5.1).

For the literal split four-face factor, the answer is stronger than "not yet
shown." Its complete `9 <- 12 <- 4` incidence has rank-eight first boundary,
and the scalar left kernel in degree zero is only the constant-face
augmentation. Solving the full rational dual system with prescribed positive
Roy restriction gives the empty set. Thus the existing split faces contain no
hidden correction row, even over `Q`; a solution would require a genuinely
new labelled returned-conormal incidence in the non-split actual coupling.

Even if (5.1) is solved, the ambient restriction must be the actual Roy row.
The production-Hasse mixed-exchange identity currently moves derivatives by
a right action on source inputs; it is not a left-row expansion into unchanged
Roy orbit jets. Thus the remaining same-object square has two independent
requirements:

```text
existing-incidence dual cancellation,
actual Roy left-row identification with subcritical norm.
```

## 6. Exact checker

Run

```powershell
python computations/check_t4_r2_h3_graph_cone_acyclic_stabilization_nogo.py
```

It verifies the finite homology dimensions, the unimodular stabilization
shear, the forced vanishing of the correction on the partner source, based
torsion one for `Cone(id)`, the `3^12` cost of `Cone(3I)`, and invokes the
exact full split-four-face rational no-go regression.
