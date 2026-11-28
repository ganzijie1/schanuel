# Relative node-adjunction actual orbit-edge audit

Date: 2026-11-27

## 1. Verdict

For the selected polynomial

```text
P_*(Z,W)=1+2Z+3Z^2+(2-Z+Z^2)W
```

the relative unit-step calculus does produce a nonzero finite actual orbit
edge.  It is not the cokernel of evaluation at a fixed value of the
production coordinate.  It is the quotient cone obtained when the node set
is enlarged from `{0}` to `{0,1}`, with jets `k=0,1,2`, after saturating each
raw orbit lattice in its own rational span.

At the unit chart `U=1` the relative edge has a `3 x 3` differential with

```text
Smith(d_O)=(1,2,108),
H_1(C_O)=0,
H_0(C_O)=Z/2 direct-sum Z/108,
H_0(C_O)[2-infinity]=Z/2 direct-sum Z/4.                (1.1)
```

Two literal coefficient characters distinguish the two primary factors.
The coefficient-of-`Z` parity character detects an exact order-two class
`9[Z]`.  The parity of the sum of the `ZW` and `Z^2W` coefficients detects
an order-four class `[ZW]` and lifts to a mod-four character.  Thus this is a
genuine candidate target for an order-two HNF mark.

The selected-polynomial production projection `g` and an intrinsic cyclic
order-two Hasse presentation `f_rel` are emitted as exact based chain maps.
However, the existing REMBT HNF order-two generator still has no source-label
dictionary to `f_rel`, and the required `k=2` Roy analytic estimates were
never emitted.  Therefore the finite algebraic MOHP target is constructed,
but MH-5 and the attachment of the previously audited HNF owner remain open.

```text
RELATIVE_NODE_ADJUNCTION_ORBIT_EDGE: CONSTRUCTED
UNIT_STEP_RELATIVE_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_108
UNIT_STEP_TWO_PRIMARY_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_4
NONZERO_MOD2_TERMINAL_MARK: TRUE
FINITE_ALGEBRAIC_PRODUCTION_CHAIN_MAP_g: CONSTRUCTED
INTRINSIC_ORDER2_HASSE_CHAIN_MAP_f_rel: CONSTRUCTED
EXISTING_HNF_ORDER2_LABELLED_MAP_f: NOT_EMITTED
K2_ROY_ANALYTIC_OWNER: MISSING
ADMISSIBLE_ANALYTIC_MOHP: NOT_YET_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. Raw and saturated lattices

Work first over `R=Z[U,V]`; the matrices below are independent of `V`, but
retaining `V` keeps the literal Roy node formula.  Put

```text
Lambda=R<1,Z,Z^2,W,ZW,Z^2W>,
q_(m,k)=S_U^m L^k P_*.
```

For the old node set `{0}`, the raw lattice is

```text
L_0^raw=span_R(q_(0,0),q_(0,1),q_(0,2)),

M_0=
[ 1 2 6]
[ 2 6 0]
[ 3 0 0]
[ 2 1 2]
[-1 1 3]
[ 1 1 1].                                             (2.1)
```

The columns of `M_0` have the following unimodular completion:

```text
C_0=[M_0 | c_4 c_5 c_6]
   =
