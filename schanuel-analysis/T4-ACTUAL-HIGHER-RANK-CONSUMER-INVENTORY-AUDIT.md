# T4 actual graded packet: higher-rank consumer inventory audit

Date: 2026-11-27

## 1. Verdict

The present Common--Roy/AFREC/T2/T4 corpus contains no same-object
higher-rank alternating consumer for the actual graded directions

```text
M_q z_s=3E_s,                 0<=s<=q.
```

This is an inventory no-go for the currently emitted maps, not a theorem
that no future consumer can exist.  The exact alternatives are:

```text
declared actual evaluation at u=3:       rank one;
T2 actual exterior chain:                line -> line -> scalar;
AFREC 53 -> 22 coefficient-chart map:    wrong source, target and labels;
multinode coefficient evaluation:        finite high rank, but a new
                                           resultant certificate with an
                                           unpaid/non-CommonRoy return;
uncontracted target coordinates E_s:     high rank, but no Roy-small
                                           arithmetic functional.
```

Consequently the growing Smith list `(3,...,3)` on the `E_s` packet cannot
currently be transported into either the rank-one CommonRoy integer `a_q=3`
or an already defined growing determinant integer.  The minimal possible
repair is a new same-object `GradedAlternatingRoyConsumer` record specified
in Section 7.

```text
EXISTING_SAME_OBJECT_HIGH_RANK_CONSUMER: NONE
SCALAR_EVALUATION_RANK_OBSTRUCTION: PROVED
AFREC_53_TO_22_DIRECT_USE: NOT_TYPED_AND_IMPOSSIBLE_LABEL_PRESERVING
T2_EXTERIOR_CHAIN_CONSUMER_RANK: ONE
MULTINODE_HIGH_RANK_LINEAR_ALGEBRA: PROVED
MULTINODE_COMMONROY_RESULTANT_CONSUMER: OPEN
MINIMAL_NEW_INTERFACE: GradedAlternatingRoyConsumer
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The common input packet

Let

```text
Z_r=<z_0,...,z_(r-1)>,       Y_r=<E_0,...,E_(r-1)>.
```

In the literal labelled T4 endpoint, the map `Z_r -> Y_r` is `3I_r`.
Thus it has Smith list `(3,...,3)`, determinant `3^r`, and nonzero top
exterior power.  This is the only growing alternating packet under review.
Any alleged consumer must receive these exact target labels, not an abstract
free lattice of the same rank.

The distinguished constant line is only `Z E_0`, and

```text
M_q(Z_(q+1)) intersect Q E_0=3 Z E_0.
```

Therefore its rank-one returned integer remains `a_q=3`; `3^r` is the
determinant of a different rank-`r` restriction.

## 3. Declared scalar evaluation and conormal rows

The actual coefficient evaluation is

```text
lambda_3(E_s)=3^s,
lambda_3 M_q[z_0 ... z_(r-1)]=[3,3^2,...,3^r].
```

Its Smith list is `(3)` and its exterior powers of degree at least two are
zero.  Any consumer which factors through `lambda_3` has rank at most one,
independently of source preprocessing, conormal role changes, target shears,
or random linear combinations.

The many conormal/four-face rows do not evade this statement.  Before
evaluation they are coordinate rows of a chain target.  Projection onto the
`E_s` coordinates is indeed high rank and merely recovers `3I_r`; it is not
an arithmetic evaluation and no theorem makes all its coordinates Roy-small.
After the declared evaluation, the conormal packet lands in `Cone(3)` and
again has one scalar degree-zero consumer.  The torsion target `Z/3` cannot
map nontrivially into the free rank-45 T2 lattice.

## 4. Why the AFREC `53 -> 22` chart is not the consumer

The AFREC packet is

```text
Phi_chart: Z^53 -> Z^22,
rank(Phi_chart)=18,
Smith=(1,1,1,3,3,3,3,3,9,9,9,9,9,18,54,54,54,54).
```

Its source labels index four-fold maximal-minor charts, and its target labels
are degree-four coefficient monomials.  Neither side contains the production
labels `(s,m,k)`, the conormal/four-face roles, or the target labels `E_s`.
Selecting a coefficient vector specializes it to a `1 x 53` row of chart
values, not to a map from `Y_r`.

Moreover, deleting any one of its 22 labelled target coordinates preserves
rank 18.  Hence it has no labelled adjacent constant row, whereas the T4
endpoint has the exact rank drop attached to `E_0`.  The already proved
fixed-packet no-go therefore forbids a label-preserving same-object map which
identifies the constant row and row deletion.  Its fixed rank 18 also cannot
receive a growing family with `r>18`.  These are type and label obstructions,
not mere rank matching.

## 5. Why the T2 exterior orbit is not a growing consumer

The actual typed T2 exterior chain is

```text
det S_top(B) -> wedge^4 Q^10 -> wedge^2 Q^10
             -> ... -> wedge^2 Q^10 ->[beta_B] Q.
