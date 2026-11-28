# Rational edge-memory bi-place tower synthesis

## 0. Purpose and status

The natural `q`, node, modulus, and scaling towers have now been audited.
None simultaneously provides unbounded growth, strict transport of the
terminal class, and a maximal cyclic marked line.  The smallest remaining
Iwasawa-style object is therefore not a tower of repaired vertex quotients.
It is a tower of framed relative edge complexes with rational, height-owned
correspondences.

Call this package a **Rational Edge-Memory Bi-Place Tower** (`REMBT`).  It is
a new sufficient interface, not an existing theorem and not a proof of
Schanuel.

## 1. Data

For an unbounded complexity parameter `N`, choose `(q_N,T_N,B_N)` with at
least one of `q_N,T_N` unbounded, and form raw two-term complexes

```text
C_N=[N_N -> W_N],
R_N=C_N/C_N^+.
```

Here `C_N^+` is the next endpoint subcomplex, so `H_1(R_N)` retains the raw
edge class that repaired vertex quotients discard.  A REMBT consists of:

```text
RE-1  rational chain correspondences tau_N:R_(N+1)->R_N;
RE-2  strict marked cycles e_N with H_1(tau_N)e_(N+1)=e_N;
RE-3  saturation compatibility and exact Tor control;
RE-4  full marked higher-Fitting shift at every specialization;
RE-5  a final primitive denominator owner D_N^cons;
RE-6  an actual full-rank bivariate Roy attachment to the same object;
RE-7  a primitive determinant section carrying both finite and complex data;
RE-8  framed Green reciprocity at the selected complex embedding and branch.
```

The denominator condition is

```text
log D_N^cons <= N^(52/15+o(1)).
```

It is imposed on the final consumer after cancellation and primitive-content
removal, not on every displayed local matrix.

## 2. Why each clause is necessary

`RE-1` cannot be replaced by endpoint deletion, Pascal translation, or an
arbitrary integral matrix: exact counterexamples make all such terminal
pullbacks zero.  Natural maps between adjacent relative cones are also zero.

`RE-2` is not supplied by a determinant section.  Determinant data select no
line under `SL_2` symmetry.  Fixed-anchor memory preserves an old mark but
stabilizes and creates no unbounded variable.

`RE-3` prevents a generic marked line from vanishing after specialization.
The error is exactly the cokernel of the adjacent `Tor_1` map.

`RE-4` is equivalent over each PID/DVR layer to

```text
Ann(e_N)=Fitt_0(H_1(R_N)):Fitt_1(H_1(R_N))
```

and to shifting the entire Fitting staircase after quotienting by the mark.
It identifies the largest Smith line; `Fitt_0` alone does not.

`RE-5` is needed because the first integral obstruction forces a rational
denominator.  A fixed denominator is harmless, but an uncontrolled product
can consume the determinant margin.

`RE-6`--`RE-8` prevent the finite tower from remaining blind to the chosen
complex Roy point.  Classical Iwasawa invariants do not contain that input.

## 3. Conditional closure theorem

Assume `RE-1`--`RE-8`, the existing relation-conditioned determinant height
bound `52/15`, Roy gain `54/15`, and framed Green defect
`o(N^(54/15))`.  Then:

1. `RE-2`--`RE-4` give a nonzero strict pro-Smith line on the edge tower;
2. `RE-5` leaves the height exponent at most `52/15`;
3. `RE-6` and `RE-7` place the finite marked line and Roy-small determinant
   on one primitive object;
4. `RE-8` transfers the finite nonvanishing to the specified complex metric;
5. the strict exponent gap `54/15-52/15=2/15` yields the intended
   contradiction.

This is a reduction theorem.  A presentation-dependent finite pair now
realizes proxies for `RE-1`--`RE-5`, with common primitive denominator `192`.
At present `RE-1`, `RE-2`, `RE-6`, and `RE-8` are still not constructed
uniformly.  The finite marked Smith implication in `RE-4` is proved; its
uniform hypotheses are not.

## 4. Exact boundary

The audits leave two realistic construction targets:

```text
A. a varying-(q,T) rational edge correspondence satisfying RE-1--RE-5;
B. a direct analytic edge marking which supplies RE-2 and the bivariate
   same-object attachment before any determinant is taken.
```

A fixed-node, fixed-degree, fixed-anchor, or purely integral construction is
already excluded as an unbounded control tower.  A formal pro-Smith envelope
without an actual analytic mark is tautological.

One exact candidate for `RE-6` is now available algebraically: the confluent
spectral decomposition of the scale-translation orbit step
`P(Z,W)->P(Z+U,2W)`.  Its generalized eigenspaces recover the `W`-degree
blocks and its block logarithm recovers pure `Z` lowering on the same selected
Roy polynomial.  It becomes an actual attachment only after theta lifting
supplies the required confluent jets and Roy smallness is proved for the
projected functionals.