[ 1 2 6 -55 3 0]
[ 2 6 0 -165 0 0]
[ 3 0 0  53 0 0]
[ 2 1 2   0 1 0]
[-1 1 3   0 2 0]
[ 1 1 1   0 0 1],        det C_0=-1.                 (2.2)
```

Consequently `L_0^raw` is already saturated:

```text
L_0^sat=(K span L_0^raw) intersect Lambda=L_0^raw,
K=Q(U,V).                                             (2.3)
```

For the enlarged node set, let

```text
M_01(U)=[M_0 | M_1(U)],
M_1(U)=(q_(1,0),q_(1,1),q_(1,2)).                    (2.4)
```

In the declared coefficient basis,

```text
M_1(U)=
[3U^2+2U+1   6U+2             6]
[6U+2        6                0]
[3            0                0]
[2U^2-2U+4   2U^2+2U+2       2U^2+6U+4]
[4U-2        4U+2             4U+6]
[2            2                2].                    (2.5)
```

Its determinant is

```text
det M_01(U)=-216(U^4-12U^3+12U^2-2),                 (2.6)
```

which is nonzero in `R`.  Hence `M_01` has full rank over `K`, and its
rational saturation is the entire ambient lattice:

```text
L_01^sat=Lambda.                                     (2.7)
```

The coordinate-prime multiplier labels `(m,k,V)` reduce to zero modulo
`(V)`.  The six active labels in (2.4) are exactly the multiplier-`1`
quotient, not a newly selected polynomial.

## 3. Relative cone

Use the two-term raw-to-saturated complexes in degrees `1,0`:

```text
C_0  =[R^3 --M_0--> L_0^sat],
C_01 =[R^6 --M_01-> Lambda].                          (3.1)
```

In the basis (2.1) of `L_0^sat`, the first differential is the identity, so
`C_0` is contractible.  The inclusions on labelled node generators and on
coefficient lattices form a literal chain map `C_0->C_01`.  Define

```text
C_O=C_01/C_0.                                        (3.2)
```

Let `Q` be the quotient-coordinate map obtained from the inverse of the
unimodular completion (2.2):

```text
Q=
[-18  -3  -28    54 0 0]
[1943 324 3025 -5832 2 0]
[1272 212 1980 -3818 1 1],       Q M_0=0.             (3.3)
```

Then (3.2) is the explicit perfect complex

```text
C_O: R^3 --B(U)=Q M_1(U)--> R^3.                     (3.4)
```

Its determinant is

```text
det B(U)=216(U^4-12U^3+12U^2-2).                     (3.5)
```

Thus `H_1(C_O)=0` over `R`, while `H_0(C_O)=coker B(U)` is a nonzero torsion
`R`-module supported on the actual orbit determinant.  At `U=1`,

```text
B(1)=
[0  162    540]
[1 -17492 -58306]
[0 -11452 -38172],                                   (3.6)
```

and (1.1) follows by exact Smith reduction.  This relative homology survives
although the old vertex complex is acyclic; it records the failure of the
new raw six-column packet to equal its full saturation.

## 4. Terminal characters and labelled marks

Write `e_Z,e_ZW` for the labelled ambient coefficient vectors in `Lambda`.
The two mod-two rows

```text
chi_2=(0,1,0,0,0,0),
chi_4=(0,0,0,0,1,1)                                  (4.1)
```

annihilate all six columns of `M_01(1)` modulo two, so they descend to
terminal characters on `H_0(C_O)`.  They have different integral behavior:

```text
chi_2 has no lift annihilating M_01(1) modulo 4;
chi_4 lifts to (0,0,0,2,1,1) modulo 4.                (4.2)
```

Therefore `chi_2` is the character of the direct `Z/2` factor and `chi_4`
detects the `Z/4` factor.  Explicit labelled representatives and boundary
certificates are

```text
e_2=9 e_Z,
2e_2=M_01(1)(-2,-2,-4,2,3,-1)^t,
chi_2(e_2)=1 mod 2;                                  (4.3)

