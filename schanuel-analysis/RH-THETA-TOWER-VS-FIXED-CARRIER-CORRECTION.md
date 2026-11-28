# RH theta tower versus fixed-carrier theta: gate correction

Date: 2026-11-27

## 1. Verdict

The recent `q=1` searches tested a legitimate but strictly stronger model of
simulated multiplicity:

```text
one primitive rank-two carrier
  --Theta--> the same carrier
  --primitive return--> the same endpoint.                 (1.1)
```

In that cyclic model a nonunit Smith diagonal must survive saturation and the
return cost.  The Bockstein, Frobenius, Dwork, Hasse, Cartier, Witt, Nygaard
and Kummer audits show that no current operator does so.

The RH theta mechanism is not of type (1.1).  It is a tower

```text
M_0 --K_1--> M_1 --K_2--> ... --K_m--> M_m
                                      --B_u--> P,           (1.2)
```

where the `M_j` are integral automorphic lattices on different definite
unitary groups.  Each lift contributes a proved coefficientwise divisibility
after its own phase, digit, stabilizer and exchange costs.  The proof never
inverts the matrix that created that divisibility.  It keeps a high-rank
terminal period lattice `P` and compares slopes through a nearly tight family
of maps `B_u`.

Therefore:

1. the fixed-carrier no-go results remain valid for cyclic implementations;
2. they do not rule out an RH-style tower implementation;
3. a nonunit endomorphism of the `q=1` Gamma quotient is not a necessary
   condition for an RH-style Schanuel proof;
4. the replacement gate is a growing integral tower, an exact prefix
   intertwiner, a high-rank common period consumer and a two-sided slope
   comparison on the same labelled relation object.

No such tower has yet been constructed for an arbitrary algebraic
exponential relation.  This correction changes the next search target; it
does not prove Schanuel.

```text
FIXED_CARRIER_POST_SMITH_TEST: VALID_FOR_CYCLIC_MODEL_ONLY
RH_MULTIPLICITY_OBJECT: GROWING_INTEGRAL_THETA_TOWER
RH_STAGEWISE_GAIN: COEFFICIENTWISE_DIVISIBILITY_AFTER_EXPLICIT_COSTS
RH_RETURN_BY_INVERSE: FALSE
RH_TERMINAL_CONSUMER: HIGH_RANK_PERIOD_LATTICE
RH_GLOBAL_COMPARISON: NEARLY_TIGHT_FRAME_PLUS_SLOPE_SQUEEZE
Q1_NONUNIT_ENDOMORPHISM_NECESSARY_FOR_RH_STYLE_TRANSFER: FALSE
SCHANUEL_GROWING_ALGEBRAIC_CARRIER: CONSTRUCTED
SCHANUEL_GROWING_THETA_TOWER: NOT_CONSTRUCTED
COMMONROY_HIGH_RANK_PERIOD_LATTICE: NOT_CONSTRUCTED
COMMONROY_NEARLY_TIGHT_FRAME: NOT_CONSTRUCTED
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. What is actually repeated in RH

The readable reconstruction describes an `m`-fold composite of theta lifts.
At an inert prime, a height-two CM formal group forces divisibility of the
Taylor coefficients used to express the lift periods.  A determinantal
differential symbol extracts factorials, and its alternating capacity bounds
prevent a direction or column from being charged repeatedly.

For one layer and place, the ledger has the schematic form

```text
ordinary gain A_v,
enhanced gain B_v,
exchange price P_v,
finite stabilizer loss d_j.                            (2.1)
```

An exact integral prefix identity is used:

```text
Z_(v,b) K^[b] = p^P_v(b) K^[b] y_v.                  (2.2)
```

Here `Z_(v,b)` is integral on the output lattice and `y_v` preserves the
input lattice.  Only the displayed scalar is divided, and its valuation is
subtracted at that layer.  The optimal credited contribution is

```text
max(B_v(b)-P_v(b), A_v(b)).                           (2.3)
```

This is categorically different from forming an evaluation matrix, counting
its determinant as gain and then paying the determinant of its inverse.

The accumulated exponent is implemented by rescaling a source sublattice:

```text
N_u=(product_lambda p_lambda^(-floor(e_lambda g(u,lambda))))
    * M_u,ram.                                         (2.4)