Because existing finite Roy quotients cannot own the natural order-16 edge,
the preferred RE-6 architecture is now a Marked Orbit Homotopy Pullback of
the Hasse and selected Roy complexes over the confluent orbit-jet complex.
This retains the finite mark without injecting it into a smaller Roy
quotient and supplies a canonical once-owned determinant line.  The two
nonzero comparison maps and equality of the marked orbit images remain open.

The fixed-step type mismatch can be avoided by retaining the Roy translation
coordinate over `Z[U,V]` and using relative lowering `U partial_Z`.  This
gives a literal Roy source-to-orbit dictionary and recovers ordinary Hasse
data on unit-`U` DVR charts.  The common MOHP target must be a relative
node-adjunction orbit complex, since naive evaluation has zero cokernel.  A
finite such target is now explicit for `P_*`: at `U=1` it has homology
`Z/2 direct-sum Z/108`, an exact labelled order-two class `9[Z]`, and based
production and intrinsic Hasse comparison maps.  Its two `k=2` production
labels still have no Roy-small analytic owner, so this is not yet RE-6.

The raw mixed Roy rectangle is sufficient in rank on a nonresonant chart.
For `U=log 2` it has rank `(A+1)(B+1)` and forward height exponent `6/5`.
A general `U` must satisfy the explicit determinant nonvanishing condition;
nonzero `U` alone is false.  The remaining analytic invention target is a
stable labelled spectral separation with a once-owned exterior cost.

Such a once-owned algebraic object is now explicit: the Global Exterior
Spectral Discriminant has nonzero binary-Vandermonde constant term, proves
`U=log 2` nonresonant at every finite level, and has formal height exponent
`3<52/15`.  It closes the spectral cost only for an actual top determinant-
line consumer.  Its exact positive double-confluent HCIZ lower bound still
has inverse exponent `18/5`; the HCIZ trace cap proves that no sharper saddle
of this same object changes that power.  Labelled extraction therefore
remains open pending same-object factorial cancellation, a much larger node
window, or a different observation line.

The natural finite-place side now has two exact unit-edge models on the fixed
diagonal: `Z/16` at `14->15` and `Z/8` at `18->19`.  Both are isolated, so
they do not yet instantiate the unbounded RE-1--RE-4 tower.  Mod-two Lucas
state on the fixed Pascal tail has not been lifted to a finite high-valuation
Smith state machine.

The old HNF order-two mark now has an exact presentation-adapted based map
to `9[Z]`, but its natural coefficient truncation is zero.  Fixed `k=2` rows
are already owned for the asymptotic Roy-selected `P_N`, not for the toy
`P_*`.  The remaining attachment must build the relative edge from that same
`P_N` and compare the integral fiber with analytic `U=log 2`.

Existing finite Hasse ideals cannot cancel the HCIZ `F_n`: their factorials
are precisely the numerator already counted in the collision formula.  The
naive shuffle quotient is not always integral, so only an unattached signed
fractional divisor remains.  A new rank-`n` same-object arithmetic endpoint
is required.

That global endpoint has now been constructed as the ordinary-to-divided-
power complex `C_F(n)`.  It owns `F_n` exactly and attaches to the same
exponential kernel on the lambda-zero Schur layer.  It does not cancel the
full GESD: `D_(1,1)(U)=1-2U^2` is primitive while `F_4=12`.  The precise
remaining target is a Schur--Rees filtered tail-defect complex, not another
reuse of finite Hasse ideals or a `p`-adic reinterpretation of real `log 2`.

Multilevel theta now has a sharp boundary.  Commuting theta levels increase
local jet multiplicity but not semisimple node count; realizing them as
dense virtual nodes incurs exactly the missing `18/5`-power Vandermonde
cost.  In the finite relative quotient, however, the target reduces to
theta-small surjectivity onto the two labelled directions `9Z` and `ZW`.
This can solve the common finite-image gate but cannot own the order-16
Hasse mark because the quotient has exponent four.

The Schur--Rees tail has also been made into an exact finite-cutoff defect
complex.  This is useful bookkeeping, but it exposes a new hard boundary:
for `(A,B)=(1,1)`, even the one-row cells have cumulative 2-adic length
`Theta(K^2)`, so `K>=N^(27/40+epsilon)` is already supercritical.  The full
tail has infinite local length.  A proof must now supply subcritical cutoff
with analytic tail decay, a genuinely grouped scalar endpoint, or a nuclear
weighted completion.

Rubinstein's 265-page RH v2 guide contributes a useful architectural audit,
not a standalone proof: `(M)` and `(H0)`--`(H12)` are not independently
proved in that paper.  Its transferable pattern sharpens three next tools:
a same-object height-two/Hurwitz coordinate for finite-place derivative
gain, a many-map mean-slope theorem with second-moment overlap control for
theta-small surjectivity, and an explicit uniform window-supply theorem.
Each remains open for the present Roy/relative-orbit object.

