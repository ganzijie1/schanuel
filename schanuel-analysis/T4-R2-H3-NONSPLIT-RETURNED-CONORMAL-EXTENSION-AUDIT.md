# T4 r=2, H=3 non-split returned-conormal extension audit

Date: 2026-11-27

## 1. Verdict

There is a minimal rank-one non-split extension which turns the prescribed
positive Roy row into an exact dual cocycle while preserving the relation
complex, determinant line and distinguished constant owner.

Let `J:A->B` be the evaluated relation-Hasse matrix, let `E in B` be the
primitive constant with constant augmentation `lambda(E)=1` and
`lambda J=0`, and let `h` be the desired normalized ambient row,
`h(E)=1`. Put

```text
delta=hJ,                    d=content(delta).
```

Choose `a in A` with `(delta/d)a=-1` and define

```text
C=-delta/d,
X=dE+Ja,
D=[J X; C 0],
epsilon=(h,d).                                      (1.1)
```

Then

```text
hX=d+delta a=0,
hJ+dC=0,
epsilon D=0,
epsilon(E)=1.                                       (1.2)
```

Moreover, explicit unimodular row and column operations reduce `D` to

```text
diag(J,1),                                           (1.3)
```

and the target transformation fixes `E` exactly. Thus (1.1) is an honest
owner-preserving elementary expansion in a non-split basis, not the
graph-only homology-changing replacement and not the ineffective split
`Cone(id)` basis.

For the finite `r=2,H=3` model:

```text
d=1,        ||a||_1=2,
||X||_1=21, ||C||_1=35, ||epsilon||_1=11,
torsion cost=1.
```

This closes the finite algebraic extension problem. The later growth audit
also supplies a uniform subcritical Bezout-height theorem. What remains is to
realize the non-split cells with permitted actual labels and metric data.

```text
FINITE_DUAL_COCYCLE                                  PROVED
FINITE_OWNER_PRESERVATION                            PROVED
FINITE_DETERMINANT_AND_SMITH_PRESERVATION             PROVED
FINITE_TORSION_COST                                  1
GENERAL_EXISTENCE_AS_ABSTRACT_ELEMENTARY_EXPANSION    PROVED
GENERAL_SUBCRITICAL_BEZOUT_HEIGHT                     CLOSED_SEPARATELY
ACTUAL_LABELLED_TOTALIZATION_REALIZATION              OPEN
ACTUAL_ROY_SAME_OBJECT_ANALYTIC_ATTACHMENT            OPEN
SCHANUEL_PROVED                                       FALSE
```

## 2. Exact finite solution

For the two six-by-six relation blocks, the desired six-term row gives

```text
delta=hJ=(6,0,-6,0,0,0,5,-6,12,0,0,0).
```

Its content is one. The two-coordinate Bezout vector

```text
a_0=-1,       a_6=1
```

satisfies `delta a=-1`. Hence

```text
X=E+Ja=(1,-3,3,-7,0,7)^T,
C=-delta,
epsilon=(1,2,-3,0,-2,2;1).                          (2.1)
```

Direct multiplication gives `epsilon D=0`. The non-split incidence has one
new target coordinate and one new source coordinate only. Compared with the
12-coordinate graph completion, its dual row norm falls from `45` to `11`.

The Smith factors are

```text
J: 1,1,3,18,18,
D: 1,1,1,3,18,18.
```

The sole added factor is a unit. Therefore the torsion, free homology and
determinant owner are unchanged.

## 3. Explicit based cancellation

The equivalence in (1.3) is constructive. Starting from `D`:

1. replace the new source column by itself minus the old source combination
   `a`; it becomes `(dE,-1)`;
2. add `d` times the returned row to the constant row;
3. add the nonconstant components of `h` times their rows to the constant
   row; this restores the zero constant row because `delta=hJ`;
4. use the new source column to clear `C` from every old source column;
5. change the sign of the returned row.

Every operation is integral and unimodular. The resulting matrix is
`diag(J,1)`. The combined target operation sends `E` to `E`, not merely to a
rationally homologous class, and sends the new cocycle back to the original
constant augmentation:

```text
U E=E,             epsilon U^(-1)=(lambda,0).        (3.1)
```

Consequently the extension has based torsion one and preserves the owner
before any `a=3` consumer comparison is charged.

## 4. Extension-class interpretation and minimal coefficient

The primitive defect row

```text
delta_prim=delta/d:A->Z
```

is surjective. Its cone has `H_0=0`, and choosing `a` is choosing a splitting
of that surjection. If one insists that the returned-coordinate coefficient
in the cocycle be `q=1`, the obstruction is the class of `delta` in the
nonprimitive lattice; equivalently the class of `1` in

```text
coker(delta:A->Z)=Z/dZ
   ~= Ext^1_Z(Z/dZ,Z).                                (4.1)
```

Allowing the minimal coefficient `q=d` kills this class integrally through
`C=-delta/d`. Thus `d` is the minimal returned-coordinate weight, but it is
not determinant torsion: the full non-split elementary expansion still has
torsion one. For the finite model, `d=1`, so even this weight is primitive.

## 5. General growth ledger

For fixed relation data,

```text
log d <= log(1+||hJ||_1)
       <=log(1+||h||_1)+log(1+||J||_(1->1)),          (5.1)
```

and the Hasse estimate gives

```text
log(1+||J||_(1->1))
 =O_p(H log(M+1)+H+log(H+1)).                         (5.2)
```

At `H=N^(32/25+o(1))` this is `o(N^(27/20))`. Therefore
the defect content and the returned row `C` are subcritical per cocycle.

The finite audit initially isolated the Bezout splitting height. The incidence column is

```text
X=dE+Ja,
```

so its logarithmic cost contains `log(1+||a||_1)`. Primitivity of
`delta/d` proves existence of `a` but does not by itself give a uniform
subcritical bound when the jet packet grows. A generic iterated Euclidean
bound may multiply the bit height by the number of entries and is unusable.
`T4-NONSPLIT-RETURNED-CONORMAL-GROWTH-AUDIT.md` now supplies the
rank-free bound `||a||_1<=2 max|delta_i/d|`, and proves a uniform two-entry
solution for the particular banded Hasse defect row. Thus this quantitative
term is closed; the actual-label and metric interface remains open.

No rank factor is paid if such a vector is supplied: the extension adds one
source/target pair per selected cocycle, and all other coefficients are
bounded by (5.1)--(5.2). Multiple determinant rows would still require a
joint, rather than rowwise, ledger.

## 6. Actual-totalization boundary

The extension is an abstract legal elementary expansion, but its basis is
adapted to `h`. To use it in T4 one must realize the two new incidences

```text
old sources -> returned target by C=-hJ/d,
new source -> old targets by X=dE+Ja                  (6.1)
```

inside the permitted forward-closed relation/production/four-face labels.
One must also prove that the resulting target change is the same-object Roy
left-row comparison, with both it and its inverse of subcritical norm. The
existing split four-face has no such row, and the production mixed-exchange
identity supplies a right action on inputs rather than (6.1).

Thus this construction identifies a viable replacement architecture and its
exact remaining suppliers; it does not claim that the current actual endpoint
already contains them.

## 7. Exact checker

Run

```powershell
python computations/check_t4_r2_h3_nonsplit_returned_conormal_extension.py
```

It verifies the dual equation, the explicit unimodular reduction, exact owner
fixing, Smith factors, torsion one and all displayed finite norms.
