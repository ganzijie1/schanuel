# First finite actual MOHP prototype audit

Date: 2026-11-27

## 1. Verdict

The coordinate-prime selected polynomial

```text
P_*(Z,W)=1+2Z+3Z^2+(2-Z+Z^2)W
```

does emit a literal finite scale-translation packet, but the emitted data do
not complete a nonzero finite Marked Orbit Homotopy Pullback.  The first
obstruction occurs before a choice of an abstract homomorphism is allowed:
the symbol `U` has two different types.

In the production endpoint, `U` is a polynomial target coordinate and the
based target is

```text
Lambda_R=Z<1,U,U^2>.
```

In the spectral bridge, `S_U:P(Z,W)->P(Z+U,2W)` is an endomorphism of a
finite integral coefficient lattice only after `U=u` is fixed to a nonzero
integer.  The only literal comparison supplied by the production formulas is
therefore evaluation `ev_u:Lambda_R->Z`.  Applied to the displayed production
matrix it is the row

```text
[7,0,5,0,13-4u+9u^2,0,8+12u+6u^2,0].                 (1.1)
```

Because the first and third entries are `7` and `5`, (1.1) is surjective for
every integer `u`.  Hence its cokernel is zero.  The `Z/4` two-primary class
in `coker M(P_*)`, which depends on retaining all three coefficient rows,
has no nonzero image in this fixed-step specialization.  Declaring a new
map from that `Z/4` to `Z/2` would be a post-hoc abstract homomorphism, not
the based map induced by the selected polynomial.

There are two later, independent failures.  The actual degree `(A,B)=(2,1)`
orbit lattice needs confluent orders `k=0,1,2`, whereas the production source
labels contain only `k=0,1`.  Also, the order-two HNF edge still has no
labelled map to the orbit basis.  Thus neither `g` nor `f` required by MOHP
is presently a chain map between the declared based complexes.

```text
FINITE_ACTUAL_MOHP_PROTOTYPE: NOT_CONSTRUCTED
EARLIEST_OBSTRUCTION: POLYNOMIAL_U_COORDINATE_VS_FIXED_INTEGER_STEP
FIXED_STEP_PRODUCTION_COKERNEL: ZERO_FOR_EVERY_INTEGER_STEP
COMMON_MOD2_MARK_IMAGE: ZERO_OR_UNTYPED
POSTHOC_ABSTRACT_Z4_TO_Z2_MAP_ALLOWED: FALSE
SCHANUEL_PROVED: FALSE
```

## 2. The actual finite orbit lattice

Fix the ordered coefficient basis

```text
o=(1,Z,Z^2,W,ZW,Z^2W)
```

of `Lambda_O=Z[Z,W]_(deg_Z<=2,deg_W<=1)`.  At unit step the literal orbit
operator is

```text
S=
[1 1 1 0 0 0]
[0 1 2 0 0 0]
[0 0 1 0 0 0]
[0 0 0 2 2 2]
[0 0 0 0 2 4]
[0 0 0 0 0 2].                                      (2.1)
```

It satisfies

```text
minpoly(S)=(X-1)^3(X-2)^3.                            (2.2)
```

Thus `Lambda_O`, its displayed basis, and `S` are an actual integral
scale-translation object, not an object inferred from Smith factors.  Let

```text
L=partial_Z+W partial_W,
q_(m,k)=coordinates_o(S^m L^k P_*).
```

The production labels with multiplier `1` give exactly

```text
(m,k)=(0,0),(0,1),(1,0),(1,1).                        (2.3)
```

The labels with multiplier `V` are killed by the declared relation `(V)`;
they do not supply additional orbit vectors.  The four vectors in (2.3)
have rank four in `Lambda_O`.  If the missing labels `(0,2,1)` and
`(1,2,1)` are added, the six columns are

```text
[1 2 6 6 8  6]
[2 6 0 8 6  0]
[3 0 0 3 0  0]
[2 1 2 4 6 12]
[-1 1 3 2 6 10]
[1 1 1 2 2  2],                                     (2.4)
```

with determinant `216`.  This proves, for the selected polynomial itself,
that the absent `k=2` labels are precisely what completes the rational
orbit lattice.  It does not prove that theta lifting supplies those labels,
their integral saturation, or Roy smallness after projection.

```text
ACTUAL_UNIT_STEP_ORBIT_OPERATOR: EMITTED
ORBIT_MINIMAL_POLYNOMIAL: (X-1)^3(X-2)^3
EMITTED_PSTAR_CONFLUENT_PACKET_RANK: 4
REQUIRED_PSTAR_CONFLUENT_PACKET_RANK: 6
MISSING_SOURCE_LABELS: (0,2,1),(1,2,1)
THETA_CONFLUENT_MULTIPLICITY_SUPPLIER: OPEN
```