The selected-polynomial edge now has a compatible uniform seed family.  The
old `P_* mod 16` cylinder is disjoint from Roy's origin filter, but the
explicit `Z^rP_dagger` kills the first `r+6` origin jets and has full Smith
form `(1,1,1,1,1,2)` for every `r>=0`.  A fixed coefficient character marks
the half-column, so every filter depth has a stable mod-16 template.  Actual
Roy-short congruence hitting and H12-style window supply remain open.

The Rubinstein many-map paradigm is exact on the finite common quotient.
For projected image spaces `V_w<=F_2^2`, the strict collision bound
`sum_(u,w)|V_u+V_w|^(-1)<t^2/2` forces generation of
`Z/2 direct-sum Z/4` and costs at most `log(2s)` for `s` small generators.
The unresolved step is to prove this overlap bound for the same selected-P_N
maps that carry the analytic norm and filtered mod-16 data.

The height-two formal-group transfer has been ruled out integrally.  Roy's
true multiplicative local group has height one; the rational Honda
height-two conjugacy carries an unavoidable `1/p` coefficient in degree
`p^2`, with a direct mod-two obstruction at `p=2`.  It may organize a
denominator filtration, but cannot supply a free same-object gain, identify
real and `p`-adic logarithms, or close the `18/5` deficit.

The actual affine congruence gate is now expressed by a targeted character
large sieve on `A_N=image(ker J_T -> Lambda_N/16Lambda_N)`.  The strict
moment condition `TLS_(N,k)<1` forces the marked filtered seed into the sum
of the same-owner theta-small images without requiring full surjectivity.
This is exact, but current data provide no such finite character moment;
the `2k`-word trace and projector costs and a uniform H12-window margin are
still required.

Affine selection itself is now typed by the target-specific minimum
`rho_G(K_N)`.  Homogeneous volume and successive minima do not force a
mod-16 target hit; an explicit `l1` example misses by the factor `8d`.
A same-owner packet succeeds if its centered target representation obeys
`sum |t_i|epsilon_i<=1`.  The mod-16 index is affordable as volume entropy,
but not as a pointwise `16^d` height.  The necessary shrunk-packet
discrepancy or direct affine witness remains open on H12 windows.

The current theta orbit has also been tested against the targeted moment at
the operator level.  Its positive `W` blocks are killed modulo two by one
positive scale and modulo 16 by four, producing an explicit target character
whose annihilator density tends to one.  Thus the orbit has vanishing
relative dual block distance and cannot supply the needed uniform gap.  A
successful family must mix `W` blocks densely and prove that every
seed-relevant character is detected by a fixed positive fraction of literal
small image blocks.

The affine gate now has a quantitative coding invariant.  The Lee-weighted
target lift score of a shrunk packet dominates `rho_G`; score at most one
gives a target vector inside the original body.  A systematic packet would
need `d` mod-two independent vectors in `K/(8d)`, whose volume cost is
subcritical.  What remains open is the actual same-owner Roy distribution
theorem providing those vectors, or a weaker target-specific Lee enumerator
certificate, uniformly on H12 windows.

Once such affine incidence is available, a genuine constant-gap amplifier
is now proved.  The origin filter is a multiplicative ideal, and a binary
code of relative distance `delta` converts a spanning packet into literal
mixed blocks with targeted dual distance at least `delta t` over `Z/16`.
Systematic rate-one-quarter, distance-one-tenth codes suffice and their
direct-mixing shrink cost remains subcritical.  Conversely a quotient
character proves that no mixer can create a missing target span.  The core
open input is exactly a mod-16 spanning packet in the shrunken actual Roy
body; dense `W` multiplication additionally incurs an unpaid high-jet halo
cost.

For the final affine selection, even the block-code amplifier is optional.
If `s` actual vectors in `(8s)^(-1)K_N` already span the marked residue,
centered mod-16 coefficients give a literal point of `K_N` immediately.
This removes the otherwise potentially expensive `k=O(d)` trace-moment
layer and improves the conservative coded shrink `1/(8ts)` to `1/(8s)`.
The minimal H12 gap is therefore the uniform shrunken target-span supplier
itself.

Ordinary volume cannot provide that supplier.  Deterministic transference
would need `2C mu<=1`, `C sum lambda_i<=1`, or at least
`lambda_d<=2/(Cd)` for mod-two span.  The dimension loss in the last bound
is essentially sharp, and a body with one thin direction can have arbitrary
volume while missing a parity hyperplane.  Full parity span still does not
place the prescribed mod-16 class inside the body.  The missing input is
therefore a worst-direction or target-affine distribution theorem.