```

The period map sends this rescaled lattice integrally into one common target
`P`.  Thus the gain is an arithmetic-degree increase of an actual lattice,
not the Smith invariant of a self-map of one fixed finite carrier.

## 3. The global owner of the gain

The RH argument combines four inequalities:

```text
Loss:  ASK - Ga <= Lo,
Gain:  mu(M_u)+Ga+Fo-Ee-Lo_5 <= mu(N_u),
Slope: mean_u(mu(N_u)-h_u)-frame_error <= mu(P),
Div:   mu(P)+h_u-Fo <= period_upper_bound.             (3.1)
```

The correction `Fo` occurs with opposite signs and cancels.  The non-small
`Ee` term is cancelled by a separately proved comparison, not discarded.
The nearly tight frame is essential: it promotes many source maps into a
lower bound for the slope of the whole target `P`, rather than only its
maximal-slope line.

The terminal object is therefore not a scalar evaluation.  It remains a
high-rank metrized period lattice until after the determinant and product-
formula comparison.  This explains why collapsing the T4 packet to the
single node-three row destroys the mechanism even when the preceding graded
packet has high rank.

## 4. Consequences for the current Schanuel route

### 4.1 Results that remain decisive

The following no-go results are unaffected:

- a scalar Gamma readout cannot own higher exterior multiplicity;
- the `{3,6}` Vandermonde inverse pays its own resultant;
- `M(2)` and the diagonal Kummer envelope have zero F/V corrected gain;
- a mapping cylinder cannot manufacture Kummer extension data;
- the `B=5` literal T2 bottom return has exact index 72;
- Gamma, T4 and T2 labels still lack a common geometric comparison.

They show that the existing finite endpoint is not the terminal period
lattice required by (1.2).

### 4.2 Condition that is no longer mandatory

Gate I must not require every RH-style route to first construct a nonunit
endomorphism `Theta_1` of the fixed `q=1` Gamma carrier.  Such an operator is
necessary only for the cyclic model (1.1).  An RH-style route may instead
use different integral carriers at successive levels, provided all labels
and metrics reach one common terminal period object and every cost is
accounted for in (3.1).

### 4.3 New minimal provider

The appropriate record is `CommonRoyThetaTowerFrame` with these fields:

1. a sequence of labelled integral lattices `M_0,...,M_m` for a growing
   `m`, not copies declared by name;
2. actual integral kernels `K_j:M_(j-1)->M_j` preserving the selected
   algebraic exponential relation;
3. a Dwork/formal-group normal form and an alternating contraction proving
   a per-layer gain after all phase, digit and stabilizer losses;
4. integral input and output correspondences satisfying an exact prefix
   identity of type (2.2), with its price charged once in that layer;
5. a terminal high-rank period lattice `P` that still contains the required
   relation labels and a nonzero exterior consumer;
6. a family of maps `B_u:N_u->P` with quantitative nearly tight frame
   constants and height bounds;
7. lower and upper slope inequalities on that same `P`, including every
   finite Smith index, archimedean Gram, transition scalar and correction;
8. a final implication from the resulting subcritical relation estimate to
   the required transcendence-degree contradiction.

The current Gamma/T4/T2 packet supplies only finite pieces of fields 1 and
5 at one level.  It supplies no growing tower, no exact prefix intertwiner,
no frame family and no common period lattice.

## 5. Evidence boundary

The distinction above is read from the local audits
`RH-BOOK-PART-III-THETA-MULTIPLICITY-SCHANUEL-AUDIT.md` and
`RH-THETA-PREFIX-RETURN-VS-T4-VANDERMONDE-AUDIT.md`, and from the readable
reconstruction of the released Lean proof.  It is consistent with the exact
`Loss/Gain/Slope/Div` record and with the source-anchored prefix identity.

It does not certify every mathematical input of the RH archive and does not
transfer its unitary-group theorems to Kummer or CommonRoy objects.  The
unitary theta kernels, Rallis formula, relative trace formula, host fields
and CM formal-group divisibility remain problem-specific suppliers.

## 6. Reproduction

Run:

```powershell
python computations/check_rh_theta_tower_vs_fixed_carrier_correction.py
```

The checker verifies the report contract, the layerwise maximum identity,
and the presence of the source-anchored RH and current no-go records.  It
does not claim to recompile the RH Lean archive.

## 7. Status update: carrier constructed, arithmetic tower still open

The later homotopy-corrected Gamma transfer supplies a genuine growing
primitive chain carrier.  It preserves the production bulk, the two node
labels and the common-source Kummer period interface, with adjacent height
`log 2`.  Thus the earlier statement that only finite pieces of field 1
were available is superseded at the purely algebraic level.

This does not instantiate the RH multiplicity object.  The new successive
quotients are contractible as ordinary complexes, and no formal-group,
Hasse or theta operator has yet produced positive stagewise divisibility
after saturation and return.  Nor is there a high-rank nearly-tight period
frame.  The precise status is therefore:

```text
SCHANUEL_GROWING_ALGEBRAIC_CARRIER: CONSTRUCTED
SCHANUEL_STAGEWISE_ARITHMETIC_THETA_GAIN: OPEN
SCHANUEL_GROWING_THETA_TOWER: NOT_CONSTRUCTED
```

## 8. Multiplicity is useful only with linear total lift cost

The newer readable reconstruction isolates the numerical reason the theta
tower reaches the square-root threshold.  A tower of length `m` with an
unreduced quadratic transition cost gives the schematic balance
`x/m+m^2`, whose optimum is at the `2/3` scale.  The extra integral-structure
division step reduces cumulative lift cost to linear size, giving `x/m+m`
and hence a square-root scale.

Thus iteration alone is not the transferable tool.  The transferable
contract is stagewise gain growing with the tower while every exchange,
denominator and transition cost has total height `O(m)`, not `O(m^2)`.
The corrected Gamma carrier passes only this cost-side prerequisite: an
`N`-step transition has degree-one height `N log 2`.  It has not supplied
the corresponding positive arithmetic gain.

```text
RH_CRITICAL_COST_REDUCTION: QUADRATIC_TO_LINEAR_IN_TOWER_LENGTH
GAMMA_CARRIER_TRANSITION_HEIGHT: LINEAR_IN_N
GAMMA_STAGEWISE_POSITIVE_ARITHMETIC_GAIN: OPEN
```
