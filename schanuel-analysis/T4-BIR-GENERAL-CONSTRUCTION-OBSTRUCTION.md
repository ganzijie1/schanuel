# T4/BIR arbitrary-prime construction and obstruction theorem

Date: 2026-11-25

## 1. Result

This note determines what can and cannot follow from the hypothesis that the
fixed rational relation ideal is prime.  It does not replace the conditional
BIR cancellation theorem.

The exact conclusion is:

```text
PRIMENESS_IMPLIES_BIR_1_TO_7=false
BIR_2_ABSTRACT_FINITE_RESOLUTION_EXISTS=true
BIR_2_ACTUAL_FILTERED_MACAULAY_RESOLUTION=not implied
BIR_3_STRICT_REES=not implied
BIR_5_PRIMITIVE_COMMON_BULK=not implied
BIR_7_CYCLIC_CONSUMER=independent extra diagram
ARBITRARY_FIXED_PRIME_APPLICABILITY=OPEN
```

The saturation and primitive-graded-piece obstructions already occur for the
principal prime

```text
p=(Y-2X^2) subset Z[X,Y].                            (1.1)
```

Thus generic freeness cannot repair the missing construction: the defect is
present at an explicitly identified finite window and prime `2`.

## 2. Saturation defect for a prime domain

The quotient in (1.1) is canonically

```text
Z[X,Y]/(Y-2X^2) ~= Z[X],                             (2.1)
```

so it is a torsion-free domain.  Let `F_s^raw` be the image of polynomials of
total degree at most `s`.  Then

```text
F_1^raw=<1,X,2X^2>,
F_1^sat=(Q F_1^raw) intersect Z[X]=<1,X,X^2>.        (2.2)
```

In the basis on the right, the raw-to-saturated inclusion is

```text
diag(1,1,2).                                         (2.3)
```

Consequently `F_1^sat/F_1^raw ~= Z/2Z`.  If the degree-zero module `C_0`
in BIR-2 is required to be the actual raw monomial window, its augmentation
cannot surject onto the BIR-1 target `F_1^sat`.  Therefore one must do one of
the following, and the choice must remain visible in the certificate:

1. prove `F_s^raw=F_s^sat` for every retained window;
2. add explicit saturation generators and compare the enlarged presentation
   to the original one; or
3. retain the finite saturation quotient as an endpoint factor.

An abstract choice `C_0=F_1^sat` proves no statement about the original Roy
matrix.

## 3. BIR-2: what is automatic and what is not

Every finite saturated target lattice is a finite free abelian group.  Given
any surjection from a finite free group onto it, the kernel is free because
`Z` is a PID.  Hence an abstract length-one exact sequence

```text
0 -> K_N -> C_0 -> R_N^sat -> 0                     (3.1)
```

always exists.

This observation does **not** construct BIR-2 for T4.  BIR-2 additionally
requires that `C_0`, its basis, its augmentation, and its lower modules are
the actual integral orbit--jet/Macaulay objects, are compatible with the
Roy filtration, and vary compatibly between adjacent windows.  Equation
(2.3) proves that even surjectivity can fail for the raw object.

For a fixed finite based complex, exact BIR-2 is decidable without generic
freeness: check `d_i d_(i+1)=0`, integral ranks, and the Smith lattices
`im(d_(i+1))=ker(d_i)`.  What remains missing is the production of those
actual matrices for every fixed relation prime with the required bounds.

## 4. BIR-3: strictness is separate from primeness

The same prime gives an obstruction to a stronger shortcut often used in
place of a strictness check.  In degree two,

```text
F_2^raw=<1,X,X^2,2X^3,4X^4>.                        (4.1)
```

The class of `X^2` in `F_2^raw/F_1^raw` is nonzero and is killed by `2`,
because `2X^2=Y` already lies in `F_1^raw`.  Thus the associated graded of
the raw degree filtration has `Z/2Z` torsion although the unfiltered quotient
is the domain `Z[X]`.

This proves:

```text
prime integral quotient + torsion-free total module
  does not imply
torsion-free or primitive associated-graded layers.   (4.2)
```

The torsion in (4.2) does not, by itself, prove that a chosen filtered map is
non-strict: a strict presentation may have a torsion associated-graded
cokernel.  It instead disproves any argument that derives integral Rees
flatness or primitive window inclusions merely from primeness of the total
quotient.

A separate elementary example shows why strictness is logically necessary
and why primeness of `H_0` cannot supply it.  The full complex
The full complex

```text
0 -> Z --(1,-1)^T--> Z^2 --(1,1)--> Z -> 0          (4.3)
```

is split exact.  At a filtered level take `F C_2=0`,
`F C_1=Z(1,-1)`, and `F C_0=0`.  This is a subcomplex, but its first homology
is `Z`.  Exactness of the total complex therefore does not survive a
non-strict truncation.

The minimal verifiable replacement for generic freeness is the literal
strictness identity at every retained level,

```text
d(F_s C_i)=im(d) intersect F_s C_(i-1),              (4.4)
```

together with forward closure of every retained basis cell.  Equivalently,
the proposed finite Rees complex must be checked degreewise over `Z`, not
only after tensoring with `Q` or localizing the Rees parameter.