Pure filtered-lattice structure is now explicit.  The target `Q_r` is the
first basis vector of a primitive rank-six block `Z^rK_3`, with uniform
coefficient height 21 and bounded support, so no HNF loss is needed merely
to encode its mod-16 class.  This does not make it Roy-small: its non-origin
halo can grow by `R^r(1+r/R)^H`.  A full level-local basis is worse, with a
primorial index forcing exponential coefficient height.  The remaining
supplier must therefore control the metric image of the fixed target block,
not construct another abstract integer basis.

The fixed rank-six block is nevertheless not a production template.  Its
depth-`T_N` member has `Z` degree about `N^(27/20)`, beyond the active
`N^(6/5)` degree cap.  Confluent Vandermonde capacity shows that every
admissible depth-`T_N` template needs `W` degree at least
`N^(3/20+o(1))`; this still fits below the `N^(3/5)` allowance.  The marked
template problem must therefore be rebuilt in a growing-`W` Hermite--Pade
kernel rather than by multiplying the finite seed by `Z^r`.

```text
RATIONAL_EDGE_MEMORY_BIPLACE_TOWER_SPECIFIED          TRUE
FINITE_MARKED_SMITH_CRITERION                         PROVED
NATURAL_INTEGRAL_VERTEX_TOWER                         FALSE
FIXED_ANCHOR_MEMORY_UNBOUNDED                         FALSE
RATIONAL_EDGE_CORRESPONDENCE_RE1_RE5                  OPEN
FINITE_PRESENTATION_DEPENDENT_RE1_RE5_PROXY           PROVED
CONFLUENT_SCALE_TRANSLATION_RE6_ALGEBRA               PROVED
THETA_CONFLUENT_ANALYTIC_SUPPLIER                      OPEN
MARKED_ORBIT_HOMOTOPY_PULLBACK_INTERFACE              PROVED
ACTUAL_NONZERO_COMMON_ORBIT_MARK                       OPEN
RELATIVE_UNIT_STEP_ORBIT_CALCULUS                     PROVED
RAW_ROY_CONFLUENT_OBSERVATION_SUPPLIER                CONDITIONAL_NONRESONANT
LABELLED_SPECTRAL_JET_EXTRACTION                      OPEN
GLOBAL_EXTERIOR_SPECTRAL_DISCRIMINANT                 PROVED
LOG2_NONRESONANCE_ALL_FINITE_LEVELS                   PROVED
GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT                3
HCIZ_INVERSE_EXPONENT                                 18_OVER_5
HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION               OPEN
HCIZ_SADDLE_RESCUE                                    IMPOSSIBLE_FOR_SAME_OBJECT
NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER              FALSE
SIGNED_SHUFFLE_DIVISOR                                UNATTACHED
GLOBAL_RANK_N_FACTORIAL_ENDPOINT                     CONSTRUCTED
LOWEST_SCHUR_CELL_SAME_OBJECT_ATTACHMENT             PROVED
BASED_INTEGRAL_MAP_TO_ACTUAL_FULL_GESD               OPEN
COMMUTING_THETA_SEMISIMPLE_NODE_GAIN                 NONE
DENSE_VIRTUAL_NODE_PENALTY_POWER                     18_OVER_5
THETA_SMALL_TO_RELATIVE_TWO_PRIMARY_SURJECTION       OPEN
SCHUR_REES_TRUNCATED_TAIL_COMPLEX                    CONSTRUCTED
FULL_SCHUR_REES_TAIL_LOCAL_LENGTH_FINITE             FALSE
SCHUR_REES_CUTOFF_THRESHOLD                          N_POWER_27_OVER_40
RUBINSTEIN_RH_V2_METHODOLOGY_GUIDE                   AUDITED_265_PAGES
HEIGHT_TWO_ROY_FORMAL_GROUP_COORDINATE               OPEN
THETA_SMALL_FAMILY_MEAN_SLOPE                        OPEN
UNIFORM_MARKED_EDGE_WINDOW_SUPPLY                    OPEN
FILTERED_MARKED_SEED_PDAGGER                         CONSTRUCTED_T6
FILTERED_SEED_UNIFORM_PRIMITIVE_MINORS               PROVED
FILTERED_MARKED_MOD16_TEMPLATE_ALL_DEPTHS            PROVED
THETA_SMALL_Q2_OVERLAP_SURJECTIVITY                  PROVED_ABSTRACTLY
ACTUAL_SELECTED_PN_THETA_OVERLAP_INPUT               OPEN
ROY_TRUE_MULTIPLICATIVE_FORMAL_HEIGHT                ONE
INTEGRAL_HONDA_HEIGHT2_ROY_CONJUGACY                 IMPOSSIBLE
HEIGHT2_ROUTE_CLOSES_18_OVER_5_GAP                   FALSE
TARGETED_CHARACTER_LARGE_SIEVE_TOOL                  PROVED
ACTUAL_SELECTED_PN_TLS_MOMENT_BOUND                  OPEN
H12_UNIFORM_TLS_MARGIN                               OPEN
AFFINE_ROY_EXACT_INVARIANT                           RHO_G
SAME_PACKET_SHRUNK_BODY_SELECTION                    PROVED_CONDITIONAL
CURRENT_ROY_MOD16_COSET_DISCREPANCY                  OPEN
CURRENT_ORBIT_UNIFORM_TLS_GAP                        FALSE
TARGETED_DUAL_BLOCK_DISTANCE_TOOL                    DEFINED
UNIFORM_THETA_BLOCK_CODE_DISTANCE                    OPEN
SHRUNK_PACKET_TARGET_LIFT_SCORE                      DEFINED
ROY_SHRUNK_PACKET_FULL_MOD2_RANK                     OPEN
ORIGIN_FILTER_MULTIPLICATIVE_IDEAL                   PROVED
BINARY_CODE_TARGETED_BLOCK_AMPLIFIER                 PROVED
MIXER_CREATES_MISSING_AFFINE_INCIDENCE               FALSE
CURRENT_ROY_SMALL_SPANNING_PACKET_IN_SHRUNK_BODY     OPEN
DIRECT_TARGET_SPAN_COMPILER                          PROVED
DIRECT_TARGET_REQUIRED_SHRINK                        1_OVER_8S
HIGH_MOMENT_REQUIRED_AFTER_DIRECT_INCIDENCE          FALSE
ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER               OPEN
FULL_MOD2_SPAN_IF_LAMBDA_D_LE_2_OVER_CD              PROVED
ARBITRARY_VOLUME_IMPLIES_FULL_MOD2_SPAN              FALSE
FULL_MOD2_SPAN_IMPLIES_TARGET_MOD16_HIT              FALSE
CURRENT_ROY_TARGET_AFFINE_DISTRIBUTION               OPEN
TARGET_ADAPTED_FIXED_RANK_SIX_BLOCK                  PROVED
TARGET_BLOCK_COEFFICIENT_HEIGHT                      21
LEVEL_LOCAL_COMPLEMENT_PRIMORIAL_INDEX               PROVED
TARGET_BLOCK_ROY_SMALL_METRIC_OWNER                  OPEN
QR_ACTIVE_ROY_BOX_COMPATIBLE                        FALSE
MINIMUM_ACTIVE_MARKED_TEMPLATE_W_POWER              3_OVER_20
GROWING_W_HERMITE_PADE_MARKED_TEMPLATE              OPEN
NATURAL_FIXED_DIAGONAL_UNIT_EDGES                     Z16_AND_Z8
NATURAL_LENGTH_TWO_SUCCESS_CHAIN                      FALSE
FINITE_STATE_2ADIC_SMITH_TRANSITION                   OPEN
RELATIVE_ORBIT_EDGE_NONZERO_MARK                      CONSTRUCTED_FINITE
RELATIVE_ORBIT_EDGE_TWO_PRIMARY                       Z_OVER_2_PLUS_Z_OVER_4
FINITE_ALGEBRAIC_MOHP_COMPARISON_MAPS                 CONSTRUCTED
OLD_HNF_TO_RELATIVE_MARK_MAP                          CONSTRUCTED_NONFUNCTORIAL
K2_GENERAL_SELECTED_PN_OWNER                          TRUE
K2_FIXED_TOY_PSTAR_OWNER                              FALSE
UNIFORM_SELECTED_PN_RELATIVE_EDGE                     OPEN
ACTUAL_BIVARIATE_ROY_ATTACHMENT_RE6                   OPEN
FRAMED_GREEN_RECIPROCITY_RE8                          OPEN
SCHANUEL_PROVED                                       FALSE
```

