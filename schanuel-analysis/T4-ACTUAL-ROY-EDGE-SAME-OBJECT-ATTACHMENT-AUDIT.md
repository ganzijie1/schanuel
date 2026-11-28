# T4 actual Roy edge same-object attachment audit

## 0. Outcome

Neither of the two finite edge successes currently attaches to an emitted
actual two-variable Roy evaluation section on the same object.

The natural derivative success

```text
(q,B,T,p)=(15,7,47,2) -> (14,7,46,2)               (0.1)
```

has actual marked groups `Z/16` at both ends and an isomorphism between
them.  Every finite Roy/CommonRoy endpoint currently emitted has 2-primary
exponent at most four, or is still a free target before the missing Roy
attachment.  Thus a post-quotient strict attachment of the full order-16
mark is impossible for these concrete records.

The varying-`(q,T)` HNF rank-one success has only an order-two mark, so this
exponent obstruction disappears.  But its selected coordinates `e_11` and
`e_9` are deterministic HNF coordinates without Roy production labels.
None of the four audited files emits the based source and target maps needed
to identify those coordinates with an actual Roy evaluation section.

This is an owner/label obstruction supported by exact exponent calculations,
not a claim based only on dimensions or abstract Smith isomorphisms.

## 1. Required commuting square

For an edge correspondence

```text
tau:(R_source,e_source)->(R_target,e_target),         (1.1)
```

an actual Roy same-object attachment must emit labelled maps

```text
alpha_source:R_source,pre -> S_source^Roy,
alpha_target:R_target,pre -> S_target^Roy,
beta_source:L_source,edge -> L_source^Roy,sat,
beta_target:L_target,edge -> L_target^Roy,sat         (1.2)
```

and literal squares

```text
beta_target tau = tau_Roy beta_source,
M_target(p_target) alpha_target
  = beta_target M_edge,target,
M_source(p_source) alpha_source
  = beta_source M_edge,source.                       (1.3)
```

They must also satisfy

```text
alpha_source(e_source)=e_source^Roy,
alpha_target(e_target)=e_target^Roy,
epsilon_target beta_target tau
 =epsilon_source beta_source                         (1.4)
```

with the same selected coefficient vectors and the same saturated target
bases used by the Roy-small estimate.  If the source ranks differ, based
complements and their primitive exterior volumes are part of (1.2); arbitrary
padding is not allowed.

None of the maps in (1.2) is supplied by a rank equality, a Smith
isomorphism, or a choice made after seeing the terminal line.

## 2. Derivative positive pair

The exact derivative audit constructs Hasse/global lattices, their
`Delta`-stable relation closures, and the ordinary derivative map.  For
(0.1), it proves

```text
H_source,(2)=H_target,(2)=Z/16,
D:H_source,(2)->H_target,(2) is an isomorphism,
chi_target D=chi_source mod 2.                       (2.1)
```

This is a genuine finite edge success.  It does not contain a Roy
coefficient vector, a production label set, or a two-variable evaluation
map.

### 2.1 CommonRoy finite subrecord

The q=2 CommonRoy endpoint is

```text
G_CR=(Z/4 x Z/2)^5,        exponent(G_CR)=4.         (2.2)
```

Its ten active Walsh characters and its `Z^12 -> Z^10` active quotient are
on one finite metric object.  But an order-16 marked cycle cannot inject
into (2.2), and any homomorphism from `Z/16` to the free active quotient
`Z^10` is zero.  Reducing the derivative mark modulo two would discard the
full cyclic Fitting staircase and is not strict transport of (2.1).

Independently, this CommonRoy record declares its labelled Kummer/logarithm
attachment and analytic evaluation field open.

### 2.2 CRC/WMTT finite object

For the exact reduced matrix

```text
Phi_W:Z^8->Z^7,                                     (2.3)
```

the Smith factors are

```text
(1,1,1,1,2,6,132).                                  (2.4)
```

Hence its cokernel has

```text
coker(Phi_W)_(2)=Z/2 direct-sum Z/2 direct-sum Z/4, (2.5)
```

again of exponent four.  The primitive constant certificate and the
evaluation identity at `(U,V)=(2,4)` are on this same object, but (2.5)
cannot own the order-16 derivative mark.

Moreover, the checker explicitly does not prove Roy smallness for this
evaluation or identify its Euclidean Gram with the actual T2 metric.

