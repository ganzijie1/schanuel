# Folded production faces and the first global Smith obstruction

Date: 2026-11-26

## 1. Verdict

Starting from the unit typed `R-S-C` Spencer cell, the remaining literal
faces of the folded one-axis production object are:

```text
multiplier upper/lower:  source label s and its diagonal Spencer collar;
Euler-jet upper/lower:   source label k and the same diagonal collar;
colour upper/lower:      target label j;
ordinary-jet upper/lower:target label r, together with top-t zero rows;
relation:                Q-multiplication in the ambient X,Q lattice;
constant/evaluation:     e_(0,0,0) and lambda_(u0,j0,r0).   (1.1)
```

The first two are coupled by the actual non-product incidence proved in
`ROY-LINEAR-PRIME-TYPED-SPENCER-INCIDENCE.md`.  The relation face is split
integrally for a primitive linear prime.  The colour and ordinary-jet faces
are different: they add rows to the already folded coefficient-Toeplitz
target.  On the first actual packet, each adds four new rational row
directions.  Therefore neither face admits a contraction into the old bulk,
even over `Q`.

The exact Smith obstruction is also nontrivial.  For

```text
(q,M,E,R,B)=(2,2,3,1,1),                                 (1.2)
```

the old and either face-augmented production matrices have

```text
SNF(A)       =(1^13,2),
SNF([A;B_f]) =(1^15,2,2,2).                               (1.3)
```

Thus the folded face has three mod-two torsion directions, two more than the
old object.  Direct sums with the unit relation and `R-S-C` contractions
cannot remove them.  Synchronized addition of the actual new mode or Euler
source columns still does not repair the failed row contraction.

On a later row-saturated packet the rational contractions exist, but their
least denominators are exactly `6` for colour and `24` for ordinary jet.
This proves that the first global folded-face localization is not supplied
by the local equality `D_Spencer=1`.

The obstruction is evaluation-zero for the standard constant functional,
so it does not contradict the augmentation.  Rather, it requires a new
typed defect/corner incidence.  No such incidence is emitted here.
Consequently global boundary-scale control of `D_N`, FREA, and Schanuel
remain open.

## 2. One object and its labels

Use the exact production tensor

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s)m^(t-s)
   (k)_(r-t+s)j^(k-r+t-s),                              (2.1)
```

with the usual support conditions.  Its columns are

```text
(s,m,k),        0<=s<=q, 0<=m<M, 0<=k<E,                 (2.2)
```

and its rows are

```text
(t,j,r),        0<=t<=q+R, 0<=j<=B, 0<=r<=R.             (2.3)
```

Equation (2.1) is the universal integer tensor for the pure folded packet.
A selected Roy coefficient vector is retained as a source vector and is
contracted with this same tensor.  Enlarging a face changes only the declared
row/source label sets; it does not select another polynomial.  The
`R-S-C` roles use the derivative collar of that same selected polynomial.

The obstruction below is a statement about the universal based map before
source contraction.  It rules out a uniform based contraction valid for
every selected polynomial.  It does not claim that every individual
specialization meets every torsion class.

### 2.1 Why the combined object is a marked presentation

The literal same-object assembly has the schematic form

```text
C_2,Sp --d_2--> F_roles direct_sum F_rel direct_sum F_prod
                    --M=[R,S,C | d_rel | Phi]--> T_fold.    (2.4)