## 5. BIR-5: the common bulk must be primitive and identical

The inclusions `2Z -> Z` and `Z -> Z` have the same rational image, but their
Smith factors are respectively `2` and `1`.  Replacing one by the other in
adjacent presentations leaves a determinant ratio `2`.  Hence a rational
common quotient or two abstractly isomorphic integral quotients do not give
the `Cone(id)` cancellation used by BIR-5.

For actual adjacent windows, BIR-5 is reduced to three finite checks:

1. both exceptional inclusions have only unit nonzero Smith factors;
2. deleting them leaves literally the same ordered bulk basis and the same
   differential matrices;
3. the quotient identifications commute with the augmentation and all four
   signed face maps.

The prime example (2.3) shows that a natural raw-to-saturated window
inclusion can fail to be primitive before any Spencer lift is considered.
It does not assert that this inclusion is already the particular exceptional
subcomplex occurring in BIR-5; that identification remains part of the
missing construction.

## 6. BIR-7 is an independent consumer diagram

An endpoint group killed by `2` says nothing about a cyclic constant
obstruction of order `3` unless a map between the two occurs in an exact
diagram.  Indeed every homomorphism `Z/2Z -> Z/3Z` is zero.  This is the
smallest counterexample to replacing BIR-7 by an ambient annihilator.

For T4 the required datum is the actual snake-lemma segment

```text
T_rel -> Z/a_N Z -> T_0 -> 0,                        (6.1)
```

formed from the same adjacent orbit--jet map whose constant line defines
`a_N`.  Once (6.1), `D_p^L T_rel=0`, and `D_0 T_0=0` are verified, the cyclic
bound `a_N | D_0 D_p^L` follows.  Neither primeness nor generic freeness
constructs (6.1).

## 7. A sufficient constructive package

The following package is sufficient and is strictly more concrete than
generic freeness.  Call it an **integral filtered adjacent package** for the
fixed prime.

### IFA-1. Saturation ledger

For every retained window, emit bases of `F_s^raw`, `F_s^sat`, the inclusion
matrix, and its Smith form.  Either all factors are units or the nonunit
quotient is inserted as a named endpoint group.

### IFA-2. One degreewise exact integral Rees resolution

Emit one infinite based filtered resolution whose finite forward-closed
windows are the actual orbit--jet modules.  For each retained degree, emit
integral kernel/image bases proving (4.4).  A rational Schreyer resolution
or a localized contraction is insufficient.

### IFA-3. Integral lower-filtered Roy lift

Emit the chain-comparison matrices for the full Roy operator, including
lower filtered corrections, with polynomial coefficient bounds and with the
same evaluation augmentation.  For the actual nonzero Schanuel relation
prime this must be an ambient non-tangent comparison, not a derivation of the
quotient: `T4-ROY-ORBIT-DIFFERENTIAL-PRIME-AUDIT.md` proves that simultaneous
tangency to all Roy axis directions is impossible.  Every conormal defect
must cancel in the literal common bulk or be retained in an evaluated
returned face.  The comparison must preserve the primitive constant class.

### IFA-4. Functorial adjacent window

Construct both adjacent presentations by deleting primitive coordinate
subcomplexes from the single object in IFA-2.  Their complement must be one
literally identical ordered based bulk.  This proves BIR-5 rather than
postulating it.

### IFA-5. Endpoint exact couple and constant consumer

Emit the signed four-face endpoint complex, its `D_p`-lowered filtration,
and the morphism of short exact sequences whose snake lemma is (6.1).

**Construction theorem.**  IFA-1--IFA-5 imply BIR-1--BIR-7.  More precisely,
IFA-1 supplies BIR-1 and records every saturation factor; IFA-2 supplies
BIR-2--BIR-3; IFA-3 supplies BIR-4; IFA-4 supplies BIR-5; and the endpoint
filtration plus snake segment in IFA-5 supply BIR-6--BIR-7.  The proof is
degreewise integral exactness, primitive `Cone(id)` cancellation, and the
Bockstein induction already proved in the conditional BIR theorem.

This is a reduction theorem, not a claim that IFA-1--IFA-5 have been
constructed for an arbitrary prime.  It identifies the minimum emitted data
that an implementation must provide and that exact computation can audit.

## 8. Exact checker and status

The script
`computations/t4_bir_general_obstruction_check.py` verifies over `Z`:

```text
raw degree-one saturation index                         2
associated-graded torsion                              Z/2Z
homology created by a non-strict truncation            rank 1
residual index from a nonprimitive common bulk         2
unrelated exponent-2 endpoint cannot bound Z/3Z        true
```

Therefore the conservative status is unchanged:

```text
BIR-1 PARTIAL
BIR-2 OPEN
BIR-3 OPEN
BIR-4 PARTIAL
BIR-5 OPEN
BIR-6 PARTIAL
BIR-7 OPEN
T4_ARBITRARY_FIXED_PRIME_FINITE_PLACE OPEN
```

What is now closed is the logical audit: no argument from primeness, finite
generation, generic freeness, or rational quasi-isomorphism alone can close
the missing interfaces.