The latest active-body audit rules out `Z^rK_3` as a same-owner Roy-small
packet: the degree interval is empty and the actual-node growth has the
wrong sign.  The observation matrix nevertheless gives two exact tools: a
transpose-L1 polar obstruction and an actual-row Poisson positivity
certificate.  Their production constants remain open.

The Hurwitz-null mask `H_16=(W^8-1)^2` preserves the relative mod-16 mark,
but exact lifting is controlled by the Bockstein class in `coker(J_T)`.
Fixed multiplicative masks cannot reach active origin depth.  Consequently
the current synthesis target is a congruence-constrained Hermite--Pade
kernel basis with controlled 2-primary Smith data, actual Roy halo, and
window-uniform supply.

Rubinstein's simulated multiplicity is now typed as a same-map valuation
chain.  It can enter this synthesis only after one level simultaneously
owns the Roy metric bound, the marked mod-16 class, the integral local
valuation, and the relevant pairing/rank/slope data with positive net gain.
Until then, increasing the number of theta levels multiplies unresolved
interfaces rather than supplying multiplicity.

The current single-level problem has now been reduced exactly.  If the
Bockstein class vanishes, the marked lifts are `V(t_g+16Z^d)` and actual
Roy incidence is equivalent to `kappa_16<=1/(8s)`.  A residue-adapted exact
kernel template preserves the order-two mark, and exact origin order plus
`log H<=N` automatically supplies the whole nonorigin halo with margin
`9/100`.  Thus the live metric-arithmetic scalar is the marked affine
minimum `mu_mark`, not a missing halo estimate.