```

One has `M d_2=0` on the Spencer coherence cells, and evaluation kills the
`d_rel` columns.  It does not kill `Phi` or the individual `R,S,C` columns:
those columns must evaluate to the corresponding Roy jets.  Therefore (2.4)
is a based endpoint presentation with a marked boundary subcomplex, not an
ordinary augmented chain complex having all columns as boundaries.

This typing is forced.  Declaring the whole matrix `M` to be a chain
differential would require `lambda M=0` and would already contradict the
minimal `(R,S,C)=(2,1,1)` cell.  Any full folded totalization must retain the
owner bit `BOUNDARY` versus `PRODUCTION_COLUMN`; square-zero alone is not
enough to define the evaluation augmentation.

## 3. Complete face-owner ledger

### 3.1 Multiplier and Euler-jet faces

The actual return is

```text
(s,m,k)->(s-1,m,k-1),       -sk.                        (3.1)
```

It belongs to the primitive three-role identity

```text
k theta(X^sF)-kX^s theta(F)-skX^(s-1)F=0.             (3.2)
```

The role coherence has only unit Smith factors.  On `q->q+1`, its support is
the diagonal forward collar, and its local localization denominator is one.
Lower multiplier or lower jet faces have zero return because `sk=0`.

### 3.2 Colour face

Growth `B->B+1` adds the target rows

```text
(t,B+1,r).                                             (3.3)
```

It adds no source column unless mode growth is separately synchronized.
For (1.2), the tail has eight rows and increases rational rank from `14` to
`18`.  Hence no rational `Y` satisfies

```text
B_colour=Y A.                                         (3.4)
```

Retaining four literal defect rows makes a rational decomposition possible,
but the best decomposition over every literal four-row tail basis has
denominator `8`.

### 3.3 Ordinary-jet face

Growth `R->R+1` adds the `r=R+1` rows and structural top-`t` rows.  On
(1.2), the tail has fourteen rows and again raises rank by four.  Thus
(3.4) fails over `Q` for this face as well.  A four-row literal defect basis
can be chosen with integral remaining decomposition, but the defect cells
must remain: unit cancellation into the old target is impossible.

### 3.4 Relation face

For `Q=beta V-alpha U`, use the unimodular coordinates `(X,Q)`.  The relation
differential is

```text
X^iQ^j -> X^iQ^(j+1).                                  (3.5)
```

Every nonzero Smith factor of (3.5) is one.  Its contraction commutes with
the tangent lowering.  A direct relation totalization therefore adds only
unit pairs and cannot by itself kill the extra factors in (1.3).

### 3.5 Constant and evaluation

The primitive constant row is

```text
E=e_(0,0,0).                                           (3.6)
```

For `(u0,j0,r0)=(3,0,0)`, the evaluation row is

```text
lambda[(t,j,r)]=3^t if (j,r)=(0,0), else 0.           (3.7)
```

It pairs with `E` to one.  The colour tail has no support in (3.7).  The
ordinary-jet tail has one formal `(j,r)=(0,0)` top-`t` coordinate, but that
row of the production matrix is structural zero.  Consequently

```text
lambda_tail B_colour=lambda_tail B_jet=0.             (3.8)
```

The new face defects lie in the evaluation kernel.  Therefore augmentation
does not prohibit a future repair; it merely does not supply one.

## 4. Minimal rational and Smith obstruction

At (1.2), the exact ranks are

```text
A:             16 x 18, rank_Q=14,
[A;B_colour]:  24 x 18, rank_Q=18,
[A;B_jet]:     30 x 18, rank_Q=18.                    (4.1)
```

A based contraction of a target face into the old rows would imply that its
rows lie in `row_Q(A)`.  The rank jumps in (4.1) contradict this before any
integral or metric estimate is considered.  At least four folded target
defect directions must be retained for each face.

Smith form strengthens this.  The number of even nonzero invariant factors
is one for `A` and three for either augmented map.  Equivalently,

```text
rank_F2(A)=13,
rank_F2([A;B_f])=15.                                  (4.2)
```

The augmented maps therefore have three two-primary cokernel classes in
their rational image, including at least two not present in the old packet.
Adding a direct unit contractible pair appends a Smith factor `1` and leaves
these counts unchanged.

This does not prove that no non-product corner can kill the classes.  It
proves that the already emitted unit relation and `R-S-C` contractions do
not contain such a corner.

## 5. Actual companion columns do not close the face

One might hope that adding the source direction dual to the target growth
creates a Schur contraction.  Test the literal synchronized blocks

```text
Phi_new=[[A,C],[B,D]].                                  (5.1)
```

For colour/mode and ordinary-jet/Euler synchronization on (1.2), the actual
new source block satisfies

```text
C=A Z                                                   (5.2)
```

with an integral `Z`.  But `B=YA` remains impossible over `Q`.  Restricting
any proposed target shear for (5.1) to the old columns would give precisely
that false equation.  Thus the actual derivative/mode companions do not
turn the four new target directions into contractible unit pairs.

This is the folded-target obstruction left after the local `R-S-C`
coherence has been cancelled.

## 6. First unavoidable localization denominators

At the row-saturated packet

```text
(q,M,E,R,B)=(1,3,3,1,3),                              (6.1)
```

the old map has full source rank `18`, so both tail row sets lie in its
rational row space.  Exact row-Hermite lifting gives the least common
denominators

```text
D_colour,min=6,             D_jet,min=24.             (6.2)
```

These are orders in `row_Q(A)/row_Z(A)`, not denominators of an arbitrary
solver.  Both have extra two-primary content and neither divides the existing
constant-line consumer index `3`.

There are therefore two legitimate strategies, neither currently complete:

```text
retain explicit defect cells: no row-shear denominator, but growing
                            target/metric defect must be controlled;
eliminate a saturated face: pay the exact denominator in (6.2).          (6.3)
```

The local unit `R-S-C` cancellation changes neither side of this tradeoff.
Stable integral colour/jet recurrences exist only after cutoff `ME-1`; their
known coefficient heights are supercritical under the current joint scaling.

## 7. Consequence for global D_N

The complete current ledger is

```text
linear relation face                  unit and contractible;
R-S-C Spencer coherence               unit and contractible;
multiplier/jet diagonal collar        boundary-supported;
colour folded face                    four rational defects + 2-primary data;
ordinary-jet folded face              four rational defects + 2-primary data;
constant/evaluation                   primitive and compatible;
typed corner killing folded defects   missing.
```

Hence `D_Spencer=1` is a genuine local theorem but cannot be promoted to
`D_N=1` or to a boundary-scale estimate.  The next supplier must emit one
evaluation-compatible non-product corner whose mod-two image hits the new
classes in (4.2), or retain those classes and prove their Smith and Gram cost
is subcritical after adjacent cancellation.

## 8. Status

```text
COMPLETE CURRENT FACE-OWNER LEDGER              EMITTED
RELATION AND R-S-C UNIT CANCELLATIONS           VERIFIED
COLOUR FACE RATIONAL CONTRACTION                REFUTED on first packet
ORDINARY-JET FACE RATIONAL CONTRACTION          REFUTED on first packet
MINIMAL RETAINED DEFECT RANK                    4 per face
NEW TWO-PRIMARY SMITH DIRECTIONS                AT LEAST 2
SYNCHRONIZED ACTUAL COMPANIONS CLOSE FACE       FALSE
EXACT SATURATED FACE DENOMINATORS               6 and 24
CONSTANT/EVALUATION COMPATIBILITY               VERIFIED
GLOBAL D_N BOUNDARY SCALE                       OPEN
FREA                                            OPEN
SCHANUEL                                        NOT CLAIMED
```

## 9. Checker

Run

```text
python computations/check_roy_linear_prime_folded_face_smith.py
```

The checker rebuilds every literal block from (2.1), verifies (4.1)--(4.2),
unit stability, synchronized companion failure, the exact denominators
(6.2), the primitive constant and evaluation identities, and the unit Smith
data of the relation and `R-S-C` complexes.