## 3. Why this does not yet define `g`

There is a useful literal formula

```text
(m,k,1) |-> q_(m,k),       (m,k,V) |-> 0               (3.1)
```

on the eight production source generators.  Formula (3.1) is only a based
source-module map.  The declared Roy complex has differential `M(P_*)` into
`Z<1,U,U^2>`, while the proposed orbit target uses a fixed-step coefficient
lattice.  No degree-zero map completing the chain square has been emitted.
After the natural evaluation map is inserted, Section 1 shows that its
finite cokernel and hence the desired nonzero common mark disappear.

Adding the two missing columns by hand would also violate MH-5: the current
Roy evaluation and metric were proved only for the emitted `k<=1` source
packet.  A valid `g` must therefore be supplied by an enlarged selected Roy
complex carrying `k=2`, together with its differential, evaluation, and
metric estimates.

```text
PSTAR_SOURCE_TO_ORBIT_VECTOR_FORMULA: EMITTED_FOR_K_LE_1
PSTAR_FULL_ROY_TO_ORBIT_CHAIN_MAP_g: NOT_EMITTED
ROY_EVALUATION_METRIC_FACTORS_THROUGH_g: NOT_PROVED
```

## 4. HNF order-two edge

Using the order-two HNF edge removes the exponent mismatch with the Roy
`Z/4` endpoint, but not the based-map problem.  Its generators are HNF
coefficient/path labels.  The orbit lattice uses monomial labels
`(j,r)` or the selected vectors `q_(m,k)`.  The corpus contains no formula

```text
HNF generator label |-> integral combination of q_(m,k)              (4.1)
```

and no square showing that (4.1) commutes with the two differentials.  Rank,
order two, or a matching mod-two character cannot determine (4.1).  Choosing
an isomorphism after Smith normalization is explicitly excluded by MH-3.

```text
HNF_ORDER2_REMOVES_EXPONENT_OBSTRUCTION: TRUE
HNF_TO_ACTUAL_ORBIT_LABELLED_MAP_f: NOT_EMITTED
HNF_ORBIT_CHAIN_SQUARE: NOT_CONSTRUCTED
FAILURE_REASON_IS_ONLY_RANK_OR_SMITH_MISMATCH: FALSE
```

## 5. CRC/WMTT does not repair the type mismatch

The CRC/WMTT object has a genuine based relation quotient and finite
two-primary cokernel, but it is a one-axis Macaulay endpoint.  Its source
again contains only the two nodes and two derivative orders used above; it
does not contain the missing `k=2` scale-eigen jets.  Its exact evaluation
at `(U,V)=(2,4)` lands in `Z` and sends the primitive constant certificate
to `1`; it is an evaluation functional, not a based identification of its
finite cokernel with a scale-translation orbit homology group.

Therefore the CRC/WMTT Smith factors cannot be substituted for `C_O`, and
they do not define either chain map in the MOHP diagram.

## 6. Minimal next supplier

A first nonzero finite actual prototype now needs the following literal
data under one selected-polynomial key:

```text
FiniteActualMOHP(P_*,u):
  orbit_basis       = (1,Z,Z^2,W,ZW,Z^2W);
  orbit_step        = S_u on that basis;
  roy_labels        = all (m,k,h), including k=2;
  roy_differential  = enlarged based production differential;
  g_1,g_0           = based matrices satisfying g_0 d_R=d_O g_1;
  hasse_labels      = HNF/REMBT labels with an explicit orbit dictionary;
  f_1,f_0           = based matrices satisfying f_0 d_H=d_O f_1;
  marks             = e_H,e_R with the same nonzero mod-two orbit image;
  analytic_fields   = Roy evaluation and metric factorizations through g.
```

The first construction task is not another Smith computation.  It is an
enlarged `k=2` production endpoint with a fixed-step specialization whose
finite mark survives, or an alternative integral orbit homology functor
that retains the three coefficient rows and is explicitly compatible with
`S_u`.

## 7. Reproduction

Run

```powershell
python computations/check_t4_first_finite_actual_mohp_prototype.py
```

The checker uses matrices of size at most `6 x 6`.  It verifies (1.1), its
surjectivity for symbolic integer step, the actual orbit matrix and minimal
polynomial, ranks four and six, determinant `216`, the exact missing labels,
and all report status fields.
