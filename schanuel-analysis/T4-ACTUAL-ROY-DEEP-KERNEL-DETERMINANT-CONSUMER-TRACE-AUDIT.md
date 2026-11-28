# Actual Roy -> T4 -> T2 consumer trace: deep-kernel determinant audit

Date: 2026-11-28

## 0. Verdict

The currently emitted proof chain does **not** retain the complete
`F_(T+q)` deep-kernel determinant.  Its Archimedean input is an adaptively
selected rank-`r` plane in the actual Waldschmidt--Roy short span, and its
paired clean/boundary gate asks for a rank-`r` section on which the clean
rows are nonsingular.  The exterior vector subsequently offered to T4/T2 is
the determinant of that selected plane.  It is not

```text
det(F_(T+q)) wedge det(F_T/F_(T+q)),
```

and no based map in the corpus adjoins `det(F_(T+q))` to it.

Consequently `T4-ORIGIN-JET-DETERMINANT-LINE-EXTENSION-BYPASS.md` is a
correct intrinsic theorem but is **not directly consumable by the actual
Roy -> T4 -> T2 route**.  Its cancellation of the affine extension distances
`delta_s` uses the identity

```text
ell_1 wedge ... wedge ell_d wedge p_s
 = ell_1 wedge ... wedge ell_d wedge p_s^perp,
```

with a complete basis of the deeper kernel.  The actual selected Roy plane
contains no such basis.  Therefore the current route must control the
distinguished section/Smith/metric defect: this may be done by bounding the
relevant `delta_s`, by proving `ShortGradedContentGenerators`, or by a
direct same-plane theorem which implies the same required control.  It is
not necessary that a future proof mention the symbol `delta_s`, but it may
not discard the underlying extension-class cost.

There is a second independent obstruction.  Even if the full origin-jet
determinant were retained, the based integral and metrized maps from that
line to the actual T4 endpoint and then to the weighted T2 line have not
been constructed.  The present T2 exterior consumer is one determinant-line
orbit, but there is no emitted based map from the origin-jet quotient or the
actual Roy plane to that line.

```text
CURRENT_ACTUAL_CHAIN_RETAINS_COMPLETE_DEEP_KERNEL_DETERMINANT: FALSE
CURRENT_ACTUAL_CHAIN_CONSUMER: SELECTED_ROY_SHORT_R_PLANE
DETERMINANT_BYPASS_DIRECTLY_APPLICABLE_TO_CURRENT_CHAIN: FALSE
VECTOR_EXTENSION_CLASS_OR_EQUIVALENT_DIRECT_CONTROL_REQUIRED: TRUE
FULL_DETERMINANT_ROUTE_LOGICALLY_AVAILABLE_AFTER_REPAIR: TRUE
ROY_TO_T4_BASED_METRIZED_MAP: OPEN
T4_TO_WEIGHTED_T2_BASED_METRIZED_MAP: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Typed objects in the actual chain

Fix the coefficient lattice

```text
E_Z = Z[Z,W]_(deg_Z<=A,deg_W<=B)
```

with its original coefficient/Roy norm.  Let `J_s` be the first `s`
origin-jet rows and

```text
F_s=ker_Z J_s,          Lambda_s=F_s tensor Q.
```

The objects actually appearing downstream are as follows.

| stage | integral/rational object | exterior object retained | metric actually required |
|---|---|---|---|
| Roy affine-box production | simultaneous short vectors in `E_Z`, with rational span `S_short subset Lambda_T` | `det U` for a chosen rank-`r` subspace/lattice `U subset S_short` | original coefficient/Roy metric giving individual analytic smallness |
| paired clean/boundary selection | `R_I,L_I:S_short -> Q^r`, with target condition `rank([R_I;L_I]|S_short)=2r` | an `r`-plane `U subset S_short intersect ker R_I` with `det(L_I|U)!=0` | restriction of the same Roy metric; denominator/saturation of the chosen integral plane must be owned |
| origin-jet model | adjacent quotient `Q_J=F_T/F_(T+q)` and deep kernel `F_(T+q)` | current route uses selected lifts/plane, not `det F_(T+q) tensor det Q_J` | ambient coefficient metric on lifts; the intrinsic quotient metric is a different object until compared |
| literal T4 endpoint | selected source plane projected through `g_x Phi_q X` and the saturated relation-coordinate target | determinant of the actual selected image, with its Smith/Fitting depth | transported literal Schur metric after integral unit elimination |
| weighted T2 endpoint | one exterior orbit `det S_top(B) -> ... -> Q` | one line returning one scalar | weighted falling/Birkhoff metric, not yet pulled back to the actual T4/Roy source |

The first row is supported by the raw multi-vector theorem: many independent
Roy-small polynomials exist in the coefficient lattice, but survival in the
actual relation-descended endpoint is open.  The second row is the literal
statement of `FilteredPairedInitialMinor`: it produces a selected plane in
`ker R_I`; it does not replace that plane by all of `F_T/F_(T+q)`.

## 2. Same-object flow and the point where the deep kernel is lost

The current route has the following type flow.  A solid arrow denotes an
emitted construction; a dashed arrow is required but open.

```text
(E_Z, G_Roy)
   |
   | affine-box differences: many individually Roy-small vectors
   v