### 2.3 Coefficient-functorial production endpoint

For the emitted coordinate-prime specialization `P_*`, the map

```text
M(P_*):Z^8->Z^3                                      (2.6)
```

has Smith factors

```text
(1,1,132),                                           (2.7)
```

so its finite 2-primary cokernel is only `Z/4`.  More importantly, the
general compiler has not emitted the arbitrary-prime saturated normal-form
map `rho_N`, the complete Roy source labels, and the selected `p_N` under
one object key.  Formula functoriality alone does not instantiate (1.2).

### 2.4 AFREC chart packet

The AFREC packet is a coefficient-chart map `Z^53->Z^22` of rank 18.  Every
labelled coordinate deletion still has rank 18, so it has no labelled
adjacent constant row.  Its selected-coefficient specialization is a
`1 x 53` row of chart values, not a column map from a Roy production source
to a saturated endpoint.  It cannot supply (1.2)--(1.4).

Thus all four concrete post-quotient routes for (0.1) fail before an actual
Roy commuting square is formed.

## 3. HNF rank-one edge success

The finite varying-parameter correspondence has

```text
A=e_9 e_11^t:Z^22->Z^27,
A X_source=X_target C,
A e_11=e_9.                                         (3.1)
```

Its marked image is one-dimensional over `F_2`, so groups such as (2.2)
contain abstract order-two lines of the correct size.  This does not produce
a same-object square:

1. `e_11` and `e_9` label HNF rows of Hasse difference-image lattices, not
   multiplier/orbit-jet/four-face columns;
2. the CommonRoy `Z^12` source and ten Walsh rows have internal q=2 corner
   labels, but no based map from the `22` or `27` HNF coordinates;
3. the CRC source `Z^8` has orbit-jet prototype columns and a genuine finite
   evaluation, but no identification with (3.1) and no Roy-small estimate;
4. the production compiler explains how a selected `p_N` would create the
   correct tensor, but the required `rho_N,T_N` and object binding are open.

An arbitrary rank-one homomorphism can send the order-two HNF mark to one
Walsh line or to the CRC constant certificate.  Such a map is selected after
forgetting both label systems and does not commute with the emitted
production/evaluation maps.  It is therefore exactly the kind of abstract
Smith-level identification excluded by the same-object requirement.

## 4. Earliest missing fields

The smallest possible completion is not another finite rank computation.
It must add, under one object key:

```text
1. actual selected Roy coefficient vector p_N;
2. complete labelled Roy source basis;
3. integral saturated normal-form map rho_N and tensor T_N;
4. contraction M_N(p_N) with labelled constant row;
5. based alpha maps from the Hasse edge prequotients;
6. based beta maps to the same saturated Roy targets;
7. derivative/lowering and evaluation commuting identities (1.3)-(1.4);
8. controlled complements if the ranks differ;
9. the actual Roy-small and CommonRoy metric estimate on that object.
```

The coefficient-functorial compiler supplies the formula once fields 1--3
exist.  It does not supply those fields for the relation owner used by the
edge construction.

## 5. Verdict

```text
DERIVATIVE_EDGE_Z16_STRICT_TRANSPORT: PROVED_FINITE
COMMONROY_ENDPOINT_CAN_OWN_Z16_MARK: FALSE
CRC_WMTT_COKERNEL_CAN_OWN_Z16_MARK: FALSE
COORDINATE_PRODUCTION_COKERNEL_CAN_OWN_Z16_MARK: FALSE
AFREC_HAS_LABELLED_ADJACENT_CONSTANT_ROW: FALSE
HNF_ORDER2_MARK_HAS_ABSTRACT_FINITE_TARGETS: TRUE
HNF_TO_ACTUAL_ROY_LABELLED_ALPHA_MAP: NOT_EMITTED
EDGE_TO_ROY_SATURATED_BETA_MAP: NOT_EMITTED
ACTUAL_TWO_VARIABLE_ROY_EVALUATION_COMMUTING_SQUARE: NOT_CONSTRUCTED
FAILURE_REASON_IS_ONLY_DIMENSION_OR_SMITH_MISMATCH: FALSE
SCHANUEL_PROVED: FALSE
```

## 6. Reproduction

```powershell
python computations/check_t4_actual_roy_edge_same_object_attachment.py
```