```

Its source is the one-dimensional determinant line `det S_top(B)`.  When
nonzero, every successive image used by the metric telescope is again one
line, and `beta_B` returns one scalar `Delta_B`.  The ambient spaces have
dimensions 210 and 45, but ambient dimension is not consumer rank.  No based
map from `Y_r` to `det S_top(B)` or to independent T2 image lines is emitted.

Thus the T2 chain can potentially control one determinant-line orbit; it
does not consume the `q+1` independent `E_s`.  The open weighted T2--T4
bridge remains necessary even for that one line.

## 6. Multinode evaluation is the only emitted high-rank candidate

For distinct integer nodes `tau_0,...,tau_(r-1)`, stacking literal
coefficient-evaluation rows gives

```text
Lambda_tau M_q[z_0 ... z_(r-1)]=3V_tau,
det(3V_tau)=3^r product_(i<j)(tau_j-tau_i).
```

This is a genuine high-rank alternating matrix on the exact `E_s` labels.
It is therefore the unique existing construction which passes the first
typing test.  It fails the current Common--Roy consumer contract in two
subsequent fields:

1. only the single node `tau=3` is declared in the same relation-descended
   Roy-small box; no theorem admits a growing set of distinct nodes there;
2. returning from values to coefficient directions costs `det V_tau`, while
   retaining the determinant produces a new rank-`r` resultant integer, not
   the original `a_q=3`.

For geometric nodes `tau_i=3*2^i`, the full family has raw height exponents
`3s1=99/50` and `t0+s1=93/50`, both larger than `u=27/20`.  A thinner family
must satisfy `rho<3/20` even before relation descent, weighted metric and net
gain.  Random node selection can improve conditioning or avoid a vanishing
minor, but it does not supply either missing field and cannot remove the
Vandermonde return identity.

## 7. Minimal viable interface

A future provider may change the final product-formula consumer, but it must
emit one record on the same actual endpoint:

```text
GradedAlternatingRoyConsumer(N,p,q,r):
  endpoint_key       the selected Roy vector p_N, relation prime p and
                     literal T4 endpoint M_q under one object key;
  packet             primitive based z_s,E_s with M_q z_s=3E_s;
  consumer_lattices  free based A_q,B_q of rank r;
  consumer_map       C_q:Y_r -> A_q with det(C_q[E_0...E_(r-1)]) != 0;
  analytic_rows      every row of C_q is the same relation-descended
                     multiplier/jet evaluation used in Roy smallness;
  alternating_value  A_q^cert=det(C_q M_q|Z_r) in Z\{0};
  smith_owner        exact content/SNF of C_q M_q|Z_r and one owner for
                     every finite index;
  return_map         based comparison to the declared endpoint, with its
                     determinant/resultant denominator charged exactly once;
  weighted_map       based pullback into the actual T2 source and a positive
                     Gram on the same r-dimensional alternating object;
  height_bound       log heights of C_q, its required inverse/adjugate,
                     relation descent and weighted comparison are o(N^u)
                     after cancellation, not separately guessed;
  smallness_bound    an r-row determinant/Hadamard small-value estimate on
                     those exact analytic rows;
  net_inequality     finite valuation gain minus return, metric and height
                     charges is strictly positive on one admissible r(N).
```

The determinant certificate `A_q^cert` is a new integer and needs its own
product-formula proof.  No map can both preserve rank `r>=2` and identify it
with the old rank-one ideal generator `a_q=3`.  The interface therefore does
not pretend that simulated multiplicity powers the existing constant; it
builds an explicitly different alternating consumer and accounts for the
comparison.

## 8. Scope

The audit proves a strict no-go for using any currently emitted scalar,
AFREC-chart, T2-line, or conormal-coordinate consumer as though it already
accepted the growing packet.  It leaves precisely one constructive route:
complete the multinode/resultant interface above or construct another
same-object rank-growing evaluation with better height.  Probabilistic
selection is useful only inside that typed interface.

Run:

```powershell
python computations/check_t4_actual_higher_rank_consumer_inventory.py
```