(S_short subset Lambda_T, G_Roy|S_short)
   |
   | adaptive labels I and desired paired rank
   v
(U subset S_short intersect ker R_I, rank r, det L_I|U != 0)
   |
   | selected exterior value det E_I(U)
   v
det(U)  - - - ->  det(actual saturated T4 image line)
                         |
                         | missing based Smith + Schur-metric comparison
                         v
                  det(T2 exterior orbit) -> scalar
```

The intrinsic bypass belongs to a different flow:

```text
0 -> F_(T+q) -> F_T -> Q_J=F_T/F_(T+q) -> 0

det(F_T) = det(F_(T+q)) tensor det(Q_J),
covol(Q_J)=product_(s=T)^(T+q-1) g_s/sqrt(kappa_s).
```

The two flows meet only if a new theorem identifies the selected analytic
exterior line with the full quotient determinant line and transports that
line, with its integral index and orthogonal quotient metric, to the actual
T4/T2 line.  No current arrow does this.  In particular:

1. `U` has rank `r=N^(3/5+o(1))` selected for analytic ownership; no theorem
   states that its projection is the complete integral quotient `Q_J`.
2. `U` is measured in the coefficient/Roy metric.  Formula
   `product g_s/sqrt(kappa_s)` is measured in the orthogonal quotient metric.
3. The cancellation of a kernel component of a lift is an exterior identity
   only after wedging with `det F_(T+q)`.  The actual determinant `det U`
   does not contain this factor.
4. T4 retains the Smith depth of the projection of the actual Roy lattice to
   `source/ker(Phi_q)`, not merely the ambient determinantal divisor of the
   full origin-jet matrix.
5. T2 supplies a one-line exterior orbit, but no based map from `det U` or
   `det Q_J` to this line, and no pullback identity for its weighted Gram.

Thus ambient determinant information cannot certify the selected-plane
consumer.

## 3. Why the existing bridge files do not restore the missing factor

### 3.1 Roy/AFREC -> T4

`SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md` proves that the fixed
AFREC `53 -> 22` exterior packet has the wrong source, target and labels.
It requires pre-exterior based maps

```text
alpha_N:S_N^Roy -> S_q^T4,
beta_N:L_N^sat -> H_0(Tot_q^T4),
```

plus lowering and metric transport.  Both maps remain open.  An already
exteriorized chart packet cannot manufacture `det F_(T+q)` backwards.

### 3.2 Literal T4 -> actual T2

`T4-T2-LITERAL-CONSUMER-BRIDGE-AUDIT.md` finds a primitive constant-image
generator `1` on the literal packet but generator `3` on the actual T2
consumer.  The reduced-complex replacement still needs a nonzero extension
coupling and weighted Gram pullback.  It does not adjoin the origin-jet deep
kernel.

`T2-T4-ENDPOINT-IDENTIFICATION.md` and
`T2-T4-SCHUR-COMPLEMENT-BRIDGE.md` make the conditionality explicit: the
Schur identity applies only after a based chain equivalence identifies the
same certificate coordinate and the same metric.  The required
`Theta_X,Theta_Y` maps are open.

`T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md` further shows that the finite raw
comparison is only an index-three isogeny and that the all-window weighted
T2 Gram has no pullback to the actual T4 quotient.  Smith data cannot recover
that metric.

### 3.3 Paired ownership

`T4-FILTERED-PAIRED-INITIAL-MINOR-ACTUAL-AUDIT.md` proves paired splitting
on tested full origin kernels, but states the decisive actual condition as

```text
rank(R_I | (S_short intersect Lambda_(T+q)))=r,
rank([R_I;L_I]|S_short)=2r.
```

This is a restriction to the Roy-short space.  Its solution emits `2r`
integral short vectors and a selected determinant, not a complete basis of
`F_(T+q)`.  The same file marks the actual Roy-short paired minor open.

## 4. Minimal repair A: keep the present selected-plane route

The least disruptive repair is a same-object selected-plane theorem.  It
must emit, under one object key `(N, relation prime, selected labels I)`:

1. a primitive rank-`r` lattice
   `U_Z subset S_short intersect ker R_I`;
2. `det(L_I|U_Z)!=0` with the selected prime factors owned on these exact
   rows;
3. the saturation index and every local Smith exponent of the projection of
   `U_Z` to the actual T4 residual quotient;
4. a subcritical comparison between the coefficient/Roy Gram on `U_Z` and
   the literal T4 Schur Gram;
5. based maps from this same determinant line through the actual T4 endpoint
   to the T2 exterior line, including the index-three/extension coupling and
   the weighted-Gram pullback;
6. no second copy of the finite or Archimedean determinant charge.

In the origin-jet plateau compiler, item 1 together with the required norm
bound is exactly the role of `ShortGradedContentGenerators`: at every
plateau end one must choose the distinguished discriminant class with

```text
||p_s||^2 = g_s^2/kappa_s + delta_s^2
```

subcritical in the actual coefficient gauge.  A direct paired theorem may
avoid naming these generators individually, but it must imply an equivalent
bound for the selected section.  The intrinsic quotient determinant alone
does not prove any of items 1--5.

## 5. Minimal repair B: genuinely reroute through the full determinant

The bypass becomes legal only after changing the consumer, not by inserting
formula (0.2) into the current selected-plane proof.  A sufficient new
`FullAdjacentDeterminantConsumer` must provide:

1. **Exact quotient.** The integral lattice
   `Q_J=F_T/F_(T+q)` modulo torsion, its orientation, and its orthogonal
   quotient metric.
2. **Full exterior analytic map.** A rank-`q` analytic observation factoring
   through `Q_J` whose top exterior value has the required Roy smallness.
   A determinant on only `r<q` selected vectors is not this map.
3. **Deep-kernel retention.** Either retain
   `det F_(T+q) tensor det Q_J=det F_T` literally, or work intrinsically on
   `det Q_J` and prove that every downstream map uses that exact quotient
   metric.  One may not switch between these descriptions without the
   determinant-exact-sequence isometry.
4. **Integral ownership.** Transport
   `Delta_(T+q)/Delta_T` and every saturation/isogeny factor to the literal
   T4 endpoint exactly once.
5. **T4 comparison.** Emit based source/target chain maps identifying this
   full line with the residual `g_x Phi_q X` line, while retaining selected
   row labels and the transported Schur metric.
6. **T2 comparison.** Emit the actual `Theta_X,Theta_Y` (or equivalent)
   carrying the same oriented line to the T2 exterior orbit, with a proved
   weighted-Gram pullback or a subcritical two-sided condition bound.
7. **Product formula.** Use one nonzero integer/adelic section on this same
   line; do not combine an Archimedean determinant from the full quotient
   with finite valuations from a different selected plane.

Only after all seven fields are supplied may the proof use

```text
covol(Q_J)
 =[Delta_(T+q)/Delta_T]
   sqrt(det(J_T J_T^t)/det(J_(T+q)J_(T+q)^t))
```

without any `delta_s` term.  This repair is structurally larger than repair
A because it changes the analytic and T2 consumers.

## 6. Exact decision

The requested dichotomy is therefore resolved as follows.

```text
actual current Roy -> T4 -> T2 proof chain:
  selected short plane / selected exterior line;
  complete F_(T+q) determinant absent;
  delta_s-type section control (or a direct equivalent theorem) required.

hypothetical full determinant reroute:
  determinant bypass valid;
  delta_s absent from intrinsic quotient covolume;
  seven same-object integral/metric/analytic repairs still required.
```

This audit does not prove Schanuel's conjecture.  It prevents the valid
intrinsic determinant identity from being applied to the wrong downstream
consumer.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_actual_roy_deep_kernel_determinant_consumer_trace.py
```

The checker verifies the decision markers and the source-document anchors
for: the selected Roy-plane consumer, the paired short-space condition, the
deep-kernel hypothesis of the determinant bypass, the one-line T2 consumer,
and both missing based metrized bridges.