Forward differences also expose the exact factorial--Stirling jet matrix
and a necessary-and-sufficient Bockstein recurrence.  The obstruction is
purely 2-primary and can be tracked in four binary layers.  This makes an
Arakelov/adelic slope formulation natural: the real place measures the
coefficient/Roy height while the 2-adic place prescribes the marked affine
coset.  It does not yet provide the required affine Siegel bound, and no
Langlands correspondence currently identifies these auxiliary exponential
polynomials with an automorphic or motivic object.

SINGLELEVEL_INCIDENCE_CONSTANT                      KAPPA16
KAPPA16_LE_1_OVER_8S                               OPEN
RESIDUE_ADAPTED_MARKED_TEMPLATE                    PROVED
EXACT_ORDER_PLUS_SHORT_HEIGHT_IMPLIES_ROY_HALO     PROVED
MARKED_AFFINE_SIEGEL_BOUND                         OPEN
FINITE_DIFFERENCE_STIRLING_NORMAL_FORM             PROVED
BOCKSTEIN_OBSTRUCTION_IS_2_PRIMARY                 PROVED
ACTIVE_HURWITZ_CLASS_UNIFORM_VANISHING             OPEN
ARAKELOV_ADELIC_SLOPE_ROUTE                        CANDIDATE
DIRECT_LANGLANDS_AUTOMORPHIC_REALIZATION           NOT_CONSTRUCTED
MARKED_LAST_MINIMUM_SYNTHESIS_LEMMA                PROVED
MOD2_LAST_MINIMUM_SUFFICIENT_BOUND                 1_OVER_CD
MOD16_LAST_MINIMUM_SUFFICIENT_BOUND                1_OVER_8CD
ACTUAL_ROY_ALL_QUOTIENT_SLOPE_BOUND                OPEN
GENERIC_INHOMOGENEOUS_SIEGEL_ACTIVE_EXPONENT       27_OVER_10
GENERIC_INHOMOGENEOUS_SIEGEL_SUFFICIENT            FALSE
STIRLING_LAYER_2PRIMARY_CONTENT_BOUND              PROVED
ACTIVE_V2_MINOR_CONTENT                            T2_OVER_8B
BV_BAD_CODIMENSION_EXPONENT                        17_OVER_10
SMITH_CONTENT_CLOSES_LAST_MINIMUM                  FALSE
HEREDITARY_PRIMITIVE_PLUECKER_SLOPE                OPEN
MAHLER_RATIONAL_PROFILE_PERFECTNESS                PROVED
DIRECT_PROFILE_LOG_HEIGHT_POWER                    27_OVER_10
TWO_SATURATED_PROFILE_PACKET                       OPEN
BOST_JET_FILTERED_AVERAGE_SLOPE                    PROVED
BOST_HOMOGENEOUS_HEIGHT_POWER                      9_OVER_10
BOST_ALL_HN_QUOTIENT_DETECTION                     OPEN
CONDENSED_DERIVED_BOCKSTEIN_BOOKKEEPING            PROVED
CONDENSED_LIM1_IMPLIES_MARKED_LIFT                 FALSE
CONDENSED_NEW_EFFECTIVE_HEIGHT_GAIN                FALSE
VALUATED_MATROID_EXCHANGE_TO_ALL_QUOTIENT          FALSE
LORENTZIAN_HODGE_TO_ALL_QUOTIENT                   FALSE
HEREDITARY_FORCED_BASIS_MARGIN_TAU                 DEFINED
ACTIVE_ROY_GAUGE_FIXED_TAU_BOUND                   OPEN
RAW_JET_MOD2_RANK_ACTIVE                           4
RAW_PROFILE_ODD_PLUECKER_CHART                     IMPOSSIBLE
PRIMITIVE_ODD_COORDINATE_MINOR_CRITERION           PROVED
PRIMITIVE_SUPPORT_EXCHANGE                         OPEN
MINIMUM_2ADIC_BASIS_PARITY_PACKET                  PROVED
PRIMITIVE_SUPPORT_EXCHANGE_REQUIRED_FOR_EXISTENCE FALSE
ROY_METRIZED_MINIMUM_BASIS                         OPEN
HEREDITARY_2SATURATED_FRAME_EXISTENCE              PROVED
COHERENT_METRIZED_HN_FRAME                         OPEN
ACTIVE_TWO_SATURATED_SHORT_PACKET                  OPEN
ACTUAL_JET_CRITICAL_HEREDITARY_TAU                 PROVED
UNIFORM_SUBCRITICAL_HEREDITARY_TAU                 FALSE
ADAPTED_HN_FLAG                                    OPEN
REAL_EXPONENTIAL_CHEBYSHEV_ZERO_BOUND              PROVED
NAIVE_STEPANOV_CHAR0_MULTIPLICITY_SURPLUS          NONE
ARITHMETIC_STEPANOV_COMPRESSION                    OPEN
ADJACENT_PRIMITIVE_SUPPORT_EXCHANGE                FALSE
PROFILE_BOCKSTEIN_CLOSURE_EQUALS_2SATURATION       PROVED
FINITE_GLOBAL_HALF_SUM_REPAIR                      PROVED
ACTIVE_UNIFORM_2SATURATION_DEPTH                   OPEN
HEREDITARY_ADAPTED_HN_BOCKSTEIN_PACKET             OPEN
TAIL_JET_ALL_DIRECTION_DETECTION                   PROVED
TAIL_JET_AVAILABLE_HEIGHT_POWER                    9_OVER_5
TOTAL_POSITIVITY_IMPLIES_NEAR_SEMISTABILITY        FALSE
LOCAL_PACKET_HN_TRANSPORT                          DEFINED
LOCAL_PACKET_HN_TRANSPORT_SUPPLIED                 FALSE
CONSECUTIVE_LOCAL_KERNELS_GENERATE_F_OVER_Q        PROVED
INTEGRAL_LOCAL_COKERNEL_IS_SMITH_TORSION           PROVED
LOCAL_TRANSFER_GROUP_CONTENT_RATIO                PROVED
MINIMAL_LOCAL_WINDOW_BV_HEIGHT_POWER               3_OVER_2
MESOSCOPIC_WINDOW_BV_POWER_AT_BETA_11_OVER_20      19_OVER_20
SLIDING_WINDOW_MIN_SLOPE_TRANSFER                  PROVED
RESIDUE_SERRE_DUAL_KERNEL_MODEL                    PROVED
HN_DUAL_PROJECTION_REFORMULATION                   PROVED
SOBOLEV_CHRISTOFFEL_PROJECTOR_MODEL                PROVED
RANK_ONE_EXACT_SEMISTABILITY                       FALSE
CAUCHY_BINET_RANK_ONE_DEFECT_POWER                 27_OVER_10
MESOSCOPIC_WINDOW_NEAR_SEMISTABILITY                OPEN
MINIMUM_BASIS_PACKET_PRESERVES_MOD16               PROVED
FUNDAMENTAL_PACKET_BOUNDED_RATIONAL_INVERSE        PROVED
SHORT_MINIMUM_BASIS_FLAG_SUFFICIENT                PROVED
MINIMUM_BASIS_ALONE_CONTROLS_HEIGHT                FALSE
CONSECUTIVE_BALANCED_TOP_POTENTIAL                 SUBCRITICAL
CONSECUTIVE_BALANCED_COEFFICIENT_SHORT             FALSE
ACTIVE_ADELIC_EQUILIBRIUM_PROFILE                  OPEN
ARCSINE_ENDPOINT_EQUILIBRIUM_POWER                 21_OVER_20
THETA_EQUILIBRIUM_CRITICAL_SMOOTHING_POWER         1_OVER_20
THETA_INTERLACED_EQUILIBRIUM_LAYERS                OPEN
INTEGER_ARCSINE_LOW_ORDER_LOAD_LAYERS               PROVED
LOW_ORDER_LAYERS_IN_ACTIVE_ORDER_T_KERNEL           FALSE
THETA_PREFIX_COMPOSITION_TO_ORDER_T                 OPEN
THETA_EQUILIBRIUM_SAME_MAP_RETURN                  OPEN
THETA_PRODUCT_ADDS_ORDERS                           PROVED
THETA_PRODUCT_COMPRESSES_HEIGHT                     FALSE
EXP_GRAPH_GROUP_ENDOMORPHISM_AMPLIFIES_ORDER        FALSE
FROBENIUS_LIKE_THETA_ENDOMORPHISM                   OPEN
ORDINARY_L_PREFIX_COMPOSITION_TO_JT                 EXACT
PREFIX_COMPOSITION_RANK_COMPRESSION                 NONE
ARCSINE_PRODUCT_STRICT_EXPONENT_WINDOW              EMPTY
FOURIER_MOMENT_JET_IDENTIFICATION                   PROVED
PARSEVAL_COEFFICIENT_METRIC_IDENTIFICATION          PROVED
BLACKBOX_TURAN_NAZAROV_SUPPLIES_O_N_HN_DEFECT       FALSE
HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY              OPEN
AUTOMORPHIC_REALIZATION_OF_ACTUAL_JET_PACKET        OPEN
DIAGONAL_BINOMIAL_TENSOR_REALIZATION                PROVED
DIAGONAL_COORDINATE_LATTICE_PRIMITIVE               PROVED
DIAGONAL_TENSOR_IS_SL2_SUBMODULE                    FALSE
SU2_METRIC_EQUALS_ROY_METRIC                        FALSE
LOWER_POLE_HARMONIC_CORRECTION                      EXACT
SU2_PRIMITIVE_VOLUME_LOWER_BOUND                    OPEN
PARAMETER_FREE_SUBLINEAR_TRANSFER_EXPONENT          FALSE
FINITE_DIFFERENCE_LOG_TOEPLITZ_RECURSION            PROVED
BOCKSTEIN_DEPTH_EQUALS_DELTA2                       PROVED
POST_CLOSURE_MOD16_MARKER_TRANSPORT                 PROVED
MESOSCOPIC_DELTA2_LOGD_O_N                          OPEN
UNIVERSAL_PRIMITIVE_PROJECTION_LOWER_BOUND          1_OVER_COVOL_L
HN_RANK_PROPORTIONAL_PROJECTION_GAIN                OPEN
BIVARIATE_SOBOLEV_GRAM_SYMBOL                       PROVED
DERIVATIVE_NODE_FACTOR_SEPARATION                   PROVED
EXACT_BOUNDARY_NUMERATORS_RETAINED                  PROVED
DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR               PROVED
FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS      OPEN
FULL_PRINCIPAL_PART_TOEPLITZ_SYMBOL                 EXACT
SAME_ROY_METRIC_SOBOLEV_GRAM                        EXACT
BLOCK_CHRISTOFFEL_PROJECTOR                         EXACT
ADJACENT_NODE_FRACTION_FREE_RELATION                EXACT
MINIMAL_EXACT_LAYERWISE_STATE_DIMENSION             AT_LEAST_M
BOUNDARY_MATRIX_UNIFORMLY_IN_GL_M_Z                 FALSE
PRIMITIVE_EXTERIOR_VOLUME_LOWER_BOUND               OPEN
HIGH_RANK_GAMMA_GREATER_THAN_17_OVER_10             CLOSED
ADJACENT_TRANSFER_PRESERVES_PRIMITIVITY             FALSE
RANK_FOUR_SURVIVES_EXTERIOR_POWER_UNIFORMLY         FALSE
LOW_AND_MEDIUM_RANK_NEAR_SEMISTABILITY              OPEN
FULL_RANK_IMPLIES_LOGARITHMIC_DELTA2                 FALSE
FIXED_ODD_M_SQUARE_FAMILY_LINEAR_DELTA2             PROVED
THREEFOLD_REDUNDANCY_ODDNESS                        CONJECTURAL_FINITE_EVIDENCE
FULL_JET_GENERIC_CAPACITY_LOSS_POWER                27_OVER_10
GENERIC_CAPACITY_CLOSES_LOW_MEDIUM_RANKS            FALSE
STRUCTURED_FILTERED_JET_CAPACITY_FACTORIZATION      OPEN
UNIFORM_QUOTIENT_THETA_BOUND                        REDUCED_TO_FULL_DUAL
CAPACITY_TAIL_ARITHMETIC_DISCREPANCY                BYPASSED_BY_FULL_DUAL_THETA
TRUNCATED_HN_TAIL_LARGE_DEVIATION                   OPEN
FULL_DUAL_THETA_IMPLIES_ALL_QUOTIENT_BOUNDS         PROVED
RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS   PROVED
JET_THETA_LOCAL_CLT_IDENTITY                        EXACT
STRUCTURED_FOURIER_MINOR_ARC_ESTIMATE               OPEN
WRAPPED_INVERSE_ACTIVE_SCALE_EQUIVALENT_TO_RANK_ONE PROVED
SMITH_EXACT_PERIODS_REMOVE_SECONDARY_ARCS            FALSE
FALLING_FACTORIAL_CLEARING_IS_SUBCRITICAL            FALSE
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY                   OPEN
SCHANUEL_PROVED                                    FALSE

## Full-dual theta classification update

The previous three-way Archimedean search has collapsed to one active
supplier.  For every metric quotient `Q` of `L`, `Q^dual` embeds isometrically
in `L^dual`, and Poisson summation gives
`covol(Q)<=s^rank(Q) theta(sL^dual)`.  Thus one mean-scale full-dual theta
bound covers all primitive quotients.  In fact a rank-one `o(N)` first-minimum
bound already implies all exterior ranks through Minkowski, with only
logarithmic dimension loss.

For the literal jet map this theta bound is exactly the upper local CLT for a
product discrete Gaussian, including the Smith image-cell factor.  The open
Archimedean statement is a structured Fourier minor-arc estimate.  Projection
DPP/Fekete capacity controls a good coordinate section and the central main
term, but an explicit primitive shear family shows it cannot control every
primitive class.  The finite-place threefold-redundancy/Bockstein gate remains
independent and open.