e_4=e_ZW,
4e_4=M_01(1)(-6,4,4,6,-10,3)^t,
chi_4(e_4)=1 mod 2.                                  (4.4)
```

The inverse matrix confirms that the orders are exactly two and four.  In
particular, (4.3) supplies the requested nonzero common mod-two target for an
order-two HNF mark without choosing an abstract homomorphism after Smith
normalization.

```text
ORDER2_LABELLED_ORBIT_MARK: 9*[Z]
ORDER2_TERMINAL_CHARACTER: coefficient_of_Z_mod_2
ORDER4_LABELLED_ORBIT_MARK: [ZW]
ORDER4_TERMINAL_CHARACTER: coefficient_of_ZW_plus_Z2W_mod_2
ORDER4_CHARACTER_LIFTS_MOD4: TRUE
```

## 5. Production chain map `g`

Let the enlarged algebraic selected-production complex be

```text
C_R^alg: Z^6 --M_01(1)--> Z^6,                       (5.1)
```

with source labels ordered

```text
(0,0,1),(0,1,1),(0,2,1),(1,0,1),(1,1,1),(1,2,1).
```

The canonical projection to the relative cone is

```text
g_1=[0_(3x3) | I_3],       g_0=Q.                    (5.2)
```

Using (3.3),

```text
B(1)g_1=Q M_01(1)=g_0 M_01(1).                       (5.3)
```

This is a based chain square induced by the literal node dictionary
`(m,k)->S_U^m L^kP_*`.  It is not inferred from the Smith group.

The algebraic map does not yet satisfy the analytic part of MH-5.  Existing
Roy estimates and the previous coordinate-prime endpoint emitted only
`k=0,1`; the two source labels `(0,2,1)` and `(1,2,1)` have no same-selected-
polynomial smallness or metric owner in the corpus.

## 6. Hasse chain map `f_rel` and the remaining HNF gap

The exact order-two class (4.3) gives a non-arbitrary cyclic Hasse
presentation

```text
C_H^rel: Z --2--> Z,                                  (6.1)
```

whose degree-zero generator is labelled by the normalized-unit-chart
terminal coefficient and maps to `e_2`.  In quotient coordinates put

```text
f_0(1)=9Qe_Z=(-27,2916,1908)^t,
f_1(1)=(2,3,-1)^t.                                   (6.2)
```

The last three entries in the boundary certificate (4.3) give

```text
B(1)f_1=2f_0.                                        (6.3)
```

Thus `f_rel:C_H^rel->C_O` is a literal integral chain map, and its marked
degree-zero class has nonzero `chi_2` image.  This constructs a finite actual
Hasse-to-orbit square for the cyclic presentation extracted from the orbit
edge itself.

It does not yet identify the previously computed REMBT HNF order-two edge
with (6.1).  That edge's generator is still recorded only in HNF/path
coordinates.  No existing file emits its expression as the normalized
unit-chart coefficient label used in (6.2).  Equality of orders and terminal
characters is necessary but cannot replace this missing based dictionary.

```text
RELATIVE_CYCLIC_HASSE_SQUARE_COMMUTES: TRUE
RELATIVE_HASSE_MARK_IMAGE_NONZERO_MOD2: TRUE
OLD_HNF_GENERATOR_EQUALS_9Z_ORBIT_CLASS: NOT_PROVED
OLD_HNF_TO_RELATIVE_ORBIT_BASED_DICTIONARY: NOT_EMITTED
```

## 7. Earliest remaining obstruction

The relative construction repairs the former `U`-type mismatch and the
naive-cokernel collapse.  The first remaining obstruction to an admissible
MOHP is now analytic, not finite algebraic:

```text
the source labels (0,2,1) and (1,2,1) used by M_01 and g
have no Roy smallness/metric theorem under the selected P_* key.          (7.1)
```

If one asks specifically to attach the old HNF order-two owner rather than
the intrinsic presentation (6.1), there is an additional independent label
obstruction: its generator-to-`9[Z]` map has not been emitted.

## 8. Reproduction

Run

```powershell
python computations/check_t4_relative_node_adjunction_actual_orbit_edge.py
```

The checker uses matrices of size at most `6 x 6`.  It verifies raw and
saturated lattices, the relative quotient differential, symbolic
determinants, unit-step Smith factors, both terminal characters and their
mod-four lifting behavior, exact orders and boundary certificates, and the
chain equations for `g` and `f_rel`.
