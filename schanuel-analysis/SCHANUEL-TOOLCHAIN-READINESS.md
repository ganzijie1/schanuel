# Schanuel toolchain readiness gate

## Decision

The toolchain is not yet mature enough to start a claimed proof of Schanuel's
conjecture.  It is mature enough for targeted tool development: the logical
reductions, hard test cases, candidate engines, and failure diagnostics are
already explicit.  Work should switch to a Schanuel proof as soon as one
pipeline below closes without assuming an equivalent period or transcendence
statement.

The T2 central certificate has also been corrected: the formerly targeted
fixed sign `m_B<0`, its positive Riccati orthant, and the residual target
`Pi_B>0` all have exact high-parameter counterexamples.  Central rank two is
not refuted at those points.  Its valid unoriented replacement is
`det(P_B P_B^T)=sum p_ij(B)^2>0` for all `B`, or a finite projective-minor
chart cover; both remain open.  Moreover, an exact hidden-fibre audit at
`B=5 -> 7` proves that even the complete current packet `P_B=K_BU_B` is not a
closed universal state: keeping it fixed leaves eight freely prescribable
next-packet directions and permits next rank one or two.  A valid proof must
therefore be orbit-specific and use an enlarged exterior/graph state; Gram or
current-minor inequalities alone cannot propagate the target.

The minimal repair is known at the first step.  Five consecutive central
packets form a `10 x 4` state; the observability-prefix ranks at `B=5` are
`2,4,6,8,10,10`, so every shorter state retains a full next-packet hidden
direction.  The five-packet observability matrix is invertible and produces
an exact `10 x 10` companion transition for `B=5 -> 7`, with the actual cap
state satisfying the transition and all five packet ranks equal to two.  The
all-parameter observability determinant and a central-Gram invariant region
remain open.

Exact modular certificates extend first-step observability to every
`5<=B<=18` on both parity branches.  The tested low-order/low-degree scalar
Ore recurrences for both `det O_B` and the zero-curvature multiplier have full
column rank and are excluded.  This is finite evidence only; it redirects the
all-order proof toward block Casoratian/LU or five-plane transversality rather
than a short scalar recurrence.

An all-parameter gauge reduction now removes the ambient connections from
the target: `C_B=F_(B+2)F_B^(-1)`,
`O_B^(5)=mathcal L_BF_B^(-1)` and `X_B=mathcal L_BJ`, with positive explicit
`det F_B`.  Thus the exact remaining theorems are the fixed-coordinate
five-plane Casoratian `det mathcal L_B!=0` and, independently,
`rank(L_BJ)=2`.  A fixed signed block-LU cone is refuted by exact pivot-sign
changes within each parity branch; a sign-indefinite or moving chart remains
possible.

The fixed-coordinate Casoratian has now been rewritten exactly in every
common legal projective chart.  If the five normalized planes are
`[I_2,A_(B+2j)]`, then `det mathcal L_B` is the product of the five chart
minors and the `8 x 8` determinant with block rows
`Delta A_B,...,Delta^4 A_B`.  This is an all-parameter identity and gives the
right asymptotic object.  It does not close the gate: `CommonFiveChartCover`
is open, the observed parity-dependent `B^(-25)` behavior is a finite
asymptotic candidate only, and `rank(L_BJ)=2` remains a separate theorem.
Consequently both all-`B` Casoratian nonvanishing and central rank remain
open.

An exact conditional order ledger narrows the asymptotic task.  Under the
candidate graph-entry weights, a pure Laurent model has tropical order 26
and therefore cannot yield a nonzero `B^(-25)` term.  With logarithmic
resonances the tropical order is 23, so a genuine order-25 leading term
requires identities `P_23=P_24=0` followed by `P_25!=0` and a uniform
remainder.  Deriving the required parity-specific polyhomogeneous expansion
from the growing nonautonomous product `F_B` is still open.

The necessary cancellations now have a conditional structural explanation.
If the actual graph entries have a depth-one harmonic normal form with only
`1,H_n` at the leading two levels, then rank bounds force `P_23=P_24=0`.
An exact model shows that the next coefficient can be nonzero, so order 25
is sharp for that normal form.  Allowing `H_n^2` destroys the rank argument
and can produce order 23.  Thus the remaining T2 supplier is specifically a
joint normal-form theorem excluding nested leading harmonic sums and giving
a remainder stable under four step-two differences.

Actual local-factor analysis shows why this normal form needs a genuine
regular-singular theorem.  A nonzero two-step colour path exists and produces
a bare `H_n^2-H_n^(2)` Dyson term, but the joint mode-colour residue has three
distinct eigenvalues on every positive ray, so that term may resum into
different powers.  The full joint frame also contains a positive-order
self-loop and is not yet regular singular.  The active T2 task is therefore
a non-diagonal `JointRegularSingularReduction`, followed by a Jordan-chain
audit on the endpoint-visible exterior bundle.

The RH extraction scope is the authoritative 803-module, 477,124-line
readable manifest, not the roughly 76,000-line compact edition.  Module-level
methodology partition is complete, while declaration-level semantic closure
is incremental.  The latest hidden-channel batch audits 13 modules, 3,884
lines and 39 interface nodes across whole-record, typeclass, coercion and
adapter channels; it explicitly leaves `full_census=false` and at least 790
modules outside that batch.

The next fixed batch closes the other ten `New/Reduction` modules, adding
3,341 lines.  Cumulative declaration-level coverage is 23/803 modules and
7,225/477,124 lines, so `full_census=false` remains mandatory.  Its useful
transfer is structural: a dual-semantics remainder object, a local-defect
logarithmic budget with one rational compensator, and the three-way
`IndexLe + CovolumeLe + HeightLe` product-formula merger.  These sharpen the
Roy obligation to a production-level per-prime defect bound for `D_N`; they do
not supply that bound.

The direct upstream suppliers add a second concrete transfer.  In the RH
chain, same-object near-isometry and a Hilbert--Schmidt second moment imply a
spread condition, and greedy covering produces logarithmically many
translates spanning almost all of the target.  This is now the preferred
specification for the Common--Roy distributed selector.  Separately, one
`err(p)` controls both local colength and surviving valuation, while a seesaw
constant independent of the input vector binds the analytic and integral
realizations.  The cumulative declaration-level slice is 32/803 modules and
11,720/477,124 lines; `full_census=false` remains mandatory.

The following supplier batch adds six modules and 5,302 lines, for a
cumulative 38/803 modules and 17,022/477,124 lines.  Its main methodological
result is an owner-preserving pipeline: exact amplitude-block identity,
geometric identity/complement partition, exact global-to-local orbital
identity, and a recursive nonnegative weighted sieve.  The unitary subgroup
action is proved before the Hilbert--Schmidt estimate.  Common--Roy currently
lacks precisely this stationary rational owner; real whitening would erase
the Smith/localization data.  Therefore `RationalWeightedRoyFrame` remains a
replacement specification, not a proved selector.

A further six-module, 5,111-line supplier audit raises the cumulative slice
to 44/803 modules and 22,133/477,124 lines.  It supplies the correct integral
quotient pattern: use the saturated image, retain its determinant/colength
relative to the original image, and build the near inverse on the saturated
owner.  Rational orthogonal complements are insufficient unless accompanied
by their complement lattice and exact index.  The resulting
`SaturatedRoyQuotientFrame` is now the preferred stabilization target because
its saturation determinant can be charged directly to `D_N`; the target is
defined but not proved.

The unitary selector transfer has a strict Roy-side boundary.  The current
multiplier orbit has spectral moduli `1,2,...,2^B`, so neither a fixed
positive metric nor scalar node normalizations turn it into a unitary orbit.
The active replacement is a rational weighted Parseval-frame theorem with a
common rational preconditioner, direct HS moment control, and subcritical
height/Smith ownership on the same endpoint.  This supplier is defined but
not proved.

At the finite minimal packet, the owner can nevertheless be stabilized
exactly.  The naked quotient and both individual mode maps fail to descend;
the orthogonal complement has denominator `37392`.  The saturated lowering
closure has rank ten, yielding a sharp six-direction lower bound in the
triangular graph class.  An integral `4+2` filtered stabilization attains it
with unchanged endpoint Smith factor two, integral nilpotent lowering and
quotient Gram determinant four.  What remains is no longer the finite
endpoint owner but a same-object indexed mode family on that stabilized owner
with weighted near-isometry, HS control, and uniform height/Smith cost.

The indexed family has now been constructed, and it gives a sharper no-go.
The two stabilized mode maps both have rank nine and share the same primitive
rank-three kernel `H`.  Moreover `H direct_sum H` lies primitively inside the
fixed ten-dimensional relation owner.  Therefore every corner retaining all
fixed owners annihilates `H` modewise, regardless of rows, weights or common
preconditioner; a positive frame lower bound is impossible.  Quotienting by
`H` returns exactly the original typed packet.  Owner-relaxed rank repair
needs at least two mixed target coordinates, but the finite witness loses two
primitive owners and its whitening violates lowering and windows.  The active
target is consequently an explicitly changed and paid owner, not a fixed-
owner stabilized frame.  A five-coordinate finite corner now supplies the
first part: it is homogeneous in levels, obeys one common nilpotent lowering,
and has full combined Gram rank.  Its owner-loss Smith factors are
`(1,1,2,2)`.  Compatible near-isometry/HS control, a based local square and
uniform saturated-owner cost remain open.

The seventh direct corpus batch covers all six `New/Determinant/Chain`
modules, 3,432 lines, raising the cumulative declaration-level census to
50/803 modules and 25,565/477,124 lines.  Its reusable architecture is an
exact based square and adjoint law, concrete triangle lifts, abstract chain
propagation, and determinant cancellation on one fixed finite owner.  The
chain induction consumes rather than supplies matching, nonzero weights,
first-edge injectivity, Rallis identities and small-ratio height.  The finite
typed Roy corner therefore still needs its first based square before this RH
machinery can be applied.

The eighth direct corpus batch reads all twelve `New/Determinant/Exchange`
modules, 8,762 lines, raising cumulative coverage to 62/803 modules and
34,327/477,124 lines.  It identifies the actual upstream boundary.  Matched
partners, row/column transport and a conditional `SquareLaw` are supplied;
the exchange constant `c` is nonzero.  But the square scalar is `kappa/c`,
and these modules do not prove `kappa!=0` or first-edge lift injectivity.
Plane removal works only along explicit adapted hyperbolic splittings and is
not an arbitrary changed-owner theorem.  Independently, the five-coordinate
Roy construction's stacked `42x12` map has Smith factors `(1^12)`, so finite
combined first-edge injectivity is closed.  The remaining local fields are
matched four-edge data on the new saturated owner, `kappa!=0`, and a
same-metric adjoint/Rallis identity.

The ninth direct corpus batch reads both `New/Determinant/Norms` modules,
1,253 lines, raising cumulative coverage to 64/803 modules and
35,580/477,124 lines.  It gives the missing nonvanishing architecture rather
than the missing Roy theorem itself: a vector-valued Riesz kernel fixes the
metric owner; normalized descent is the exact adjoint; sharp finite data plus
stable-range Rallis positivity prove lift injectivity; and explicit chosen-
place factors are nonzero.  The resulting identity has a nonzero global Gram
constant.  For Common--Roy this becomes `ChangedOwnerRoyRallisWitness`: the
matched square path must be identified with `F^*F` or the same positive
Rallis operator on the changed owner.  Primitive `F` alone does not identify
the Exchange scalar `kappa`, so `kappa!=0` remains open.

The tenth direct corpus batch reads four
`New/OneLift/ComparisonOperator` modules, 2,941 lines, raising cumulative
coverage to 68/803 modules and 38,521/477,124 lines.  It supplies an explicit
finite-index owner-change architecture: divided lattices modulo the squared
uniformizer, a based Hermite glue matrix with a scaled integral inverse, an
exact unique congruence-orbit indicator identity, and a twist-independent
injective period map that forces the comparison factor to be nonzero.  The
corresponding Common--Roy contract is `RoyDividedLatticeGluing`: realize the
two 2-primary owner-loss factors over `Z/4Z`, construct the product-endpoint
identity and period map, and charge both factors exactly once.  The finite
Roy corner supplies Smith type `(1,1,2,2)` and a primitive first edge, but it
does not yet supply that mod-four gluing or period identity.  Thus the
matched-square scalar remains open.

The finite changed-owner square itself is now explicit.  Lowering and window
compatibility force supplementary chains of dimensions two and three, and
the resulting injective edges admit a smallest common free owner `D=Z^24`
with literal integral equality `j0 g0=j1 g1`; hence its intrinsic finite
square scalar is `lambda=1`.  This does not identify the RH Exchange/Rallis
scalar.  The common path has Smith factors `(1^9,2,2,2)`, so its cokernel
contains `(Z/2)^3` and the minimal square is not primitive.  This new
2-primary extension cost is distinct from the earlier owner-loss Smith type
`(1,1,2,2)`.  Both must be carried separately into the mod-four gluing and
same-metric positive-Gram construction.

The eleventh direct corpus batch reads `LineCoordinates`, `FirstFactors` and
`GluedForms`, 2,169 lines, raising cumulative coverage to 71/803 modules and
40,690/477,124 lines.  It couples three fields that must not be separated:
one Weyl coordinate vector carries the determinant identity, norm, degree
and denominator; one normalization scalar gives conductor-away integrality
and untwisted archimedean size; and glued descent charges an explicit
`denominatorExponent`.  The Roy transfer is `RoyLineFactorGluing`: construct
these fields for the same `Z^24` common path while carrying both independent
2-primary ledgers.  Neither the finite scalar `lambda=1` nor Smith data alone
supplies this analytic normalization.

The twelfth direct corpus batch reads the four remaining
`New/OneLift/ComparisonOperator` modules, 3,557 lines.  Cumulative coverage is
75/803 modules and 44,247/477,124 lines, and that directory is now complete.
Its reusable theorem pattern is finite peak separation: exact exchanges
produce finitely many concrete test functions; sparse theta estimates
approximate a nonzero model at every peak; an isolation inequality and
reproduction formula then prove that vanishing of all test pairings forces
the selected good form to vanish.  The Roy contract `RoyPeakSeparation`
requires an actual normed endpoint, finite integral tests from the `Z^24`
square, a uniform isolation margin and a reproducing identity.  None is
implied by the algebraic scalar `lambda=1`.

The thirteenth direct corpus batch reads the two top-level `New/OneLift`
modules, 1,403 lines, raising cumulative coverage to 77/803 modules and
45,650/477,124 lines.  It replaces the refuted fixed-owner mode-frame target
by a more faithful object: a positive same-owner comparison operator
`U=c*glue*glue^*`, written once as a tight integral rank-one frame.  Projection
is norm-nonincreasing only after removing an explicitly defined false-lift
subspace using a central idempotent and normal Hecke polynomial.  The Roy
contract `RoyComparisonOperator` must construct this operator on the actual
`Z^24` selected quotient, retain both 2-primary denominator ledgers and apply
determinant compression there.  The finite square alone supplies none of the
metric, false-relation or denominator fields.

A second semantic pass over these same two batch-13 modules sharpens the
consumer contract.  Prescribed point data must occur in the actual theta
descent; central-idempotent self-adjointness and Hecke normality must control
false-lift projection at every embedding; and the same comparison operator
must carry integrality, archimedean bounds and determinant compression.  The
finite Common--Roy character model has none of those analytic fields, so its
coupled projection cannot yet enter the direction-saving height inequality.

The finite mod-four transfer has now been constructed on the actual defect
representatives.  Three path Smith-2 factors and two independent old-owner
factors each admit an `H^2=2I` divided glue block; lowering acts trivially on
all five mod-two defect classes.  Their product gives an exact 32,768-term
endpoint identity and a twist-independent injective finite permutation map.
This is not the analytic period map.  In the declared positive metric, the
common path Gram is not `F^*F` (already modulo four), but there is an exact
decomposition `F^*F=A^*A+W^*W` with `rank(W)=10`.  Thus the next
`RoyComparisonOperator` must incorporate at least ten real metric directions
while paying the two finite Smith ledgers separately.

The finite `RoyComparisonOperator` prototype is now closed.  The rank-ten
correction has a primitive HNF row basis and an integral positive metric
`M` with determinant 1900 and Smith list `(1^8,10,190)`.  Its invisible
rank-two kernel is lowering-stable and admits an integral quotient section.
The weighted embedding `G` satisfies `G^*G=I`; its positive projection has
minimal clearing scalar `c=det(F^*F)=2288515494` and `U=cP` obeys
`U^2=cU`.  The 32,768-state finite period permutation also embeds as a graph
projection, so one even scalar clears both projection denominators.  This
does not merge the two independent Smith ledgers, and the odd Gram-inverse
factor is a new cost.  Most importantly the metric and period blocks are
still an orthogonal direct sum: no analytic comparison/Rallis coupling or
uniform bound has been proved.

That orthogonal-direct-sum limitation is now removed at finite level.  Ten
explicit Walsh vectors inside the 32,768-state `PeriodFinite` model, two for
each mod-four block, carry the metric `M`.  Their graph gives the same-object
identity `G_c^* diag(I_24,M) G_c=F^*F`; the positive projection has genuine
off-diagonal coupling rank ten and clearing denominator `2288515494`.  Its
period-test kernel is exactly `K=<e0+e9,e1+e10>`, while the Common--Roy path
detects both directions, so the full finite glue is injective.  Lowering on
the window is rank-two, square-zero, has Smith factors `(2,4)`, and vanishes
modulo two.  The canonical compressed lowering commutes with the projection
but costs denominator `381419249`; the natural integral lowering has
commutator rank six.  This is only a coupled finite prototype.  A genuine
group-ring character action, all-test analytic kernel identification, Rallis
formula and uniform height surplus remain open.

The finite character layer is now exact.  The endpoint group is
`(Z/4 x Z/2)^5`; the ten active Walsh modes are genuine real order-two
characters.  One integral group-ring element is evaluated by all 32,768
characters, and their common kernel is exactly
`K=<e0+e9,e1+e10>`; the ten active evaluations already suffice.  Finite
descent is pairing with the same defining character kernel.  This closes the
finite-test part of `RoyIntegralMeasureLine` and `RoyFalseRelationTower`,
but exposes two exact costs: the active central fixed subspace is zero, and
the ten-line projection has denominator 16384 (one character costs 32768).
A nonzero central line and once-paid normalization remain open.

The fourteenth direct corpus batch reads three Hecke-value modules, 1,264
lines, raising cumulative coverage to 80/803 modules and 46,914/477,124
lines.  It supplies a label-sensitive finite arithmetic pattern: all twists
of one modulus evaluate the same conductor-away integral group-ring element;
the same normalized algebraic part has controlled conjugates; and a unitary
central action fixes the selected lift line so its projection denominator is
paid once.  The transfer `RoyIntegralMeasureLine` would put such a character
action on the 32,768 finite endpoints and attach the exponential labels by a
compatible evaluation map.  Neither that action nor the logarithmic label
map currently exists, so OM-4 and Gate I remain open.

The fifteenth direct corpus batch reads the character-lift and norm modules,
1,418 lines, raising cumulative coverage to 82/803 modules and
48,332/477,124 lines.  It shows the exact analytic coupling that the finite
prototype lacks: normalized descent is inner product with the same theta
kernel defining the selected character-lift line; Galois conjugates stay in
that family; and Rallis identifies its norm with explicit nonzero Hecke and
local factors.  The transfer `RoyCharacterLiftLine` therefore requires an
actual label-preserving adelic character and theta kernel whose finite datum
factors through `PeriodFinite`.  No such character/kernel exists in the
current construction.

The sixteenth direct corpus batch reads the three remaining Hecke-value
modules, 1,833 lines.  Cumulative coverage is 85/803 modules and
50,165/477,124 lines, and that directory is now complete.  The endpoint
period has an exact local insertion factor; twisted/untwisted values are a
real nonzero ratio inside one integral algebraic-part family; and an explicit
integral test form converts jet divisibility into an inverse-ratio height
bound with a positive `directionAmount` subtraction.  The Roy transfer
`RoyTwistedRatioHeight` requires a regular label-twist family, exact local
factors and a test pairing whose direction surplus beats the comparison
projection denominator.  Those fields are absent from the finite prototype.

The seventeenth direct corpus batch reads all three false-lift modules, 2,738
lines, raising cumulative coverage to 88/803 modules and 52,903/477,124
lines.  It explains what would justify quotienting the rank-two metric kernel:
local row shears and hyperplane sums promote block-datum vanishing to every
finite datum; a quantitative small-root Hecke equation propagates descent
vanishing up a hyperbolic tower; the resulting false-lift product periods
vanish.  The transfer `RoyFalseRelationTower` must prove these all-test
period identities for `K=<e0+e9,e1+e10>`.  Until then `K` is metric-invisible,
not an actual exponential-relation subspace.

The eighteenth direct corpus batch reads all six `Lib/Adelic/Adeles`
modules, 3,982 lines, raising cumulative coverage to 94/803 modules and
56,885/477,124 lines and completing that directory.  The standard additive
character is a nondegenerate finite-adele pairing, and the diagonal number
field is exactly its own annihilator in the full adeles.  Idempotent support
plus strong approximation globalizes data at a chosen nonempty place set;
the semilocal retraction preserves measure and conjugation; and the idele
product formula converts local index into archimedean height.  The transfer
`RoyAdelicCharacterCompiler` must realize the five finite endpoint blocks
as residue data of one star-stable conductor while preserving exponential
labels, PeriodFinite, lowering and the comparison glue.  That map is absent.

The direct-corpus scan is now superseded as the primary reading order by the
1582-page `rh-lean-roadmap` book at commit `dd9c165`.  Its 495-page main text
organizes the proof into nine mathematical interfaces, while its long
appendix and Lean declaration index support targeted verification.  The 94
modules and 56,885 lines already audited remain valid local evidence, but the
remaining 709 modules will not be read lexicographically merely to increase a
coverage percentage.  Progress is now measured by closed proof interfaces:
window localization, character isolation, theta multiplicity, whole-lattice
divisibility, once-paid division, common-dual gluing, the finite/archimedean
slope sandwich, VWin, and synchronized witnesses.  The source is anonymous
at the organization level, has not been reviewed by a human expert, and has
63 Part VIII outline proofs that still point to Lean.  Hence the book is the
primary map, not a substitute for exact source checks.

The first methodological transfer from that map is a same-object pipeline:
local multiplicity -> whole-lattice divisibility -> once-paid division ->
common dual pairing -> exact slope change -> archimedean upper bound.  For
Schanuel this still lacks a label-sensitive arithmetic realization, a local
valuation theorem detecting a putative algebraic relation, a return to the
actual CommonRoy endpoint, a sufficiently strong archimedean height bound,
and a VWin analogue for residual torsion.  Gate I remains open.

The first dependency-guided deep read, Chapters 18--25, closes the RH
same-object methodology at book level.  Character-dependent local row
lattices are glued into one global row lattice; all local divisibility
budgets form one fractional ideal; the actual column lattice is shifted once;
local valuation cancels that shift; and every row then pairs into the same
global dual.  The mean-slope change of this divided column is exactly the
finite log-prime budget.  A Bost--Chen family slope inequality and two frame
estimates bound that same object at the complex places, after which the
square-root chain length balances the normalized errors.  CommonRoy still
lacks the label-sensitive global row/column realization, local gain, frame
estimates and return to the original exponential endpoint, so this extraction
sharpens the target without closing Gate I.

The book-guided Part III read now closes the readable theta-multiplicity
dependency chain itself.  Its reusable mechanism is: Dwork/Frobenius phase
normal form; determinantal Hasse contraction with hard column capacities;
three factorial supplies minus explicit formal-group and digit losses; descent
from every coefficient to the whole integral lattice; an exact integral
Hecke intertwining polynomial with a once-paid exchange price; and prefix
induction choosing the better ordinary/enhanced gain at each layer after one
initial allowance.  This yields a nine-field target
`SchanuelThetaMultiplicityProvider`.  The required label-sensitive kernel,
rank-defect differential symbol, same-object CommonRoy return and
archimedean contradiction are all absent, so no unitary-group theorem is
silently rebranded as a transcendence theorem.

The Part VI read resolves the role of VWin.  It is a weighted total-length
bound with three separately owned budgets: the 2-adic contribution, the
negative conjugation eigenspace, and the positive eigenspace.  A common
window exists because a finitely generated twisted cokernel has only finitely
many `ell`-adic centres; all supplier exceptional balls are unioned before
the scale is selected.  The hard positive part uses two-sign graded
deformation, two-sided orbit rigidity and one nonzero global trace-difference
integer to pay local valuations once.  The exponent 401 is downstream cover
slack (`377+24`) for twists through `x^400`, not a torsion or transcendence
threshold.  A Schanuel transfer therefore needs a genuine
`SchanuelResidualWindow`; CommonRoy has no common tower operator, sign split,
rigid global integer or same-object archimedean domination yet.

For T2, the discrete Levinson literature has been audited as a downstream
supplier.  Benzaid--Lutz requires an L-diagonal form plus dichotomy and
perturbation growth; Janas--Moszynski permits weighted/Stolz variation and
oscillating coefficients; the singular-limit variant permits a zero limiting
eigenvalue.  None constructs the missing non-diagonal regular-singular gauge
for the actual ten-dimensional operator.  `JointRegularSingularReduction`
must first supply bounded variation, separated blocks and a summable,
four-difference-stable remainder; only then may
`DiscreteLevinsonPropagation` be invoked.

The actual ten-dimensional T2 operator now has a first exact irregular
reduction.  The diagonal Newton gauge
`D(e)=diag(1,1,e,e^2,1,e,1,1,1,1)` lowers the largest order from `e^3` to
`e`, and the complete order-one layer is explicit.  It also proves a sharp
no-go: the self-loop `(3,3)` remains `12 z^2 e+O(1)`, whose order is
unchanged by every diagonal power gauge.  A determinant-one constant shear
isolates the rank-one `e^3` source but does not remove this loop.  Therefore
the next T2 supplier must be a genuinely non-diagonal polynomial/rational
gauge, or a proof that the corresponding Newton block is a conjugacy
invariant; regular-singular Levinson propagation is still downstream.

That non-diagonal leading reduction is now explicit.  The actual weighted
leading matrix has rank two and minimal polynomial
`x^2(x+12z^2)`, with the basis-free splitting
`A_1=-12z^2 Pi+N`, `rank Pi=rank N=1`, `Pi^2=Pi`, `N^2=0` and
`Pi N=N Pi=0`.  An invertible rational `P(z)` gives
`P^-1 A_1 P=-12z^2 E_00+E_31`.  Hence the slope-one scalar block is isolated
from a square-zero arrow but cannot be removed by any gauge regular at
infinity.  For varying endpoint parameters the leakage is
`O(|z-z'|)` on compact positive intervals.  Exact lower-order block
diagonalization, accumulated leakage and four-difference uniformity remain
open; Levinson is still premature.

The complete order-zero homological equation is now explicit.  A
near-identity Schur correction separates the slope-one scalar through order
zero, giving `-12z^2 e+2(8z^3+87z^2-4)+O(e^-1)` uniformly on compact
positive `z`-intervals.  The next split is obstructed: between the
square-zero block `{1,3}` and the zero-leading remainder, the cokernel
projection contains the constant resonant coefficient `(1,2)=-32/5`, with
every other first projection zero.  Slow variation `z_out=z+eta/e` does not
change it.  Pure basis connections telescope exactly across four steps, but
the actual dynamics interlace those connections, so no accumulated-remainder
theorem follows.  The next T2 object must retain this arrow in a minimal
enlarged resonant state and determine its growth before Levinson or exterior
conclusions are attempted.

That minimal enlargement is now explicit.  Coordinate 2 joins the chain
`1 -> 3`, giving the three-dimensional state `E={2,1,3}`.  Its actual
`e^1+e^0` dynamics has block form `[[C,0],[d,-10]]`, with `C^2=I`.
A unique affine-linear shear solves the shifted gauge equation because
`det(10I+C)=99`, and reduces it exactly to `diag(C,-10)`.  Hence this
extension contributes polynomial degree at most one, not logarithmic or
factorial growth.  The four-step dynamical transfer has degree one on
`Lambda^1` and `Lambda^2`, degree zero on `Lambda^3`, uniformly for
varying positive parameters.  The unresolved input is now precise:
negative Laurent layers and coupling to the other seven coordinates may
amplify the discarded remainder, so full ten-dimensional summability and
Levinson hypotheses remain open.

The full negative-layer audit refutes closure of that three-dimensional
state.  Applying the actual ten-dimensional transfer before the polynomial
shear regenerates a positive `eN` term with `N^2=0`; the zero layer couples
to exactly the additional coordinates `0,4,5`.  Coordinates 4 and 5 have
nonzero same-slope residual determinants `112/9801` and `40/3267`, so the
minimal resonant state contains `{1,2,3,4,5}`.  Coordinate 0 has a different
slope and needs a new Schur separation, giving the six-coordinate active
closure `{0,1,2,3,4,5}`.  The true four-step remainder is `Theta(e^2)`,
with exterior remainders growing through `Theta(e^4)`.  It is not summable;
the next target is a six-state reduction with uniform four-step `O(e^-2)`
remainder or an exact telescoping identity.

The minimal actual `q=2` packet refines this from a specification to a
no-go boundary.  A dyadic metric-only preconditioner attains frame interval
`[4/5,6/5]` and controlled weighted HS moment, but loses all four relation
directions.  Enforcing relation-kernel preservation together with lowering
and nested windows forces a scalar old-window block and condition number
strictly above `12/5`; hence `epsilon<7/17` near-Parseval is refuted.  The
next viable design must modify or stabilize the typed owner, rather than
improve the same packet's rational approximation.

## Readiness matrix

| Capability | Evidence | Status | Blocking obligation |
|---|---|---|---|
| Exact target and counterexample reduction | `EXPONENTIAL-ALGEBRAIC-REDUCTION.md` | Ready | None: essential counterexamples reduce to `ecl(emptyset)` and finite Khovanskii certificates. |
| Quantitative criterion | `EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md` | Corrected, not ready | The former universal jet lower bound is false; the missing object is a nonzero determinant/resultant built from the Roy-small auxiliary family, the Khovanskii certificate, and low-transcendence algebraic-locus data. |
| Arithmetic construction engine | S-unit, weak approximation, height, lattice-slope, Fock/Gram audits | Partial | No theorem converts a small value at the chosen complex embedding into the required global covolume/height gain. |
| Algebraic/motivic linearization | `KUMMER-TENSOR-WEIGHT-GATE.md` | Ready through every finite degree | Numerical period evaluation is not known to respect the weight torus; asserting this is already equivalent to the two-logarithm test. |
| Analytic auxiliary-function engine | Padé, Hadamard, holonomy, ramified-pullback and double-grid studies | Strong diagnostic, not closed | Every certified family either has nonpositive normalized budget or lacks a rigorous full-domain radius and a relation-sensitive extra branch. |
| Base-case pressure test | `log 2`, `log 3` suite | Not ready | Neither algebraic independence nor the irrationality of `log 2 * log 3` has been proved. |
| Generalization mechanism | Kirby + corrected Roy restricted criterion | Conditional | Requires `D1-EAAC(l)`: combine the universal Roy-small family with the Khovanskii certificate and assumed low-transcendence locus to obtain a distinct nonzero arithmetic object. |
| Formal verification | `formal/ParameterGap.lean` and RH Lean audit | Early | No formal statement or proof of corrected `D1-EAAC`, Kummer weight stability, or a closing determinant inequality. |

## Proof-entry criterion

Enter the Schanuel proof phase when at least one of the following is established
with all hypotheses checked:

1. **EAAC route:** a depth-one exponential-algebraic arithmetic criterion with
   an explicit nonzero object formed from the Waldschmidt--Roy small auxiliary
   family, the Khovanskii certificate, and the assumed low-transcendence locus,
   plus a strict arithmetic/analytic height contradiction;
2. **Kummer route:** an unconditional numerical weight-stability theorem that
   first passes `log 2, log 3` and then extends functorially to finite Khovanskii
   systems, without assuming a period conjecture equivalent to the target;
3. **determinant route:** a certified auxiliary-function family with a strict
   normalized arithmetic/analytic margin, a nonzero determinant, and a
   dimension-uniform extension.

Passing only the two-logarithm test is necessary but not sufficient for full
Schanuel.  Conversely, a theorem merely equivalent to Kummer period
injectivity does not count as a new proof tool unless it is independently
proved.

## Current priority

The shortest general route remains the corrected depth-one `EAAC`.  RH-repository work is
therefore selective from this point onward.  Priority goes to modules that can
supply one of:

- a specified-archimedean-place height lower bound;
- a resultant or multiplicity estimate preserving Roy bidegrees;
- a quotient-lattice slope inequality with explicit determinant gain;
- a relation-sensitive Fock/Gram or tensor construction whose denominator
  cost is subcritical;
- a local-to-global propagation theorem for isolated exponential systems.

Frobenius, Satake/Iwasawa, and automorphic modules are audited only when they
feed one of these interfaces.  Broad import closure by itself is no longer a
gate.  If a Schanuel attempt reaches a precise missing lemma, the workflow
returns to the RH corpus or external literature to fill that lemma, then
resumes the proof attempt.

## Targeted height-transfer result

`RH-HEIGHT-TO-EAJLB-AUDIT.md` checks the most relevant registered
product-formula, root-grid, and Moriwaki modules.  The reusable pieces are real:
finite-place product formulas, roots-of-unity separation, section lattices, and
conditional height/slope assembly.  Their separation points are selected
algebraic or geometric points, however; they are not anchored to the fixed
complex Khovanskii solution.

The readiness gate is therefore sharpened to one named interface:
`AnchoredCertificatePropagation(K)`.  It must construct a nonzero global object
whose distinguished archimedean contribution is controlled by jets at the same
fixed `xi`, while retaining the separate Roy bidegrees and paying all other
places.  No inspected RH theorem currently supplies this interface.

The apparent workaround of replacing the fixed point by a shrinking
archimedean neighborhood is excluded, at the required scale, by
`ANCHORED-MASS-DILUTION-BARRIER.md`.  Continuity controls a ball whose mass is
at most a power of the already exponentially small jet; division by this mass
destroys the Roy exponent.  Candidate constructions must now provide a
discrete norm/trace/resultant, fixed-mass structural propagation, or a
coefficient-controlled interpolation identity.

Two additional boundaries are now explicit.  First,
`ALGEBRAIC-RESULTANT-ANCHORING-BARRIER.md` shows that the polynomial
certificate quotient remains positive-dimensional; the nonzero exponential
Jacobian does not create a finite algebra from which an ordinary norm could
anchor `xi`.  Second, `TWO-LOG-AXIS-TRANSCENDENCE-BASELINE.md` gives an
unconditional lower bound by specializing to powers of `2` and applying a
single-logarithm transcendence measure.  The sharpened 1978 measure gives
exponent `N^3.6`, versus the former comparison scale below `N^1.3`.  Future work
must amortize the polynomial-degree cost across simultaneous grid jets rather
than treat one value independently.

`CONFLUENT-EXPONENTIAL-DETERMINANT.md` supplies the first such collective
object.  It identifies the logarithmic-axis jet matrix with a doubly confluent
minor of `exp(xy)` and proves a cancellation-free factorial/Vandermonde lower
bound.  Qualitative nonvanishing is therefore closed without a high-degree
transcendence measure.  Its raw determinant cost is still quadratic in the
coefficient-space dimension (`D about N^1.7`), so the next gate is specifically
quotient-slope amortization, sparse effective dimension, or an oversampled
least-singular-value estimate.

## Logical correction

`EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md` supersedes the former universal
jet lower-bound specification.  Waldschmidt's theorem constructs Roy-small
polynomials for every genuine exponential tuple, so those polynomials cannot
be contradicted.  They must instead be combined with a Khovanskii certificate
and the assumed low-transcendence algebraic locus to produce a different
nonzero global object.  All height, determinant, and slope tools below are now
evaluated against that corrected interface.

`LOW-TRDEG-RESULTANT-OBJECT.md` now supplies the first logically valid object
for the two-logarithm contradiction.  Under an irreducible relation
`G(log2,log3)=0`, it norms a Roy-small jet along the curve using
`Res_V(G,Q)`.  Hermite--Lindemann proves this resultant polynomial is nonzero,
and the Roy-small branch survives in its archimedean upper bound.  The current
lower bound at `log 2` still costs about `N^3.6`, so the remaining
gate is simultaneous resultant amortization rather than construction of an
individual anchored object.

`ROY-PARAMETER-RESULTANT-BARRIER.md` proves that this deficit persists for
every admissible Roy parameter tuple.  Even a hypothetical Bezout-strength
lower bound with cost `degree * logarithmic height` has exponent
`t_0+max(1,t_0,2t_1)`, which is always at least
`(1+t_0+t_1)/2>u`.  A closing estimate must remove that product, replacing it
by a maximum-like cost or a genuine per-factor amortization.

`CLASSICAL-MULTIPLICITY-CRITERIA-AUDIT.md` checks the standard route through
Philippon and Laurent--Roy derivative criteria.  Their local zero-dimensional
and proper-intersection language matches the corrected polynomial family, but
their arithmetic Bezout budget retains the same supercritical degree-height
factor.  The unresolved regime is exactly simultaneous translations plus
multiplicities when the `N^2.65` jet conditions exceed the `N^1.7`
coefficient-space dimension.

`EXPONENTIAL-BRANCH-SELECTOR.md` isolates the information lost by the algebraic
norm.  For a hypothetical relation `G`, the companion-matrix function
`det(exp(C_G(U))-3I)` vanishes at `U=log 2` and analytically selects the branch
with exponential value `3`.  The next candidate engine is therefore a mixed
Roy-jet/matrix-Pade determinant.  Its unresolved requirement is an integral
normalization with maximum-like, rather than degree-times-height, cost.

`FINITE-RANK-SELECTOR-AMORTIZATION-BARRIER.md` closes the most immediate
amplification attempt.  In a fixed degree-`d` split curve algebra, every
monomial of `det(H+sum_i T_iM_(q_i))` uses the selected branch exactly once,
so it contains at most one Roy-small/selector-small factor regardless of how
many `q_i` are inserted.  Repeating or prolonging the representation repeats
the Pade normalization cost at the same rate.  The next viable engine must
therefore aggregate Roy jets before the finite curve norm, prove sublinear
shared-denominator growth, or use a genuinely infinite-dimensional
determinant/slope construction.

`RH-INFINITE-DETERMINANT-TRANSFER-AUDIT.md` checks whether that last option is
already present in the RH corpus.  The inspected trace-class chain proves
analytic summability by Hilbert--Schmidt factorization, while the nuclear
bound is finite-dimensional and the HN library controls finite arithmetic
lattices.  There is no Fredholm determinant with integral exterior
coefficients and no theorem compressing their common denominators.  The
missing bridge is now named `ArithmeticNuclearSlopeDeterminant`: it must join
the simultaneous Roy evaluation operator to an integral exterior lattice and
accumulate many small singular directions at maximum-type or sublinear
normalization cost.

`SIMULTANEOUS-RESULTANT-ONE-FUNCTIONAL-BARRIER.md` gives a concrete finite
model of that missing bridge.  Independent resultants form an integer
coefficient matrix, and Taylor translation at `log 2` preserves its
determinant.  Roy smallness controls only the value column; all derivative
columns remain uncontrolled because differentiation along the algebraic curve
is not the exponential vector field.  Hadamard expansion then pays the other
columns separately and recreates the forbidden `N^(t_0+h)` cost.  Therefore
oversampling many small resultants is insufficient unless one obtains many
independent small functionals, compressed complementary minors, or a
jet-compatible algebraic norm.

`DERIVATION-HANKEL-FULL-RANK-CERTIFICATE.md` supplies a new exact arithmetic
tool.  The full Hankel determinant of the jet sequence
`(D^kP)(z,w)` factors into leading coefficients, factorials, and a confluent
Vandermonde on the integer exponent nodes; it is independent of `z` and is a
nonzero integer at nonzero integer `w`.  Consequently every Roy-small
auxiliary polynomial must have derivation rank larger than half the controlled
jet length, about `N^1.25` for the current parameters.  The maximum rank is
still `N^1.7`, so there is no contradiction yet.  The exact factorization also
rules out a raw rank drop caused only by `G(log2,log3)=0`: the spectrum is
intrinsic to `P`.  The positive target must instead be a genuinely coupled
two-operator or mapping-cone sequence in which `G` contributes new equations;
it cannot preserve the original jet sequence unchanged and simultaneously
claim lower rank.

`DISCRETE-FLOW-CURVE-MODULE.md` identifies the correct second operator and an
additional algebraic obstruction.  The infinitesimal Roy derivation cannot
descend after `W=c!=0`: the differential closure of `(W-c)` contains both
`W-c` and `W`, hence the unit.  By contrast the discrete flow
`T_U:P(Z,W)->P(Z+U,2W)` is algebraic and generates exactly the `m`-grid family
`(D^kP)(mU+V,3*2^m)` in `Q[U,V]/(G)`.  This two-index curve module is now the
preferred concrete carrier for a future torsion/exterior class.  Its remaining
gate is still a nonzero integral minor whose shared normalization is
sublinear in the number of accumulated small entries.

`ROY-2013-CURVE-QUOTIENT-AUDIT.md` gives the first favorable parameter window.
Roy's proved `Ga x Gm` theorem balances `TU` against `D^2Y`; with the current
parameters its required smallness exponent is about `2.0399`, far above the
available `1.0833`.  Replacing the ambient Hilbert scale by that of the fixed
curve would lower the formal threshold to `1.0399`, leaving a genuine margin
about `0.0434`.  The replacement is not automatic because the invariant
vector field is transverse to every fixed specialization `W=c`.  The precise
positive target is now a multi-map curve Chow estimate using all discrete
maps `(U,V)->(mU+V,3*2^m)` and retaining multiplicity `T_eff` at Hilbert cost
`O_G(D)`.

`JET-TUPLE-NO-HILBERT-DIMENSION-DROP.md` then closes the naive form of that
target.  The first `deg_W(P)+1` specialized invariant jets recover all
`W`-coefficient polynomials through a constant operator Vandermonde, and this
recovery remains injective after substitution into the hypothetical curve.
Because `s_0>t_1`, the Roy jet range already contains the full recovery tuple.
The effective dimension is therefore still `N^(t_0+t_1)`, so the favorable
curve-only threshold `1.0399` cannot be retained by a linear quotient.  Any
remaining route must be nonlinear in exterior classes or compare different
scales `P_N`.

`STRUCTURED-DIFFERENTIAL-BEZOUT-TARGET.md` proves a new qualitative fact for
an optimized subbox: the translated invariant jets have no common zero in
`C^2`.  The proof applies Philippon's `Ga x Gm` multiplicity estimate with
`t_0<kappa<min(u,s_0)`, `t_1<mu<s_1`, and `mu+t_1<kappa`; the standard tuple
admits `kappa=1.225`, `mu=0.6`.  This does not supply the needed arithmetic
certificate.  In fact the corresponding relation-free maximum-height Bezout
bound is impossible, because combined with Waldschmidt's unconditionally
small auxiliary polynomials it would give an unconditional contradiction.
The corrected target is `SDB_G`: an identity
`a=cG+sum b_(m,k)q_(m,k)` whose small multiplier bound uses the hypothetical
curve module `Q[U,V]/(G)` essentially.  This logical dependence on `G` is now
a mandatory regression test for every proposed closing determinant.

`CURVE-CERTIFICATE-QUOTIENT-LATTICE.md` converts `SDB_G` into a precise
finite-dimensional slope problem.  For a truncated curve Macaulay map
`Phi_E`, certificates modulo polynomial syzygies form the rank-one quotient
`Q_E=Phi_E^(-1)(Z*1)/ker(Phi_E)`.  Oversampling controls the large syzygy
lattice but says nothing about the first minimum of this quotient; that is why
a naive Siegel-lemma count would falsely contradict Waldschmidt.  The RH
`DualLattices` corpus supplies Smith normal form, local cokernel-length equals
determinant valuation, and exact-sequence length multiplication.  It does not
supply the missing archimedean bound for the first minimum under evaluation at
`(log2,log3)`.  The required transfer theorem is now exactly an adelic
first-minimum estimate for `Q_E`, with the curve `G` essential at both finite
and infinite places.

The existing `Formalism/LatticeSlopes` results reduce that transfer further:
`DegQuot` and `ShortVector` show that it suffices to prove
`log covol(Q_E)=O_G(N^kappa polylog N)` for `kappa<u`.  Evaluating a short
coefficient vector costs only `O_G(N^t_0)` in logarithmic norm, and
`t_0=1.2<u=1.3`.  What is absent is not generic HN formalism but a structured
cancellation bound between the covolumes of the certificate lattice and its
syzygy sublattice.

That quotient covolume is now explicit.  For the Macaulay row extension
`A=[B;c]`, Smith normal form and Cauchy--Binet give
`covol(Q_E)=||pl_prim(B)||/||pl_prim(A)||`; all determinantal gcds cancel.
This corrects the earlier focus on unit certificates, since the contradiction
allows any nonzero integer constant.  Fair finite tests with the same
`span{1,V}` multiplier space show a large curve improvement only in the first
tiny sample and almost none after six jets.  The remaining theorem is an
adjacent primitive-Plucker norm-ratio bound specific to the discrete-flow
Macaulay matrix.

The same formula gives a sharp regression test: Roy smallness implies
`log covol(Q_E)>=N^u-O_G(E+log s)` by projecting the output evaluation vector
onto `ker B`.  Thus the desired curve theorem must prove a genuinely
contradictory subcritical upper bound from `G(x,y)=0`; no relation-free HN,
Siegel, or minor estimate can do so.

## Current verdict

As of 2026-11-25, the proof-entry criterion is not met.  The decisive missing
object is a curve-conditioned simultaneous arithmetic determinant/intersection
theorem, not more RH zero information.  An individual Roy jet, an individual
curve norm, a fixed-rank multivariate selector, and a relation-free structured
Bezout certificate are now all excluded as closing objects for the certified
system `exp(x)=2`, `exp(y)=3`.

## Adaptive proof-entry gate

The RH audit is no longer an open-ended prerequisite.  Its transferable core
(Smith data, quotient degrees, slope additivity, short vectors, and the precise
scope of the block-minor theorem) has been extracted.  Further RH reading is
justified only when a concrete Schanuel bottleneck asks for a specific missing
lemma.

The last pre-proof maturity test is the full Roy two-flow family

`q_(m,n,k)(U,V)=D^k P_N(mU+nV,2^m 3^n)`,

with `0<=m,n<=N^s1` and `0<=k<=N^s0`.  This restores the part of Roy's
criterion lost in the one-flow slice and makes both hypothetical logarithms
translation steps rather than treating `V` merely as a base point.

Enter the proof phase as soon as both of the following are proved:

1. a `G`-dependent adjacent primitive-Plucker upper bound for the two-flow
   Macaulay quotient with exponent strictly below `u`; and
2. a fixed feasible parameter tuple for which all coefficient, denominator,
   truncation, and evaluation losses preserve a positive exponent gap.

Stop this route, rather than continuing RH inventory, if either a matching
lower bound rules out every feasible parameter tuple or the only exact access
to `G(U,V)=0` requires shift bandwidth `N^t0` while Roy supplies only
`N^s1` (`s1<t0` in the standard tuple).  In that event the next task is a new
arithmetic transform or a stronger oversampling theorem, not more zero theory.

## Multivector auxiliary upgrade

The one-vector limitation in Waldschmidt's construction has now been removed.
Keeping all integer points in one Siegel box gives

```text
L-O(U^2/Delta)
```

independent disk-small coefficient vectors.  Restricting the allowed
`W`-degrees to disjoint intervals of width
`N^(2u-1-t0+epsilon)` gives polynomially many transverse blocks, each with an
asymptotically full short subspace.  This is proved in
`MULTIVECTOR-WALDSCHMIDT-BLOCKS.md` directly from the box count in
Waldschmidt's Lemma 3.3.

A vector-valued variant simultaneously makes `J^bP`, `J=W partial_W`, small
for `0<=b<=N^h`, where

```text
h<1+t0+t1-2u.
```

It converts Roy `D`-jets into that many ordinary Taylor jets.  Exact Smith
experiments confirm that the added constraints have rank `K(H+1)`, so the
cost is genuinely linear in the number of transverse orders.

This does not yet pass the proof-entry gate.  Uniform optimization over all
Roy tuples gives `h<t1` and `h<t0`; the method never controls the full
`J`-spectrum or a full curve Wronskian.  Also, the exceptional codimension
`N^(2u-1)` is always larger than the curve-section rank `N^t0`, so an
unfiltered dimension or successive-minima argument cannot force a short
direction into the certificate quotient.  The live target is now a
block-compatible quotient theorem, not a generic short-vector theorem.

## Classical small-value criteria audit

Philippon's main criterion and the Laurent--Roy multiplicity framework do
not bypass the certificate quotient.  On the hypothetical curve `G(x,y)=0`,
the ideal `(G,q_N)` can indeed be made locally zero-dimensional, and its only
nonzero value at `(x,y)` is Roy-small.  Thus the geometric and nonvanishing
requirements are available.

The quantitative condition is the obstruction.  In curve dimension one,
Philippon's Theorem 2.11 costs, at leading power scale,

```text
smallness >= logarithmic_height * degree.
```

For the Roy family this is `N^(h+t0)`, where
`h=max(1,t0,2t1)`, whereas only `N^u` smallness is available.  Uniformly over
the full Roy region,

```text
h+t0 >= (1+t0+t1)/2 > u.
```

Multiplicity does not remove this loss: the simultaneous `J` range always
has exponent below both `t0` and `t1`, and many generators enter Philippon's
hypothesis through a maximum rather than accumulating independent small
factors.  The exact audit is in
`ALGEBRAIC-INDEPENDENCE-CRITERIA-AFFINE-AUDIT.md`.

Therefore the proof-entry gate is unchanged but sharper: the missing result
must replace the classical degree-times-height cost by a maximum-type or
amortized bound specific to the discrete two-flow family.

## Transverse/block budget conservation

The `J`-jet and disjoint-`W`-block refinements cannot be multiplied to gain
more modes.  If `N^h` transverse orders are imposed in blocks of width
`N^b`, the exceptional codimension per block is
`N^(h+2u-1+o(1))`; retaining a short block space forces

```text
b>h+2u-1-t0.
```

The block-count exponent `c` then satisfies

```text
c<t1-b<h_J-h,
h+c<h_J=1+t0+t1-2u.
```

Thus transverse orders and spectral blocks merely divide the same budget.
Their combined label count remains below both curve degree exponents
throughout the Roy region.  The proof and numerical audit are in
`TRANSVERSE-BLOCK-BUDGET-CONSERVATION.md` and
`computations/transverse_block_budget.py`.

## Rank-condenser audit

Folded Wronskians and subspace designs give the right formal language for
the two commuting discrete flows, but their generic guarantees do not yet
survive the Roy specialization.  Even with the Waldschmidt height optimized
below the conventional `exp(N)` bound, its exponent is

```text
delta=2u-t0-t1>s1.
```

The largest allowed node `2^m3^n` separates adjacent seed weights only on
the `N^s1` logarithmic scale, below the `N^delta` coefficient uncertainty.
Thus formal leading-seed noncancellation gives no numerical dominance at the
target point.

There are also too few generic hitting-set seeds.  A lossless condenser for
rank `N^t0` in ambient dimension `N^(t0+t1)` has the standard bad-seed scale
`N^(2t0+t1)`, while the double Roy grid has only `N^(2s1)` nodes; uniformly,

```text
2s1<2t0+t1.
```

The full proof is in `RANK-CONDENSER-SPECIALIZATION-BARRIER.md`.  Rank
condensation remains useful only if a curve-specific theorem improves both
the generic bad-seed count and the specialization-height loss.

## Confluent Chebyshev determinant audit

Completing the near-full short auxiliary lattice to a full coefficient basis
produces a canonical determinant for the extended Chebyshev system
`z^i exp(jz)`.  Its short-column upper budget would close, but the monomial
collocation determinant itself is too small.  The double-confluent HCIZ
formula gives the net loss

```text
(1/2)(t0-s1+o(1)) N^(2(t0+t1)) log N,
```

and Roy admissibility forces `s1<t0` and `u<t0+t1`.  This loss dominates the
short-column gain `N^(t0+t1+u)`.

Shrinking to a coordinate subbox cannot repair the problem by dimension.
Avoiding the quadratic conditioning loss requires a `Z`-degree exponent
`a<=s1`, so the subbox dimension is at most `N^(s1+t1)`; this is strictly
smaller than the exceptional codimension `N^(2u-1)` because
`s1+t1<u<2u-1`.  The full audit and reproducible small determinants are in
`CONFLUENT-EXPONENTIAL-COLLOCATION-BARRIER.md` and
`computations/confluent_exponential_collocation.py`.

Restricted invertibility does not recover a non-coordinate minor of the
required size.  After natural column normalization, truncating `exp(jz)` at
degree `N^(u+epsilon)` approximates every selected value and derivative far
below Roy precision because `s0,s1+t1<u`.  The collocation operator therefore
has numerical rank at most `N^(u+epsilon)` at that precision.  Taking
`epsilon<(u-1)` keeps this strictly below the exceptional codimension
`N^(2u-1)`.  The detailed singular-value audit is in
`RESTRICTED-INVERTIBILITY-NUMERICAL-RANK-BARRIER.md`.

The exact origin filtration gives a fully solvable model of the affine
covering-radius obstruction.  At the fixed Roy node `c=2`, imposing
`ord_0 P(z,e^z)>=T` and `P(Z,2)=1` has a saturated specialization image in
every tested exact HNF case, but Schwarz's lemma forces every affine lift to satisfy

```text
log H(P) >= T log(T/(B log c))-O(T+A log T).
```

At this fixed node the Roy-scale lower bound is `(u-t1-o(1))N^u`, far above
the allowed height.  For `c>2`, HNF also detects the finite factor `c-1`;
choosing `c=2` removes it.  Thus the remaining obstruction is archimedean
and comes from the pole of `1/(2-e^z)` at `log 2`, even when every Smith
factor is one.  See
`ORIGIN-AFFINE-SPECIALIZATION-MODEL.md` and
`computations/origin_affine_specialization.py`.

## Multi-generator arithmetic elimination audit

Putting all Roy-small generators into one arithmetic Nullstellensatz does not
amortize the decisive height loss.  The intrinsic fixed-variety theorem of
D'Andrea--Krick--Sombra shows that on a fixed curve the leading certificate
height is still

```text
degree * input logarithmic height = N^(t0+h+o(1)).
```

The number of generators contributes only logarithmically.  Sparse volume and
mixed-height formulations recover the correct curve intersection degree but
retain the same arithmetic product.  The elementary system
`x-M, x^d` on `A^1` forces `log|alpha|>=d log M`, so no generic theorem based
only on degree, height, sparsity and generator count can improve this to a
maximum-like bound.  Since `t0+h>u` throughout the Roy region, the route is
uniformly supercritical.  See
`MULTIGENERATOR-ARITHMETIC-NULLSTELLENSATZ-AUDIT.md` and
`computations/multigenerator_nullstellensatz_budget.py`.

The live target is therefore narrower: prove a structured primitive-Plucker
or Gram estimate for the actual two-flow Roy generator matrix.  Any successful
height amortization must use its translation and common-filtration relations;
ordinary arithmetic intersection theory cannot supply it.

## Non-coordinate primitive-Plucker selection

A bounded integral non-coordinate selection is available.  Any full-row-rank
Macaulay matrix `A` admits a sign sketch `S` with `det(A S) != 0`; this follows
because the determinant is a nonzero multilinear polynomial and cannot vanish
on the whole Boolean cube.  The square top Plucker vector becomes primitive
of norm one, while the adjacent vector is the primitive cofactor vector of
`B S`.  Hadamard yields

```text
log covol(Q_S) <= r log(n ||B||_infinity)+O(r log r).
```

This removes coordinate-subbox conditioning, but at Roy scale it is still
`N^(t0+h+o(1))`, hence supercritical.  Random Gram preservation does not
control the common content of the cofactor vector.  The remaining selection
problem is therefore a structured content/cancellation theorem for the
two-flow origin-filtered matrix, not merely a real restricted-invertibility
statement.  See `NONCOORDINATE-PRIMITIVE-PLUCKER-SKETCH.md` and
`computations/noncoordinate_plucker_sketch.py`.

## Fixed-node spectral inversion

There is now an exact low-height inversion of the `W` spectrum. At `W=2`,
put `q_k(Z)=(D^kP)(Z,2)` and `E=W partial_W`. Since
`E=D-partial_Z`,

```text
(E^kP)(Z,2)=sum_(a=0)^k (-1)^a binom(k,a)
             partial_Z^a q_(k-a)(Z).
```

The left side is `sum_j j^k 2^j P_j(Z)`. Vandermonde inversion at the
integer nodes `j=0,...,B` recovers every `P_j`; the common denominator divides
`2^B B!`, and the complete transform has logarithmic height
`O(B log A+B log B)`. This is subcritical and realizes the desired cheap
spectral basis change.

The remaining gap is analytic rather than arithmetic: the inversion uses
horizontal `partial_Z` derivatives at fixed `W=2`, whereas Roy controls only
the orbit-tangent `D` derivatives. A transverse-jet bridge under the
hypothetical curve relation would convert the present formula into a
maximum-like certificate bound. See `FIXED-NODE-SPECTRAL-INVERSION.md` and
`computations/fixed_node_spectral_inversion.py`.

The local bridge cannot be completed by adding enough orbit points to recover
all coefficients. A single node supplies only `N^s0` moments, strictly fewer
than the `N^(t0+t1)` coefficient directions. Making the block-Hermite matrix
square with `L=N^(t0+t1-s0)` nodes gives the double-confluent HCIZ loss

```text
(1/2)(s0-t1+o(1)) N^(2(t0+t1)) log N,
```

which dominates the total Roy gain because `u<t0+t1`. The remaining bridge
must therefore observe only the rank-one certificate quotient or the
`O_G(A)` curve quotient, not reconstruct the entire auxiliary polynomial.
See `BLOCK-HERMITE-TRANSVERSE-BRIDGE-BARRIER.md` and
`computations/block_hermite_bridge_budget.py`.

## Differential-gcd compression

Binyamini's multi-point multiplicity forest gives a genuine
quotient-specific reduction. For fixed `c!=0`, let

```text
H_(c,K)=gcd_Z((D^kP)(Z,c):0<=k<K).
```

Every root of this gcd is a point where the `D`-trajectory has contact at
least `K` with `P=0`. The vector field `partial_Z+W partial_W` has no relevant
invariant algebraic curve away from `W=0`, so the multi-point estimate gives

```text
deg H_(c,K)=O(AB/K)=N^(t0+t1-s0+o(1)).
```

Exact kernel constructions show this order is essentially sharp. The factor
height can be bounded from `H_(c,K) | P(Z,c)` without paying the derivative
order. However a standard residual resultant still has exponent
`1+t0+t1-s0`, and Roy's inequalities force this to exceed `u`. The new live
target is therefore a height-amortized differential subresultant/content
bound, not another multiplicity estimate. See
`DERIVATIVE-GCD-COMPRESSION-BARRIER.md` and
`computations/derivative_gcd_compression.py`.

Exact fixed-node Smith--Gram experiments show that the generic resultant
height is not representative of the derivative family. For origin-filtered
LLL samples with fixed-node gcd one, the certificate quotient is already
short. Scaling any one coefficient of a dense bidegree `(3,2)` polynomial to
`M` makes the quotient covolume decay as `M^(-1+o(1))`; the Smith index remains
bounded. This motivates an additive primitive differential-Bezout bound in
`log H(P)`, `K log(A+B)` and `A log(A+B)`. If proved, it would force the
low-degree derivative gcd to be exponentially small at `log 2` and `log 3`.
A second joint elimination theorem for the two residual factors would still
be required. See `DIFFERENTIAL-SUBRESULTANT-QUOTIENT-EXPERIMENT.md` and
`computations/differential_subresultant_quotient.py`.

The additive conjecture also survives a nested degeneration toward the gcd
stratum. In a three-root model the roots are broken only at successive orders
`M^(-1),M^(-2),M^(-3)`, yet the primitive quotient tends to a constant and
the Smith index remains two. This indicates that the syzygy quotient cancels
successive leading layers which would all appear in an ordinary resultant.
The intended proof interface is now a root-separation-free primitive
observability bound for the Krylov family `P,DP,...,D^(K-1)P` after removing
its true unobservable gcd.

An exact low-height Krylov descent is now available. For
`C_B(T)=product_(j=0)^B(T-j)`, every spectral block of `C_B(D)P` contains a
`partial_Z` factor, so its `Z`-degree drops by one. At a Roy node this
transformation is only an integral combination of consecutive `D`-jets.
Iterating `r=floor(K/(B+1))` times costs `O(K log B)=o(N^u)`, preserves the
critical origin filtration, and lowers the additive degree by `r`. Since
`r=o(A)` it does not finish the proof, but it gives a tangent-only structured
row reduction for the differential subresultant. See
`SPECTRAL-ANNIHILATOR-DESCENT.md` and
`computations/spectral_annihilator_descent.py`.

The additive differential-Bezout claim now has a sharp tropical formulation.
After adjoining only the first multiplier `Z`, conjecturally the directional
width defect between the adjacent primitive Plucker vectors is at most the
projective width of the input coefficient weights. Exhaustive weights for
`(A,B,K)=(1,1,2)` give sharp normalized slope `1.0005` at finite scale;
broader scans have not exceeded one. Without the `Z` prolongation the slope
can equal `A`, so the new inequality isolates the exact syzygetic mechanism.
See `TROPICAL-PLUCKER-LIPSCHITZ-TARGET.md` and
`computations/tropical_plucker_scan.py`.

The tropical evidence has now been split into finite-scale and exact claims.
The extremal differential arc has exact primitive-Plucker degree defect one,
so the conjectured constant is genuinely sharp.  An arbitrary-row control
with apparent slope `0.8926673` has exact defect zero; two-scale slopes can be
misleading.  Projection away from the constant coordinate gives an exact
local sequence identifying the adjacent determinantal-divisor difference
with the constant-certificate ideal.  But a placewise width bound is false:
`C=[[1,1],[1,1+pi^n]]` has unit entries and local defect `n`.  Globally its
primitive-Plucker defect is also `n`, exactly the projective coefficient
height, because the product formula compensates at infinity.  The proof gate
is therefore a cancellation-sensitive global height theorem for the adjacent
determinantal ideals, not an independent DVR inequality.  No located
Sylvester/Rees theorem states this arithmetic estimate directly.

The random global tests were not decisive.  A structured Veronese pencil of
height one has primitive defect `A`; exact cases `A=1,2,3` give defects
`1,2,3`.  More importantly, an explicit bidegree `(2,2)` pencil of genuine
consecutive `D`-jets with `K=4>A` and generic gcd one has three isolated
common-root fibers and defect two.  Hence the one-node additive
primitive-Bezout conjecture is false.  The possible number of such contact
fibers has dimension-count scale `AB/K`, matching the multiplicity-forest
bound and restoring the supercritical one-node cost.  In the same exact
example the `c=3` defect is `-1`, and adjoining both `c=2,3` families changes
the defect from `+2` to `-1`.  The live target is now a joint two-node
arithmetic base-locus theorem.  See `PROLONGATION-BASE-LOCUS-BARRIER.md` and
`computations/differential_prolongation_base_locus.py`.

The two-fixed-node escape is also false in general.  A bidegree `(2,4)`
four-jet pencil can be forced to have aligned contacts at `W=2` and `W=3` in
three parameter fibers; its combined primitive defect is two at input height
one.  The essential overdetermination appears only for the full optimized
orbit family: `MK` has exponent `mu+kappa=1.825`, exceeding the coefficient
dimension exponent `t_0+t_1=1.7`.  This leads to a universal incidence scheme
over coefficient projective space times the hypothetical curve.  Its generic
fiber is empty by the qualitative multiplicity theorem.  The new target is a
subcritical bound for the determinant-of-cohomology/torsion discriminant of
that empty incidence, including p-adic multiplicities.  A small-prime plus
short-orbit heuristic gives radical logarithm
`O(K+(AB/K)^2)=o(N^u)`, but the positive-characteristic zero estimate and the
torsion-length bound remain unproved.  See
`UNIVERSAL-INCIDENCE-DISCRIMINANT-TARGET.md`.

The full orbit tuple is a universal rectangular map `q(P)=E_N(U,V)a_P` from
the coefficient vector of `P`.  Exact structured-minor calculations show
that one extra translation block beyond the square `B+1` blocks already
makes the gcd of the tested maximal block determinants equal to one for
`(A,B)=(1,1),(2,1),(1,2)`.  This confirms rapid geometric base-locus removal.
It does not give the needed height bound: a subcritical ambient left inverse
of `E_N` would reconstruct every coefficient from the Roy-small jets and
contradict the known existence theorem without using `G`.  The universal
discriminant can therefore control bad-prime support, but the metric/torsion
estimate must remain the curve-conditioned rank-one certificate quotient.
See `computations/orbit_evaluation_minor_gcd.py`.

Column oversampling now has an exact monotonicity theorem.  In a fixed curve
target lattice, adjoining jet columns enlarges the constant image ideal and
increases the Euclidean distance of the constant row from the nonconstant
row space; hence the rank-one certificate covolume can only decrease.  It is
therefore enough to retain `L=O_G(AB/K)` early nodes.  Their structural entry
height has exponent
`max(1,kappa,t_0+2t_1-kappa)=kappa=1.225<u`.

Once a uniform curve multiplier cutoff makes this minimal growing packet
basepoint-free for every nonzero `P`, the adjacent Plucker maps on coefficient
projective space have line-bundle degrees `r` and `r-1`.  The coefficient
height contribution therefore cancels exactly to `-h(P)`; it is not
multiplied by the target rank.  The sole remaining quantitative gate is the
structural metric-height difference of these adjacent determinant lines,
called `(DLA)` in
`BASEPOINT-FREE-PLUCKER-HEIGHT-DECOMPOSITION.md`.  Naive minor bounds still
pay `r h_entry`, while the required bound pays only one structural height
plus `O_G(A polylog N)`.  Exact model-curve scans, including 404 exhaustive
primitive low-height polynomials and near-maximal origin filtrations, have
negative log covolume after oversampling, but do not prove `(DLA)`.

`(DLA)` has now been reformulated as a structured condition-number problem.
If `delta_N(G)` is the minimum, over coefficient projective space, of the
constant-row distance divided by `||P||`, uniform basepoint-freeness gives
only `delta_N(G)>0`.  Generic effective Lojasiewicz/resultant bounds give
`-log delta_N=O_G(A h_entry)`, still supercritical.  The required theorem is
`-log delta_N` plus the finite-place anomaly bounded by one structural height.
The same quantity is the constant-coordinate arithmetic Christoffel function
and the metric anomaly of the adjacent determinant line.  See
`DLA-CONDITION-NUMBER-REFORMULATION.md`.

Real condition-number probes reveal substantial near-degeneracy: in the
model `(A,B)=(3,1)` packet the normalized archimedean gap is about
`4.08e-4`.  This is not an arithmetic counterexample.  Exact rational
approximations with heights through `10^8` have covolume below one and then
decay approximately as `1/H(P)`, because primitive finite-place content and
the coefficient-projective `-h(P)` term compensate the real gap.  The proper
global invariant is the adelic metric anomaly
`g_N=log covol Q_N+h(P)`.  `(DLA)` asks for a subcritical upper bound on its
adelic capacity.  A determinant-of-cohomology or arithmetic Riemann--Roch
proof would need cancellation of bulk rank terms, leaving only
`O_G(A log A+h_entry)`.  See `ADELIC-CAPACITY-DLA-FRAMEWORK.md`.

Bismut--Vasserot analytic torsion and Gillet--Soulé arithmetic Riemann--Roch
have now been audited against this target.  On a complex curve, high powers
of a positive line bundle have the desired `O(A log A)` torsion scale, and
arithmetic Riemann--Roch combines Quillen and finite-place determinant data.
The certificate line is algebraically an elementary rank-one modification of
two large kernel complexes, so bulk K-theory classes cancel.  The missing
step is metrized: the Bott--Chern anomaly of this modification is exactly the
Schur-complement/finite-content quantity `(DLA)`.  A proof must bound that
anomaly by `O_G(h_entry+A log A)` using orbit/Krylov structure; general
analytic torsion alone does not do so.  See
`QUILLEN-ELEMENTARY-MODIFICATION-AUDIT.md`.

Full Hermite reconstruction has now been ruled out more sharply. With only
global primitive normalization, exact orbit-minor Smith indices for
`A=1,2,3` and three independent node differences are `1,2,36`, matching
`(A!)^(A-1)` in these degrees. This suggests a bulk cost
`Theta(A^2 log A)`, even though the enormous two-node resultant obstruction
has disappeared. The data are reproduced by
`computations/orbit_minor_saturation.py`; see
`FULL-INVERSE-FACTORIAL-TORSION-BARRIER.md`.

The finite half of `(DLA)` has consequently been reduced to a rank-one dual
Bezout problem. If `a=delta([B;c])/delta(B)`, then
`a=gcd{c x: Bx=0}`. It suffices to build one divided-power boundary
functional with value equal to a fixed bad-fiber factor times one boundary
factorial. Exhaustive curve scans give adjacent indices `{1,3}` for
`(A,B)=(1,1)` and `{1,2,3,6}` for `(2,1)`: the pure factorial claim is false
because the fixed orbit value `W=3` contributes a bad prime, but the corrected
fixed-bad-factor times `O(A log A)` target survives. See
`RANK-ONE-LOCAL-FACTORIAL-TARGET.md`.

Varying the orbit arithmetic separates these factors experimentally. On the
quadratic model, initial values `c=1,2,3,5` produce exactly the corresponding
new adjacent factors, while changing the ratio from `2` to `3` introduces
`3-1=2`. Six hundred exact `A=3` samples still divide `c*A!`. More
importantly, the proof budget only needs one `K!`: its logarithm has exponent
`1.225<u=1.3`. The finite support reduces, via a positive-characteristic
Hasse-transfer lemma, to primes `p<=K`, orbit-collision primes dividing some
`2^d-1` with `d<L`, and fixed bad fibers. Their radical has logarithm
`O(K+L^2)`. The remaining finite gate is a rank-one local torsion-length bound
with only one copy of `K!`, not a full resultant bound. See
`HASSE-SMITH-FINITE-BUDGET.md` and
`computations/rank_one_bad_prime_scan.py`.

The finite and archimedean anomalies no longer need separate estimates. If
an integral dual vector satisfies `Bx=0` and `cx=E!=0`, then Smith duality
gives `a|E`, while Cauchy--Schwarz gives `|E|<=d||x||`; consequently the exact
certificate covolume obeys `a/d<=||x||`. Thus a single curve-conditioned dual
vector of subcritical norm proves all of `(DLA)`, irrespective of the size of
the constant it produces. The live theorem is now `(DCN)`: construct this
boundary vector with log norm
`O_G(h_entry+K log K+B^2 log B+L^2)=N^(1.225+o(1))`. See
`DUAL-CERTIFICATE-NORM-LEMMA.md`.

Exact affine-kernel reduction supports this unified target. All 40 primitive
small bidegree `(1,1)` inputs have certified boundary norm at most `2`, and
the first 20 bidegree `(2,1)` inputs have norm at most `4`. For a Fibonacci
coefficient family with heights `8,34,144,610`, LLL plus exact Babai reduction
gives norms `3,5,11,30`; unreduced Hermite representatives were as large as
`10^20`. This identifies shifted Popov/minimal approximant bases as the right
construction framework for the striped orbit Krylov matrix. Existing Popov
theorems control degrees and field-operation complexity, not primitive
integral coefficient height, so a new adelic arithmetic Popov bound `(APB)`
is still required. See `POPOV-BOUNDARY-FUNCTIONAL-AUDIT.md` and
`computations/dual_certificate_norm_scan.py`.

The logical bridge is now explicit. Curve `(APB)` implies
`log covol(Q_N)<=N^(1.225+o(1))`, contradicting the Roy lower bound
`N^(1.3+o(1))` and proving algebraic independence of `log 2,log 3`. Full
Schanuel additionally requires the corresponding rank-one boundary theorem
in coordinate rings of relation varieties of every dimension below `ell`;
the curve result cannot be iterated without a new height argument. See
`DCN-ROY-BRIDGE.md`.

The arithmetic Popov target is now proved for the complete first model, not
just sampled. For `P=a+bZ+cW+dZW` on `V^2-U-1`, three nodes, two jets, and
multipliers `{1,V}`, exact symbolic elimination produces 24 global syzygies
linear in `(a,b,c,d)`. The 23 nonzero certificate constants span every
quadratic form, so they have no common nonzero coefficient vector. Clearing a
fixed denominator `3` gives coefficient bound `72` and hence
`covol(Q(P))<=72 sqrt(12) H(P)` for every nonzero integral `P`. This proves
the desired one-copy coefficient-height phenomenon in bidegree `(1,1)`.
The unresolved asymptotic step is to construct an analogous bounded-degree
boundary-syzygy cover as `A,B,K,L` grow. See
`A1-GLOBAL-LINEAR-SYZYGY-THEOREM.md`.

The global linear-syzygy mechanism extends fully to `A=2`: its 29 active
syzygies span all 21 quadratic certificate constants. It then fails sharply
at `A=3`: only 18 of 36 quadratic directions occur and their common-zero
ideal is positive-dimensional. Dimension counting predicts polynomial
certificate degree around `2A/3`, whose direct height cost would be
`A h(P)` and supercritical. Therefore the asymptotic arithmetic Popov theorem
cannot come from a bounded-degree global polynomial selection. It must choose
short representatives separately for primitive integer coefficient vectors
using Smith content, product-formula cancellation, and lattice reduction.
See `GLOBAL-SYZYGY-DEGREE-BARRIER.md`.

The `A=3` obstruction is algebraic rather than an observed arithmetic blowup.
At coefficient heights `10,100,1000`, 20 exact primitive samples per height
have largest LLL/Babai certificate norms `24,72,176`. Thus short fiberwise
integer representatives persist after bounded-degree global linear sections
fail. The active theorem must capture this primitive-lattice phenomenon.

Generic operator/tensor scaling has been audited and is quantitatively too
weak. The standard integer capacity lower bound is
`exp(-4n log(Mmn))`; with target dimension `n=Theta_G(A)` and entry height
`log M=N^(1.225+o(1))`, it costs `N^(2.425+o(1))`. Thus invariant-theoretic
capacity language is relevant, but a generic capacity theorem repeats the
rank-times-height loss. See `OPERATOR-SCALING-CAPACITY-AUDIT.md`.

The small-vector target has now been weakened in the essential way. For a
homogeneous certificate row of coefficient degree `r`, its constant has
degree `r+1`, and the exact inequality is
`covol(Q)<=a||x(P)||/|E(P)|`. A projectively basepoint-free family therefore
cancels all `r h(P)` and leaves `log a-h(P)` plus only its structural
condition number. This makes growing syzygy degree harmless. Exact ranks show
the first ladder steps: degree-one boundary rows for `A<=3`, at least 67
active degree-two directions for `A=4`, and exactly certified 80 active
degree-two directions for `A=5`. See
`PROJECTIVE-SYZYGY-RATIO-LEMMA.md` and
`computations/quadratic_syzygy_modular_scan.py`.

At `A=6` the quadratic constraint matrix is full-column-rank modulo
`1000003`, rigorously proving that no coefficient-quadratic syzygy exists;
the cover degree must grow. This no longer threatens the height budget because
the constant degree always exceeds the vector degree by one.

Finite torsion and archimedean nonvanishing have now been unified further.
If the integral syzygy constants satisfy
`D p_j^nu=sum_i F_(j,i)E_i`, then for primitive `p` the Smith index divides
the fixed integer `D`, and the same identities lower-bound
`max|E_i(p)|`. The remaining theorem `(ASR)` asks for this rank-one arithmetic
syzygy resultant and its Bezout forms with total structural height
`O_G(K log K+B^2 log B+L^2+h_orbit)`. See
`SYZYGY-RESULTANT-PRINCIPLE.md`.

There is an exact rank-free lattice lemma: once a genuine comparison lattice
`L'` is constructed with quotient exponent dividing `(K-1)!`, the adjacent
constant index costs one factorial rather than a determinant. But the mixed
direction `D=partial_Z+W partial_W` has no integral divided-power flag:
already `D^2(W)/2=W/2`, and no lower-jet triangular correction is integral on
`1,Z,W`. Thus the lemma does not itself construct `L'`. The remaining finite
gate is a direct local Smith/content theorem for the ordinary jet packet.
See `DIVIDED-POWER-EXPONENT-LEMMA.md` and
`PD-DIRECTIONAL-LIFT-OBSTRUCTION.md`.

The sparse arithmetic Nullstellensatz literature has also been checked
against `(ASR)`. Its bounds depend on normalized Newton volume; in the
`(A+1)(B+1)` coefficient variables the syzygy constants generally have
full-dimensional homogeneous support, so the black-box volume is of order
`d^n` and is unusable. The arithmetic intersection formalism remains
relevant only after exploiting the adjacent Krylov determinantal resolution.
See `SPARSE-NULLSTELLENSATZ-ASR-AUDIT.md`.

Small-characteristic saturation has now been stress-tested and the proposed
PD shortcut is false. Berthelot's operators integrally lift the separate
additive and multiplicative directions, but their mixed coefficients contain
transverse jets absent from Roy's consecutive `D`-jet data. A product theorem
for that larger PD packet therefore would not finish normalized saturation.
See `PD-HASSE-SATURATION-TARGET.md`.

The arithmetic content after spectral separation is nevertheless completely
controlled. For a fixed Euler weight `j`, the transition from ordinary jets
`(partial_Z+j)^k` to additive divided derivatives is a shifted Pascal matrix
times `diag(0!,...,A!)`; its Smith diagonal is exactly those factorials, so
its cokernel exponent is one `A!`, independent of `j`. Direct sums do not
repeat the exponent. This identifies the missing small-characteristic theorem
as integral strictness of the spectral/additive filtration, rather than a new
factorial estimate inside its graded blocks. See
`ORDINARY-JET-PASCAL-SMITH-LEMMA.md`.

The nested-tail standard-monomial labels now have a concrete tableau model.
For `n=A+1`, their number equals the linear-extension count of `2 x 2n`
periodic-wall tableaux with vertical comparisons retained in odd columns and
removed in even columns: A079489, namely `1,3,22,211,2306,...`. Both sides
are now connected by the explicit word bijection
`product_i U D^(alpha_i) U D^(beta_i)`. The tail inequalities are exactly
the periodic-wall prefix constraints. Tableau adjacent swaps therefore give
an explicit candidate ordering and exchange graph for the missing multi-chart
Plucker straightening, sharper than the previous abstract fusion analogy.
See `PERIODIC-WALL-TABLEAU-INTERFACE.md`.

The tableau weight gives a genuine coefficient degeneration, but the raw
minor generators are not a Sagbi basis. At `A=1`, the 408 nonzero raw
initial minors span only 8 of the 22 target directions, with no leading
symbols in the top three inversion layers. Full rank is recovered only after
Plucker combinations cancel lower symbols. Thus the required Rees object is
the saturated Plucker span and its Buchberger/straightening closure, not the
span of individual initial minors; see
`TABLEAU-RAW-INITIAL-MINOR-BARRIER.md`.

The target exchange algebra is now identified exactly. Interleaving the two
spectral exponents in each additive layer turns the flag inequalities into
the cumulative bounds `2,2,4,4,...,2n,2n`, so the flag labels are bases of a
lattice path discrete polymatroid. Schweig's theorem supplies a quadratic
Groebner basis of symmetric exchanges for its toric ideal. This reduces
global target-side confluence to quadratic exchange squares; the unresolved
step is lifting those squares to Plucker cancellation combinations with only
structural Fitting support. See
`LATTICE-PATH-POLYMATROID-STRAIGHTENING.md`.

The target ideal has an even stronger standard form. In the interleaved
variable order `p_0,r_0,p_1,r_1,...`, it is the right principal Borel ideal
generated by `product_i p_i^2`; the flag inequalities are exactly the Borel
dominance inequalities. Hence the Eliahou--Kervaire complex provides an
integral linear resolution with coefficients only variables and signs. All
target-side higher exchange compatibilities are therefore torsion-free. The
live theorem is to lift this EK complex to the orbit-Plucker complex with
homology supported only on the structural spectral/collision/factorial
divisors. See `FLAG-IDEAL-PRINCIPAL-BOREL.md`.

Nor can one replace the missing directional lift by complete spectral
interpolation. For the square ordinary confluent matrix, the largest Smith
factor satisfies
`log e_max >= c A B log(B+2)` by the confluent Vandermonde determinant and
the geometric-mean bound for invariant factors. This has exponent `1.7` at
the Roy scale. Hence only the curve quotient's adjacent rank-one modification
can exhibit the observed one-factorial behavior. See
`CONFLUENT-SMITH-EXPONENT-BARRIER.md`.

The universal cofactor construction now separates pointwise existence from
uniform control. On each fixed-rank stratum, adjacent minors give exact
certificates with the favorable degree shift `r -> r+1`. However pointwise
rank increase does not ensure a bounded projective cover: a two-parameter
homogeneous example has a special-fibre kernel direction which does not lift,
and its certificate condition number diverges near the rank jump. The next
structural theorem must therefore prove saturation/flattening of the actual
orbit-jet kernel sheaf, or bound its vertical torsion, before applying an
arithmetic Bezout estimate. See `STRATIFIED-COFACTOR-COVER.md`.

The rank-jump issue has since been resolved more precisely. In the quadratic
curve model, the rank depends only on the actual additive degree `d`:
`rank M=2(d+1)` and `rank B=2d+1`. Global polynomial syzygies need not lift
from the deepest stratum; exact first-order scans show a genuine obstruction
for sparse-node packets. Thus a global syzygy Nullstellensatz is too strong.
See `DEGREE-FILTRATION-RANK-STRATA.md` and
`GLOBAL-SYZYGY-LIFT-BARRIER.md`.

Crucially, the adjacent primitive Plucker quotient does extend across these
rank jumps. Exact DVR cokernel computations through `A=7` give equal
determinantal orders `2(A-d)` for `M` and `B` along every degree stratum.
Common layer weights, independent coefficient weights, single top-layer
perturbations, and non-monomial polynomial arcs all have zero adjacent
defect in the tested ranges. This motivates the integral-closure identity
`overline(I_R(M))=overline(m I_(R-1)(B))`. See
`ADJACENT-INTEGRAL-CLOSURE-TARGET.md` and
`computations/degree_stratum_dvr_orders.py`.

There is now a valuative explanation over characteristic zero. After removing
the common coefficient valuation, the qualitative curve product theorem
rules out a common zero on both the generic and special fibres of any
coefficient DVR. A prime-ideal argument makes the orbit-jet ideal the unit
ideal over the DVR, so the coefficient-dependent adjacent valuation vanishes.
At finite cutoff this does not yield a uniform `O_G(A)` integral Bezout
relation: the scalar pair `1+pi t^D, pi^n` requires inverse degree
`(n-1)D`. Hence finite content and archimedean coefficient height must be
compared adelically. The structured orbit matrices nevertheless show zero
adjacent defect in all signed valuation-arc scans so far; the active theorem
is filtered strictness of their degree mapping cone. See
`DVR-BEZOUT-CUTOFF-BARRIER.md`,
`MATRIX-POLYNOMIAL-BEZOUT-CUTOFF-AUDIT.md`, and
`FILTERED-STRICTNESS-AICI-TARGET.md`.

The finite-cutoff issue has an exact general counterexample. Over a DVR, the
unimodular row `(1+pi t^D, pi^n)` requires Bezout multiplier degree
`(n-1)D`. Thus fibrewise basepoint-freeness and field-valued Popov theory do
not yield a coefficient-height-independent integral cutoff. The proof must
use the orbit matrix's stronger filtered strictness and compare finite and
archimedean contributions adelically. See
`DVR-BEZOUT-CUTOFF-BARRIER.md`.

That stronger property has survived targeted tests. All 3968 signed binary
valuation arcs at `A=2` and all 65024 at `A=3` have zero
adjacent determinantal defect. Along the integer arcs
`1+2W+p^n Z^A W^j`, for `A=2,...,6`, `p=2,3,5`, and `n=1,2,4,8`, the exact
Smith index is independent of `n`; only fixed factors `1,2,3,6` occur.
Moreover the degree-rank law holds for all 3280 primitive small vectors at
`A=3` and 2000 exact samples at each `A=4,5,6`. See
`computations/adjacent_integral_closure_scan.py`,
`computations/dvr_closeness_smith_scan.py`, and
`computations/degree_rank_law_scan.py`.

The current algebraic interface is now exact. For `L=im Phi` and the constant
line `C`, the adjacent defect is `length(C/(L intersect C))`. If the Rees
filtration satisfies
`gr(L intersect C)=gr(L) intersect gr(C)`, the graded characteristic-zero
certificate lifts primitively and the coefficient-dependent defect vanishes.
Euler--Vandermonde observability identifies the top graded block; the missing
step is a fraction-free mapping-cone proof of strictness. Extended-Hankel
multi-Rees algebras are a plausible tool because their known quadratic
Groebner/Sagbi presentations are normal, but preservation under the
orbit/curve specialization is not yet proved. See
`FILTERED-STRICTNESS-AICI-TARGET.md` and `HANKEL-REES-AICI-AUDIT.md`.

The target has now been sharpened by a formal Laplace inclusion:
`I_R(M) subset m I_(R-1)(B)`. Only the reverse integral-closure containment
remains. In the first nontrivial orbit model (`A=1`) exact enumeration proves
the stronger ideal identity `I_4(M)=m I_3(B)`: both quartic spans have rank
22 and their joint span has rank 22. This is a genuine algebraic base case,
not a finite list of valuation arcs. See
`ADJACENT-LAPLACE-REVERSAL-TARGET.md` and
`computations/adjacent_ideal_span_scan.py`.

The complete memory-bounded `A=2` scan gives the same result modulo the prime
`1000003`: the full-minor span, `m` times the boundary-minor span, and their
joint span all have dimension 211. It covers all 17248 nonzero full minors
and all 7245 nonzero boundary minors. This is strong finite evidence, but is
recorded only as a modular statement until a characteristic-zero lifting or
a degree-uniform identity is proved. See
`computations/adjacent_ideal_modular_a2_scan.py`.

The dimensions 22 and 211 are now explained by a candidate common flag ideal.
For the nested tail ideals `J_d` of coefficients above additive degree `d`,
both determinantal ideals lie formally in
`m^(2A+2) intersect intersection_d J_d^(2(A-d))`; this follows from the
rank-defect lemma. The degree-`2A+2` dimensions of that monomial ideal are 22,
211, and 2306 for `A=1,2,3`. Hence the first two complete computations attain
the maximal span allowed by all degree-stratum valuations. The remaining
proof is a uniform triangular-minor/straightening construction. See
`NESTED-TAIL-POLYMATROID-TARGET.md` and
`computations/nested_tail_flag_count.py`.

The first higher-spectral test is also favorable. At additive degree one and
spectral degree two, with three Euler jets, the candidate quartic flag space
has dimension 81. Two nodes give only 75 full-minor directions, while three
and four nodes both give all 81. This suggests the resources decouple: jets
resolve spectral layers and three curve nodes supply exterior-power
observability. It remains computational evidence, not a uniform theorem. See
`computations/spectral_node_threshold_scan.py`.

The candidate flag-space dimension now has a closed Hilbert series. With the
empty case included it satisfies
`C=1+2zC^2+zC^3+z^2C^4`; equivalently `x=y(1-y^2)/(1+y^2)^2` for
`y=xC(x^2)`. Lagrange inversion reproduces the exact dimensions and provides
a four-class recursion for a prospective determinant basis. This is a more
promising uniform proof interface than further enumeration. See
`FLAG-HILBERT-SERIES-LAGRANGE-LEMMA.md`.

The `A=1` exterior-observability statement is now parameterized and exact.
For spectral node values `b,bq,bq^2`, 22 explicit maximal minors have
coefficient determinant `-b^44 q^8(q-1)^25`. Thus the base case has no hidden
coefficient-dependent bad divisor; only fixed spectral-scale and collision
factors remain. The next proof step is to reproduce this factorization by the
four-class Lagrange recursion for arbitrary `A`. See
`THREE-NODE-PLUCKER-OBSERVABILITY-BASE-CASE.md`.

The next additive layer has the same observed spectral degeneracy locus. At
`A=2`, the full-minor space has the maximal flag dimension 211 for
`q=-1,2,3,4`, but drops to 85 at `q=0` and 159 at `q=1`. The sharpened theorem
target is therefore surjectivity of the Plucker coefficient map over
`Z[q,q^(-1),(q-1)^(-1)]`, with Euler factors additionally inverted in higher
spectral degree. See `A2-SPECTRAL-DEGENERACY-LOCUS.md`.

The spectral dependence has now been reduced to a standard discrete-Wronskian
interface. Orbit coefficients are combinations of `m^r` and `q^m m^s`; their
basic three-node Casoratians are `(q-1)^2` and `q(q-1)^2`. A crucial audit
shows that the apparent six-direction layer quotient does not exist in the
raw operator space: the 12-dimensional intersection of successive tests still
uses highest-degree inputs and outputs, and the naive old-layer block has rank
only six rather than 12. The unresolved theorem is therefore a strict exterior mapping cone
in the Rees associated graded, followed by a flatness lift. See
`EXPONENTIAL-POLYNOMIAL-CASORATIAN-INTERFACE.md` and
`OPERATOR-SPACE-MAPPING-CONE-BARRIER.md`.

The associated-graded block support is now exact: every block from input
degree `i` to output degree `r<=i` spans all `2 x 2` matrices. However,
blockwise integral inverses contain growing primes and are not admissible.
Complete `A=2,q=2` Plucker scans retain full rank 211 in characteristics
`3,5,7`, proving that these local contents cancel globally. The needed theorem
is therefore a global Rees/Plucker straightening result, not a product of
local inverses. See `GRADED-BLOCK-CONTENT-CANCELLATION.md`.

A second possible shortcut has also been eliminated. Although the flag
monomials form a lattice-path polymatroid, the right stabilizer of the orbit
column operator space is only scalar for `A=2,3`; coefficient exchanges cannot
be performed column by column. The polymatroid straightening must be lifted
through genuine multi-minor Plucker syzygies. See
`RIGHT-STABILIZER-EXCHANGE-BARRIER.md`.

Pure Hall matching is not enough either. At `A=1,q=1` the minor--monomial
support graph has a perfect matching onto all 22 flag monomials, but the
coefficient rank is only 12; at `q=2` it is 22. Any transversal proof must
retain weights and extract the `(q-1)` Casoratian before invoking matching or
LGV positivity. See `SUPPORT-MATCHING-CANCELLATION-BARRIER.md`.

A matching global straightening technology has now been located in
semi-infinite Plucker/Weyl-module theory. Feigin--Makedonskyi prove basis
nondegeneracy by ordering lowering-operator multisets and recursively
factoring dense transition matrices, exactly the pattern needed to cancel our
local block contents. It is not yet directly applicable: the orbit-minor
module still has to be identified with an appropriate finite weight space and
the construction made integral. See
`SEMI-INFINITE-PLUCKER-FUSION-AUDIT.md`.

The flag labels now also have an exact Catalan model.  Allowed monomials are
colored nonnegative excursions, their dimensions are A079489, and
`dim=2^(2A+3)Catalan_(A+1)-Catalan_(2A+3)`.  Regev identifies the same numbers
with Dyck paths avoiding internal returns `(4k,0)` and with polygon
triangulations avoiding one parallel-diagonal direction.  This supplies a
canonical noncrossing recursion for a prospective Plucker basis, while the
coefficient noncancellation theorem remains open.  See
`FLAG-DYCK-CATALAN-IDENTIFICATION.md`.

A fixed-chart audit has also corrected the form of the prospective theorem.
At `A=2`, 211 minors selected at `q=2` acquire a spurious rank drop at
`q=-1`, while the full minor space remains surjective; a second basis selected
at `q=-1` works there and throughout the tested nondegenerate integer range.
The right uniform object is the Fitting ideal generated by all Plucker charts,
localized at `q(q-1)` and Euler factors, not one enormous determinant.  See
`PLUCKER-CHART-COVER-TARGET.md`.

This chart phenomenon has been verified polynomially at `A=2`. Over
`F_1000003[q]`, two chart determinants have gcd
`q^240(q-1)^214(q^2+1)^5`, but the complete minor span over the quadratic
extension `q^2=-1` is still full rank 211. Thus the quadratic factor is
removed by another chart; only a Fitting-ideal proof can see the correct
support invariantly. See `A2-FITTING-SUPPORT-AUDIT.md`.

The flag Hilbert space has also been refined into the graded pieces needed
for such an induction. Its colored excursions have height transition
`h -> h'` with local exponent `t=h+2-h'`; the `t+1` colors form exactly
`Sym^t(K^2)`. The highest-layer counts `66,64,50,24,7` at `A=2` follow from
this transfer and match the independent minor-support computation. This
provides a concrete local `sl_2` interface for a height-filtered fusion/Fitting
proof. See `FLAG-HEIGHT-TRANSFER-RECURRENCE.md`.

The nested-tail target has now been factored exactly as a transversal
polymatroidal ideal: `K_A=T_0^2 T_1^2 ... T_A^2`, where `T_k` is the linear
ideal of all coefficient variables of additive degree at least `k`. The proof
is a capacitated Hall argument on nested neighborhoods. Consequently the
finite determinant theorem can be attacked as a filtered Cauchy--Binet
surjection onto a product of quadratic linear-space factors, with Conca's
transversal-polymatroid straightening controlling the target relations. See
`TRANSVERSAL-TAIL-FACTORIZATION.md`.

The structural spectral-scale cost is now quantitatively visible. A local
block-Toeplitz rank formula recovers exact Smith tails. At `A=1` the full
`q=0` valuation is 8 with exponents `0^15,1^6,2`; at `A=2`, complete scans
through order six, followed by a precision-15 weak-Popov calculation on all
18564 minors, give the exact distribution
`0^85,1^53,2^53,3^10,4^8,5,6` and total valuation 232. The full chart family
therefore removes eight orders from the two-chart upper bound 240. This proves
that the spectral prime cost grows and cannot be treated as constant, while
closing the `A=2` local Smith ambiguity completely. See
`LOCAL-FITTING-SMITH-BUDGET.md`.

For the adelic estimate, the entire Smith recursion is not needed merely to
bound this growth. An orbit-minor coefficient has spectral degree at most
`4B(A+1)`. Conditional on the uniform generic-rank theorem, a single nonzero
full chart bounds the total local Fitting order by
`4N B(A+1)`, where `N` is the flag dimension. Determinant-line
normalization cancels `N`, leaving a linear cost in `A` for fixed spectral
degree. This separates the remaining rank/strictness problem from the now
closed spectral-valuation growth problem; see
`SPECTRAL-FITTING-DEGREE-BOUND.md`.

Conca's product-of-linear-spaces theorem now supplies the correct generic
dimension benchmark for `T_0^2...T_A^2`, but two shortcuts have been ruled
out. The structured orbit columns are not generic, and at `A=1,q=2` most raw
maximal minors have mixed coefficient signs, so direct total positivity/LGV
does not apply. Moreover the `A=2,q=0` row space is Plucker-mixed rather than
a coordinate monomial face. The remaining theorem must combine transversal
ASL straightening with exterior Fitting charts. See
`TRANSVERSAL-PRODUCT-DETERMINANT-INTERFACE.md`.

The quadratic-curve pencil now has a single exact operator presentation. If
`A_i` is the spectral-weight-zero matrix at additive level `i`, then the
weight-one matrix is `A_i B`, with
`B=q^M exp(K)` and integral Pascal blocks
`B[(m,a,epsilon),(m,k,epsilon)]=q^m binom(k,a)`.  Moreover
`A_i=L_V A_(i-1)+L_U A_(i-1)M+A_(i-1)K`.  Thus both additive growth and
spectral shift form one two-sided Krylov/Weyl recurrence; symbolic audits
through `A=5` verify the original curve model, inverse, determinant, and all
recurrences. See `COMMON-SPECTRAL-PASCAL-KRYLOV-OPERATOR.md`.

The additive channel kernel is exactly a three-node confluent Vandermonde
matrix. Consecutive jet counts `(c_0,c_1,c_2)` have determinant
`product_m product_(k<c_m) k! * 2^(c_0 c_2)
U^(c_0c_1+c_0c_2+c_1c_2)`. This exposes all local factorial and geometric
contents. It also rules out a tempting shortcut: paired `g,Vg` root charts
have counts `(nonzero,unit)=(3,3),(3,2),(1,0),(0,0)` for `n=1,2,3,4`.
Starting at `A=3`, nonpaired columns and genuine Plucker cancellation are
unavoidable. See `CONFLUENT-KRYLOV-CONTROLLABILITY.md`.

The spectral-colour factor has nevertheless been solved on full compound
packets. For the Pascal block `P_n`, explicit minors of `pI+lambda rP_n`
are `(lambda r)^s(p+lambda r)^(a-s)` whenever `2a<=n`; at `lambda=1` they
form a unimodular basis of `Sym^a(Z^2)`. Distributing every `t<=2n` among
the six blocks of `B` proves compound-coefficient surjectivity onto
`Sym^t` over `Z[q,q^(-1)]`. No `q-1` or factorial is required locally. The
remaining caveat is essential: additive strictness must expose the full
compound packet rather than a special invariant vector. Hence the active
obstruction is now the uncoloured additive exterior strictness and its
Plucker totalization. See `SPECTRAL-COLOR-COMPOUND-SURJECTIVITY.md`.

The pure highest additive block has now been isolated and tested directly.
The maximal minors of `A_(n-1)(I+zB)` span all binary forms of degree `2n`
for `n=1,...,8` at `q=2` and for `n=2,...,8` even at `q=1`. Modular chart
selection was followed by an exact integer determinant certificate, so this
is characteristic-zero evidence. A balanced nonzero additive chart uses no
Pascal block more than `floor(n/2)` times, placing it inside the proven local
unimodular range. The remaining uniform lemma is a unique-lowest-term
Cauchy--Binet matching across intermediate additive charts. Consequently
the global `q=1` loss is confined to the inherited lower-layer sector and
its extension with the new layer, not the pure top symmetric power. See
`TOP-ADDITIVE-PLUCKER-CYCLICITY.md`.

The Pascal collision pencil has now been integrally Jordanized. If `S_n` is
the unsigned first-kind Stirling matrix (monomials to rising factorials),
then `I-P_n^(-1)=S_n K_n S_n^(-1)` and
`pI+lambda rP_n=P_nS_n((p+lambda r)I-pK_n)S_n^(-1)`. Both outer changes are
integer unimodular. Thus every source compound minor is a nonintersecting
path minor with only a stay or one-step lowering edge; long Pascal jumps and
their apparent denominators disappear completely. See
`PASCAL-JORDAN-PENCIL-FACTORIZATION.md`.

Using that factorization, the pure highest additive block is now proved for
all `n>=2`, replacing the finite audit. A fixed chart takes initial jet
prefixes of sizes `ceil(n/2),ceil(n/2),floor(n/2),floor(n/2)` at nodes one
and two. Its nonvanishing follows from `Res(phi_1,phi_2)=-1` and a coprime
degree argument. In each Jordan block, deleting one prefix column and adding
the endpoint gives the unique lowest path
`s^u(-1)^(a-u)a!/u!`. Distributing `u` across the four blocks realizes every
collision order `0,...,2n`, producing a triangular coefficient matrix and
full `Sym^(2n)(p_A,r_A)`. See
`TOP-ADDITIVE-PLUCKER-UNIFORM-THEOREM.md`.

A dual, forward-difference Stirling factorization is now available:
`P-I=FKF^(-1)` and
`pI+lambda rP=F((p+lambda r)I+lambda rK)F^(-1)`. It aligns the source with
the Borel order: `p` stays, while `r` either stays or lowers one jet. In the
additive filtration, `p_i` reaches the top row pair only at jet zero and
`r_i` only at jets zero and one; every higher jet already lies in the old
output filtration. The top symbol is therefore two disjoint copies of
`[p_i+q r_i,q r_i]`, exposing the expected Koszul factor `(p_i,r_i)^2`.
See `FALLING-STIRLING-ADDITIVE-SYMBOL.md`.

The divided-power jet kernel is exactly Hankel, but the published close-cut
SAGBI theorem does not cover the nested tails here; its own Remark 2.17 gives
a failure of product-compatible initial ideals for cuts separated by two.
Nor can the full extension be discarded: the first-derivative degeneration
has rank only `12/22` at `A=1`, and positive specializations at `A=1,2` are
not reorientable to one-sign Plucker coordinates. Hence neither a one-page
associated graded nor direct total positivity proves strictness. The active
object is the full factorial two-edge path mapping cone, retaining every
factor of `Q_k(D)` and `Q_k(D+1)`. See
`MIXED-FALLING-STIRLING-MAPPING-CONE.md`.

The tempting shortcut through constant two-sided Borel covariance has now
been ruled out sharply. It works for `A=1`, but for `A=2` the five adjacent
Borel arrows give five independent normal directions to the left/right
orbit of the pencil, and for `A=3` the seven arrows give seven independent
directions. Hence the EK action must be lifted only after exteriorization,
through a genuine Plucker mapping cone. See
`TWO-SIDED-BOREL-COVARIANCE-BARRIER.md`.

The first mapping-cone quotient is now visible exactly. For `A=2`, the 729
charts taking one jet from each of the six node/multiplier blocks have rank
`208/211`; three `2/0` block-exchange charts complete the span, and those
three form one full `Sym^2` color packet. The responsible second Pascal
compound has Smith invariants `(1,1,2)`, so its only new integral support is
the already budgeted factorial prime. See `SIX-BLOCK-DEFECT-PACKET.md`.

The reason this first defect is quadratic is now an exact all-`n` identity,
not an inference from `A=2`. Since the node operator has spectrum `0,1,2`,
`q^M=I+(q-1)M+(q-1)^2 binom(M,2)`. The common additive recurrence converts
`UM` into a first additive difference and `U^2 binom(M,2)` into an integral
second Newton difference; no higher extension exists. Verification through
`n=10` includes the full ordinary-jet factor `exp(K_partial)`. Thus the
mixed mapping cone has width exactly two, and its sole new denominator is
the factorial `2`. See `THREE-NODE-NEWTON-MAPPING-CONE.md`.

The local color theorem has also been extended beyond its unit range. For
every compound degree `a<n`, explicit bidiagonal minors are
`k! r^k(p+r)^(a-k)`, `0<=k<=a`; hence the compound map is rationally onto
all `Sym^a`, with integral cokernel supported only at factorial primes. The
previous condition `2a<=n` remains the sharper unimodular range. See
`SPECTRAL-COLOR-COMPOUND-SURJECTIVITY.md`.

The node Newton operator can be saturated further to integral width-two
idempotents isolating nodes zero, one, and two. Therefore every interior
additive matrix layer `i<=n-3` is node-separable using only levels
`i,i+1,i+2`; only the highest two layers remain as boundary data. This is a
matrix-module theorem, while exterior totalization is still required. See
`INTEGRAL-NODE-PROJECTOR-THEOREM.md`.

The exact target complex for that boundary induction has now been located.
After reversing variables,
`K_A=product_j(x_1,...,x_(2j))^2=Borel(x_2^2x_4^2...x_(2n)^2)`.
Sinefakopoulos's shellable polyhedral complex for principal Borel ideals is
built by precisely these prefix-product mapping cones. It supplies a
geometric, periodic target for the source Newton filtration; the remaining
task is the strict cellular chain map from factorial-path Plucker packets.
See `PRINCIPAL-BOREL-CELLULAR-MAPPING-CONE.md`.

A decisive rank-threshold correction has now been found. Fixed three-node
surjectivity onto the whole principal-Borel target is false at `A=3`: all
`735471` maximal minors have zero coefficient at
`product_(i=0)^3 p_i^2`. This invalidates the proposed all-`A` three-node
strictness theorem, although its pure highest-layer theorem remains valid.

There is an exact uniform repair. With `n=A+1` distinct nodes and the two
zero-jet columns at each node, the determinant is
`Vandermonde(nodes)^2 product_k Q_k(1)Q_k(-1)`, where
`Q_k=P^(k)/k!`. Hence the principal-root coefficient is exactly the
Vandermonde square; for consecutive nodes it is
`(product_(j<n)j!)^2`. The toolchain must therefore use growing node count,
or an equivalent device reproducing this confluent Vandermonde lattice.
See `CONSECUTIVE-NODE-ROOT-DETERMINANT.md`.

Growing the node count alone is still not the complete repair. At `n=4`,
the p-only target has dimension 55; one fixed quadratic translation curve,
even with the Vandermonde root chart and larger node pools, gives sampled
rank 54. A second genuinely transverse curve
`U=V^2+V-1` gives a different 54-dimensional hyperplane, and the two chart
families together span all 55 directions modulo `1000003`, hence over
characteristic zero. The uniform replacement target is now a finite
quadratic-curve chart cover with growing nodes, not one curve with three
nodes. See `TRANSVERSE-QUADRATIC-CURVE-COVER.md`.

At the algebraic level, full all-`n` strictness is now proved for a universal
affine multi-orbit family. Give each output slot independent parameters
`Z=aU+tV,W=w`; Hall-match its target level `h>=k`; use `D^(h-k)` for spectral
color zero and `(D-1)^(h-k)` for color one. Extracting
`a^k t^0 w^color` leaves exactly `(h!/k!)U^kV^epsilon`, so the maximal
determinant is diagonal and nonzero. Finite interpolation converts parameter
coefficients into a finite actual chart cover. The unresolved issue is no
longer algebraic surjectivity, but compressing this cover to low-height
exponential orbits with an acceptable adelic/Roy budget. See
`UNIVERSAL-AFFINE-NODE-POLARIZATION-THEOREM.md`.

For spectral degree one, one exact local component of the multi-orbit
interpolation is now understood. At `Z=U,W=2`, the first `2n` tangent jets
have normalized coefficient matrix
`binom(r,d)j^(r-d)` for colors `j=0,1` and drops `0<=d<n`. This matrix is
unimodular: the `j=0` half is coordinate columns and the Schur complement is
a determinant-one consecutive Pascal minor. It isolates one slot for each
distinct `(j,d)` label at no integral cost. It does not allow repeated labels
in one epsilon block: the principal root repeats `(j,d)=(0,0)` and forces a
zero exterior product at one node. Node variation remains essential. See
`FIXED-NODE-BINARY-JET-STRICTNESS-THEOREM.md`.

The remaining obstruction is node-jet packing, already for binary colors,
and becomes sharper at growing spectral degree. For
colors `0,...,B`, complete fixed-node Hermite duality has size `(B+1)n`,
while Roy supplies only `K=N^s0` jets and admissibility forces
`s0<t0+t1`. The next construction must combine partial jet duality with the
two-dimensional node box at a cost below the full product `nB`.
## Two-layer Roy-box certificate at additive rank four (2026-11-25)

The p-only `n=4` defect is repaired inside the actual two-flow node box,
without changing the quadratic curve.  Each fixed layer `Z=mU+tV` has rank
54, but the rectangle `m=0,1,2,3`, `t=1,2` has rank 55 once mixed-layer
minors are admitted.  The explicit chart
`(8,16,24,25,32,41,43,49)` evaluates the fixed-layer null functional to
`-1296`; see `ROY-TWO-LAYER-P-ONLY-CERTIFICATE.md`.

This is a characteristic-zero finite certificate, not an all-rank theorem.
The active compression problem is now sharply localized: exterior
straightening must pack repeated `(color,jet)` labels into distinct Roy
nodes while retaining the mixed-layer polarization.  For `B=1`, local
Hermite functional calculus costs at most `2A+1` invariant jets, which fits
asymptotically because `s0>t0`; the node count also fits because
`2s1>t0`.  Proving that these two resource inequalities suffice after
alternation is the next target.

The local binary spectral part is now closed integrally.  For every
`0<=d<=A` and color `c=0,1`, an integer polynomial of degree at most `2A+1`
in `D=partial_Z+W partial_W` equals `partial_Z^d` on color `c` and zero on
the other color.  This is the Chinese remainder theorem for
`T^(A+1)` and `(T-1)^(A+1)`, whose difference is a unit over `Z`.
Consequently `s0>t0` supplies enough Roy jets with no finite-place cost.
See `BINARY-SPECTRAL-JET-PROJECTOR-THEOREM.md`.

There is a new directional-capacity warning.  In the quadratic chart
`U=V^2-1`, the simple principal-root determinant sees a Vandermonde only in
the `m` coordinate of `Z=mU+tV`; Roy has only `L=N^s1` distinct `m` values
while `A=N^t0` and `s1<t0`.  A sampled `2 x 2` node box at `n=4`, even with
all local jets, has rank 36 and misses the root coordinate, whereas the
`4 x 2` box reaches rank 55.  Thus `L^2>A` is not yet a sufficient packing
theorem.  See `ROY-ANISOTROPIC-ROOT-CAPACITY-GATE.md`.

The directional warning is now an exact all-rank theorem for the binary
quadratic model.  Positive jets never contribute to the principal root.
Zero-jet charts are governed by an explicit confluent evaluation matrix:
its odd-row projection contains only the vectors
`(1,m,...,m^(n-1))`, one direction per distinct `m`.  Hence the root needs
at least `n` distinct `m` values, regardless of the number of `t` layers.
Since Roy has `L=N^s1<A=N^t0`, the actual node box eventually misses this
root.  Consequently the universal affine-slot strictness theorem cannot be
compressed by node packing alone.  The next model must restore the full
spectral degree and the origin-multiplicity quotient, or supply genuinely
independent auxiliary vectors.  See
`PRINCIPAL-ROOT-ANISOTROPIC-CAPACITY-THEOREM.md`.

The full-spectrum origin-filtered space has now been identified exactly as
a type-I Hermite--Pade module for `1,e^z,...,e^(Bz)`.  Mahler's perfect-system
duality supplies adapted type-I/type-II transfer matrices, but complete
Wronskian inversion remains supercritical by the known Smith-exponent bound.
Small exact models show real compression after imposing the origin filter:
the `(A,B,T)=(1,2,2)` maximal-minor space reaches its intrinsic rank 31 with
two `m` values, and `(2,2,4)` reaches the observed rank 185 with two values;
additional sampled nodes do not enlarge it.  The next target is a blockwise
Mahler--Pluecker theorem proving an `A/(B+1)`-scale node law and primitive
determinant cancellation.  See
`ORIGIN-FILTERED-HERMITE-PADE-CAPACITY.md`.

The additive-degree-one block is now closed uniformly in spectral degree.
For the twice-origin-filtered space `K_B`, the map to the `Z`-coefficient
vector has kernel `H_B=(W-1)^2 Q(W)`.  Every curve chart determinant vanishes
to second order along `H_B`, and spectral Hermite interpolation plus two
distinct additive nodes proves that the determinant span is exactly
`I(H_B)^2_4`.  The projector cost is `O(B log B)` and needs only `2B+2`
Roy jets, so it is subcritical.  This supplies the first rigorous
Mahler--Borel layer for the proposed higher-degree mapping cone; see
`ORIGIN-FILTERED-A1-MAHLER-FLAG-THEOREM.md`.

The higher-degree necessary target is also now proved.  The origin-filtered
coefficient space has the Mahler flag
`F_h=K_(A,B,T) intersect {deg_Z<=h}` with exact dimension
`max(0,(h+1)(B+1)-T)`.  Every `2A+2` chart determinant vanishes along `F_h`
to order at least `2(A-h)`, so the complete coefficient image lies in the
flagged principal-Borel ideal
`intersection_h I(F_h)^(2(A-h))`.  The active open statement is equality
for actual Roy nodes and a subcritical primitive Pluecker cost; see
`ORIGIN-FILTERED-FLAG-VANISHING-THEOREM.md`.

An abstract Hall-matching theorem now proves equality for the complete
parabolic operator model: maximal minors of all flag-preserving columns span
exactly the Mahler flagged ideal above.  Hence the higher-degree algebraic
gap has been reduced to one precise statement: the actual Roy translated
jet packet must be an exterior rank condenser for this parabolic Hom space,
even though it cannot span that Hom space operator by operator.  See
`PARABOLIC-MINOR-FLAG-IDEAL-THEOREM.md`.

One genuine higher additive layer now passes the actual-node condenser test.
For `(A,B,T)=(2,2,4)`, the Mahler flag target has dimension 185, and the
complete two-node chart family has rank 185 modulo `1000003`; containment
therefore proves equality over characteristic zero.  This validates the
parabolic condenser mechanism beyond the uniform `A=1` theorem, though no
all-`A` node bound or adelic estimate is yet available.

The associated-graded node-capacity arithmetic is now closed in all sizes.
For `M` consecutive additive nodes and spectral block multiplicity `b`, the
normalized confluent matrix has entries `binom(h,a)m^(h-a)`, rank threshold
`Mb>=A+1`, and largest Smith factor dividing

```text
((M-1)!)^b lcm(1,...,M-1)^(b-1).
```

Hence at `M=ceil((A+1)/b)` its logarithmic cost is `O(A log A)`, below the
Roy exponent `u`.  The same explicit cardinal Hermite basis constructs a
single integral dual vector `Hx=D e_r` with logarithmic norm `O(A log A)`;
this is the correct rank-one primitive object and avoids raising `D` to the
exterior rank.  Small Smith forms verify the divisibility exactly.  See
`BLOCK-CONFLUENT-SMITH-UPPER-BOUND.md` and
`computations/block_confluent_node_capacity.py`.  The remaining theorem is
the primitive filtered lift from this block to the actual origin-filtered
Roy Pluecker packet.

The actual-packet evidence now extends through additive degree six.  Exact
projected-minor certificates reach the full Mahler flag target in the cases
`(A,B,T)=(3,1,4),(3,2,6),(3,2,7),(3,3,12),(4,2,10),(5,1,8),(6,1,10)`.
For `(4,1,5)`, two nodes have rank `803/812` while three reach `812/812`, so
the node threshold is genuinely visible in a thicker flag.  By contrast,
the thin-kernel cases `(5,1,8)` and `(6,1,10)` already close with two nodes;
therefore `ceil((A+1)/(B+1))` is a uniform block capacity upper bound, not a
necessary node count after origin filtering.  The precise all-rank target,
including the one-denominator primitive lift, is recorded in
`BLOCK-MAHLER-PLUCKER-LIFT-TARGET.md`.

Mahler's original adjacent-profile formulas have now been matched to the
rank-one quotient architecture.  Increasing one type-I profile coordinate
gives a transfer matrix

```text
[z+alpha beta; gamma I],   det=z,
```

so `alpha=beta gamma` and the matrix factors as a left shear, one diagonal
rank-one `z` modification, and a right shear.  This rules out the need for a
generic full-Wronskian lift at the algebraic level and identifies the exact
new arithmetic task.  Exact reconstruction for the exponential spectrum
shows that the two shears cannot be bounded separately.  For equal profile
`(n,...,n)`, their entries contain reciprocal powers of
`d_j=(-1)^(B-j)j!(B-j)!` and can have height `Theta(nB)`, but each paired
product cancels to the small harmonic factor `n/(h-c)`.  Thus the correct
target is a coupled primitive-Pluecker cancellation before any height bound,
then attachment of the one surviving boundary line to the block Hermite dual
vector.  See `MAHLER-ADJACENT-RANK-ONE-FACTORIZATION.md` and
`computations/mahler_exponential_adjacent_audit.py`.

The reciprocal shear cancellation has now been upgraded to an exact balanced
gauge theorem for arbitrary profiles.  Conjugating by
`w_j(rho)=rho_j! product_(ell!=j)(j-ell)^rho_ell` turns the adjacent transfer
into the identity off one row and column, with entries `-1` and
`rho_h/(c-h)`.  Therefore all huge spectral Vandermonde powers are gauge
artifacts; the balanced transfer has common denominator only
`lcm(1,...,B)`, of logarithmic size `O(B)`.  Adjacent gauge changes multiply
coordinates only by `rho_c+1` or `h-c`.  The remaining finite-place theorem
is now a local Smith-exponent statement that these diagonal changes cost one
factorial chain and one spectral lcm in the primitive exterior quotient, not
their determinant product.

The origin-lattice half of this statement is now proved by avoiding the full
profile chain.  With `b=B+1` and `q=ceil(T/b)`, the first `T` origin jets on
the divided-power boundary box `0<=deg_Z<q` are the first rows of the block
matrix `binom(k,i)j^(k-i)`.  The block Hermite denominator supplies one
integral right inverse of logarithmic cost `O((T+B)log(T+B))`; the same right
inverse corrects every higher additive layer and splits the full Mahler flag
after one localization.  At Roy scale this is `N^(s0+o(1))=o(N^u)`.  Thus
the earlier `AB log B` complete-Wronskian barrier is real but no longer
relevant to constructing the origin-filtered lattice.  See
`ORIGIN-JET-BLOCK-SPLITTING-THEOREM.md`.

The standard folded-Wronskian rank-condenser theorem has now been audited
against the actual Roy exponents.  Its unweighted bad-seed bound is of order
`A^2B/K`, with exponent `2t0+t1-s0=1.72` at the current feasible tuple, far
above the available node exponent `s1=0.66`.  Exact operator-space ranks also
show that full parabolic-Hom surjectivity needs complete jets even when the
exterior minor space is already full.  Hence the remaining strictness theorem
cannot be imported verbatim: it must be a Schubert-weighted exterior
folded-Wronskian bound whose pivot-gap loss is `O((A/(B+1))(K-A))`, together
with coefficient triangularization in the principal-Borel basis.  See
`FOLDED-WRONSKIAN-ROY-APPLICABILITY-AUDIT.md`.

A decisive asymptotic correction has now been proved.  Put
`h0=floor(T/(B+1))`.  The Mahler flag target contains the forced monomial

```text
x_h0^(2(h0+1)) product_(h>h0) x_h^2.
```

In every determinant term contributing to this coefficient, the factors at
levels `h>=h0` are forced to occupy their matching high output rows with zero
additive lowering.  At a fixed `(m,t)` node, all invariant jets are
proportional on this zero-lowering component, and the pole-leading
coefficient is `m^h`, independent of `t`.  Therefore complete actual-node
flag equality needs at least `A-h0+1` distinct `m` values.  This exactly
explains every finite threshold, including the `803/812` two-node defect at
`(4,1,5)` and its repair with three nodes.  Asymptotically
`A-h0+1=N^(t0+o(1))`, beyond the Roy supply `N^s1`.  Hence the proposed full
Mahler-flag exterior condenser and its `A/(B+1)` node law are false for the
actual packet.  The block Smith and origin-splitting theorems remain valid,
but they can only be used on a smaller quotient.  The active target is now
to identify the partial exterior module that controls the adjacent
rank-one primitive-Pluecker ratio while killing this inaccessible root
coordinate.  See
`ORIGIN-FILTERED-PRINCIPAL-ROOT-NODE-LOWER-BOUND.md`.
# 2026-11-25: pointwise rank-one pivot after the full-flag obstruction

The full origin-filtered Plucker flag has now been replaced by the strictly
weaker object actually used by the contradiction: for a fixed auxiliary
polynomial `P`, the adjacent pair `A(P)=[c(P);B(P)]` and the functional of
`c(P)` on `ker_Z B(P)`.  Exact quadratic-curve Smith audits show that this
pointwise pair can already have ranks `d/(d-1)` with two nodes even when the
full coefficient flag provably needs three.  In particular the case
`(A,B,T)=(4,1,5)` has pointwise ranks `10/9` and adjacent index `2` with two
nodes, while its full principal root requires three distinct additive nodes.

This removes the root-capacity obstruction from the rank-one quotient, but
does not close the argument.  Generic primitive pivot-cofactor certificates
grow rapidly (about `5*10^14` already at `(6,1,10)`), whereas their adjacent
Smith indices remain `1,2,4,20` in the tested range.  The remaining theorem is
therefore a balanced reachable-kernel lemma controlling the norm or
projective ratio of one fixed-`P` kernel vector.  See
`POINTWISE-RANK-ONE-CERTIFICATE-TARGET.md` and
`computations/origin_filtered_rank_one_index_scan.py`.

The qualitative pointwise strictness is subsequently closed by an explicit
jet-shift selector.  For the highest active spectral color `J`, the operator
`(E-J)^d product_(ell<J)(E-ell)^(A+1)` kills every lower color and produces a
nonzero constant.  Its raw degree is `O(AB)`, but its coefficient norm divided
by the produced constant has only `O(A log B)` height because the spectral
factorials cancel exactly.  The remaining obstruction is distributing this
order-`AB` scalar functional across `L asymp AB/K` node blocks of `K` jets,
then proving the one-copy Hasse--Smith bound.  See
`SINGLE-NODE-SPECTRAL-SELECTOR-THEOREM.md`.

The distributed matrix is now identified as the two-operator Krylov matrix
for `J=S+N` and `A_U=2^S exp(UN)`.  Constant-factor node oversampling changes
the quantitative picture: in the exact `(A,B,K)=(3,2,4)` audit, the minimum
polynomial-right-inverse degree drops from `4` at four nodes to `1` at six
nodes, and an exact minimum-Euclidean-norm row at six nodes has `l1` norm
about `640.94`.  Its 141-bit common denominator cancels against the produced
constant in the projective ratio.  The active archimedean target is therefore
a balanced shifted-Popov/frame bound for one selected row, coupled to the
separate one-copy Hasse--Smith finite bound.  See
`DISTRIBUTED-SELECTOR-KRYLOV-POPOV-REDUCTION.md`.

# 2026-11-26: full-frame invalidation and corrected fixed-Roy endpoint

The full production-lattice stable-frame target is now refuted twice.  A
highest confluent divided-difference functional gives an explicit column
vector with

```text
-log sigma_min(G_M)>=N^(1+epsilon+o(1))
```

on the epsilon track, uniformly for all original node rows.  Independently,
any lower frame exponent below `u` contradicts the nonzero integer
Waldschmidt--Roy vector whose sampled box is `exp(-N^u)`-small.  The proposed
relation-quotient escape is type-invalid: the actual relation operator maps
from the full Roy coefficient lattice to relation-normal-form coordinates;
it is not a coefficient-side quotient.

The replacement objects are now literal.  For the two-logarithm test, the
same Roy polynomial emits a labelled Sylvester resultant which is nonzero and
retains the selected Roy-small value as a branch factor.  More intrinsically,
after fixing the primitive Roy vector, the actual saturated Macaulay map
`M_N(p_N)=[B_N;c_N]` has a rank-one adjacent exterior endpoint.  Its minimal
sufficient anomaly is

```text
REA_N=min_(Bx=0,cx=E!=0) log(a_N ||x||/|E|).
```

The active quantitative gate is `REA_N=o(N^u)` at finite cutoff, after the
common base divisor of the adjacent determinantal ideals is cancelled.
Pointwise rank strictness and ordinary resultants do not prove this: the
former allows rank-stratum condition blowup, while the latter pays the
supercritical degree-times-height cost.  See
`OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md`,
`OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md`,
`CORRECTED-EAAC-LITERAL-SYLVESTER-ENDPOINT.md`, and
`RESULTANT-EXTERIOR-FIXED-ROY-ENDPOINT-REDUCTION.md`.

These two corrected endpoints have the same Roy input but are not yet one
based object: no emitted chain/basis map identifies the Sylvester determinant
with an adjacent cofactor chart of `M_N(p_N)`.  Their nonvanishing and metric
claims remain separately typed until such a comparison is constructed.

Formal complementary-minor compression on the Sylvester side is now
refuted: one primitive common-`P` interpolation family has a primitive
Taylor-complement minor vector of norm at least `H^(r-1)`.  The surviving
theorem must use the fixed
curve through the selected point and the Roy grid/Hasse blocks before
splitting coefficient directions.

Even on that curve, a universal translated-grid recurrence is now ruled out.
Roy translations and invariant Hasse jets lie on one `D`-flow orbit, whose
degree-only integral annihilator contains
`prod_(c=0)^(dB)(E-2^c)^(dA+1)`.  A primitive polynomial on the actual fixed
relation curve makes this bound sharp, forcing log height `Omega_d(A B^2)`;
on the epsilon track this exceeds the target exponent by `13epsilon/8`.
Thus the surviving Sylvester supplier must use Roy smallness before forming
the recurrence and prove an actual spectral quotient/collapse that retains
the nonzero endpoint.

Fixed-cutoff smallness still does not delete exact frequencies: primitive
full-spectrum examples have arbitrarily small finite `D`-jet packets and a
nonzero literal endpoint.  Product-formula exactification would work if the
recurrence residuals admitted algebraic-integer lifts with controlled size at
every embedding.  The current residuals are `R_m(log 2)`, not number-field
elements, so a direct quantitative Subspace Theorem invocation is
type-invalid.  The next admissible interface is `AdelicResidualLift` with
subcritical all-place height and endpoint-preserving descent, or the same
max-type lower bound at `log 2` stated directly.

The current branch norm does not emit that lift: it removes `V` but remains
over `Q(U)`, and at `U=log 2` there is still no number field.  An algebraic
specialization that simultaneously transfers the Roy-scale value, controls
all conjugates and denominators once, and reflects polynomial zeros would
already prove the missing max-type estimate; exact algebraic
`exp(alpha)=2` is impossible.  Coefficient-side norms and fixed number-field
linear functionals also fail distinguished-place domination.  The narrowed
open interface is `AnchoredAdelicComparison` on the actual finite residual
module, including based zero reflection and endpoint preservation.

Coefficient embedding now closes zero reflection and nonzero-endpoint
preservation, but a precision-cost conservation theorem rules out the
standard metric completions.  Encoding evaluation at `log 2` to precision
`exp(-lambda)` adds exactly `lambda` to the Archimedean determinant degree;
polarity and transference only move that cost, and every nonzero algebraic
specialization or Hermite--Pade/Mahler determinant pays it at the other
places by the product formula.  Direct-sum Hasse components pay once per
independent anchored direction.  Moreover, transcendence of `log 2` makes
evaluation injective on finite subspaces of `Q[U]`; exact based relations
therefore reduce coefficient and anchored ranks equally.  Ordinary scalar
relation-conditioned anchor-rank defect is identically zero, even when the
selected Sylvester endpoint survives the relation quotient.  The surviving
target is a positive metric/exterior defect on the fixed-Roy adjacent
exterior endpoint after primitive-content/saturation cancellation, with all
complementary and denominator costs subcritical.

On the fixed-Roy exterior side, finite-cutoff FREA is reduced to `AFREC` on
the same based endpoint: actual Roy-box exterior packing, Rees `z`-saturation,
common bulk contraction, returned-boundary control, adelic cancellation and
controlled cofactor charts.  Fixed-three-node strictness is false from
`A=3`, while a growing-node Vandermonde anchor costs `Theta(A^2 log A)` if
charged separately.  It may be used only as a nonvanishing witness inside an
adjacent determinant-line cancellation.

The complete origin-filtered principal-Borel complex is no longer an admissible
literal AFREC target.  A pole-leading associated-graded audit proves that its
forced principal-root generator requires `A-h0+1` distinct first-flow nodes;
the actual Roy box is asymptotically short, and neither the second flow nor
positive jets, colours, localization or chart combinations repairs that rank.
The surviving first-arrow problem is to construct a partial/actual-image
cellular module, or a rigorously specified quotient/multi-valuation target,
before attempting Rees saturation and FREA.

The literal actual image now gives a canonical integral first arrow and an
exact unfiltered adjacent-image determinant-line cancellation.  Its induced
Rees embedding in the ambient target is automatically `z`-saturated, but the
actual source map is strict exactly when
`Delta_(N,h)=(A_N intersect T_h)/Phi_N^0(S_h)` vanishes in every active degree.
This is the precise remaining source-side obstruction.  A small actual packet
has 22 occurring flag coordinates but image rank 18, proving that the image is
not obtained by deleting monomial coordinates and is not presently a
lattice-path polymatroid target.  Uniform hidden-lowering vanishing, adjacent
projection strictness, and the subcritical image-index/returned-boundary bound
remain open.

The natural individual-chart filtration has genuine hidden lowering, so
uniform `Delta_(N,h)=0` is false.  The linear Roy leading block is explicit
and has a localized confluent-Vandermonde pivot, but its full spectral minors
carry a forced `2^(B(B+1)/2)` factor.  A literal `A=1,B=1` exterior packet
already combines five weight-four charts into a nonzero weight-two output.
Thus source strictness must be replaced by a based multilevel lowering
complex with terminating leading-syzygy descent and subcritical coefficient
control.  The adjacent projection itself is automatically filtered-strict
for the natural constant-line quotient filtration and is no longer open.

Fraction-free leading elimination now constructs that multilevel lowering
presentation algorithmically at every finite cutoff: weight strictly drops,
termination is automatic, and one explicit localization gives a based strict
actual-image complex.  The first actual packet closes with graded ranks
`5+8+5` and exact Smith data.  The remaining issue is quantitative and
simultaneous: separate pivots overpay the leading contents, while generic
Hadamard estimates charge the entire exterior rank.  Universal Pluecker
relations cannot generate the specialized linear lowering syzygies.  AFREC
therefore needs common Pascal/Krylov/factorial-path generators and identical
bulk bases for the augmented and boundary maps so that all bulk basis costs
cancel in one adjacent determinant line.

The simultaneous common-bulk algebra is now an all-rank theorem under the
integral split-kernel interface `SKI`.  For
`S=Z e_* direct_sum S_0`, `B(e_*)=0`, `c(e_*)=a`, and
`c|S_0=lambda composed_with B|S_0`, an integral target shear gives
`UM=diag(a,B_0)`.  Hence the augmented and boundary maps have literally the
same lowering generators, finite-difference syzygies and factorial pivots;
their maximal-minor content and Archimedean wedge-volume ratios are both
exactly `|a|`.  The falling-factorial Pascal matrices supply an infinite
all-rank family with Smith list `0!,1!,...,q!`.  A counterfamily with return
`p^(n-1)` proves that adjacency alone is insufficient.  AFREC is now reduced
on this side to constructing the actual Roy primitive returned vector and
lowering-stable unimodular complement, proving `SKI` over `Z[D^(-1)]`, and
showing `log|aD|=o(N^u)`.

For every actually displayed rank-one adjacent pair, the primitive return
and localization arithmetic are now constructive:
`a=cont_(r+1)(M)/cont_r(B)`, while Smith coordinates give
`D=lcm_i d_i/gcd(d_i,b_i)` and an exact primewise optimum over integral
complements.  Lowering stability still needs a stable integral lift.  The
existing `A=1` exterior packet cannot instantiate these formulas as the Roy
endpoint: its 53-to-22 map has rank 18 after deletion of every one of its 22
coordinates, so no coordinate realizes the required `18 -> 17` constant-
line jump.  The next object-level provider is the selected fixed-`p_N`
saturated `M_N=[c_N;B_N]` with labelled primitive constant and lowering
action; its content ratio and optimal Smith denominator must then be proved
subcritical on the same common-bulk basis.

The object design is executable on a first finite prototype.  For the fixed
principal relation `p=(V)`, declared saturated bases give a literal
same-source pair of ranks `3` and `2`, primitive return `a=1`, an integral
split-kernel basis with no shear, and the exact exterior identity
`(Lambda^3 M_*)J=Lambda^2 B_0` for `J(w)=e_* wedge w`.  This proves that the
endpoint, SKI and common exterior bulk can be simultaneously based.  It is
not the production selected `p_N`; the production provider must emit the
same fields together with its lowering matrices and same-Roy-vector object
binding before this finite closure can enter FREA.

The selected-polynomial dependence is no longer an ambiguity.  Once the
arbitrary relation quotient has supplied an integral saturated normal-form
map and complete labelled sources, a fixed integer tensor contracts with the
literal Roy coefficient vector:
`M_N(p_N)=sum_(i,j) p_(i,j) T_(N,i,j)`.  This is functorial in any already
selected existential `p_N`; no canonical auxiliary polynomial is required.
The coordinate-prime `(V)` family verifies this construction for every
polynomial of bidegree `(2,1)` and recovers the fixed packet.  Conversely,
exact examples prove that degree/height bounds do not determine the returned
factor or even the rank jump, and that the same polynomial has different
endpoint matrices modulo `(V)` and `(V-U)`.  Hence the live production gap is
the same-object arbitrary-prime `rho_N`, full four-face/source labels and
lowering matrices, followed by the subcritical `log|aD|` estimate.

For every primitive homogeneous linear relation prime, these finite fields
are now emitted in all degrees: a determinant-one Bezout coordinate supplies
the saturated normal form, the same selected polynomial carries a complete
derivative collar, tangent lowering is integral and terminating, and all four
face labels and incidence matrices are explicit.  Finite return and
localization are computable on the same endpoint.  A highest-derivative pure
constant standard column gives `a_N | c_m=A!Q(3*2^m)` with `m<=J`.  The
localized projector `P_m=I-e_m c_N/c_m` satisfies
`B_NP_m=B_N`, `M_NP_m=[0;B_N]`, and its displayed common denominator
`D_m` divides `|c_m|`.  Thus the ordinary endpoint SKI has
`log|a_ND_m|<=2log|c_m|=o(N^(27/20))`.  The missing qualification is
lowering stability on the complete folded complex: this projector does not
generally commute with tangent lowering.  The actual FFR
truncation-commutator homotopy remains open, and the result does not cover
nonlinear primes.

The obvious FFR comparison for this family is false.  Relation and cellular
rectangle contractions exist integrally, but their anchored truncation
commutator is zero.  The separate four-return shift complex has different
chain ranks, and tangent lowering cannot be extended over ordinary cellular
edges because of an augmentation obstruction.  A successful FFR supplier
must therefore be a typed non-product Spencer/translation complex attached to
the actual production multiplication and jet arrows.

One literal component of that complex is now closed.  The complete Leibniz
cell `R-S-C=0` contains the actual `-sk` return arrow, and its primitive
coherence vector `(1,-1,-1)` has only unit Smith factors.  Hence its local
`D_Spencer` is one, its support is the diagonal boundary collar, and its
height is `O(log(qE))`.  The return by itself evaluates nontrivially, so this
does not identify the other faces or prove the complete folded homotopy and
global `D_N` bound.

The full folded-face audit shows the remaining obstruction is not merely an
unknown estimate.  Colour and ordinary-jet growth each add four rational
target defects on the first actual packet, and Smith form gains two new
2-primary directions.  The actual synchronized source companions still do
not contract them.  Exact saturated face denominators are 6 and 24.  Since
the defects lie in the evaluation kernel, the correct next supplier is an
evaluation-compatible typed corner hitting these mod-two classes, or a
boundary-scale Smith/Gram estimate for the retained defects.

There is no basis-free metric gain hidden in this prototype.  Its raw
content-normalized Pluecker norm ratio is `sqrt(74)`, but the certified
unimodular SKI basis makes the same-object exterior quotient exactly one.
An integral shear family makes the raw ratio arbitrarily large at returned
factor one and then normalizes it to one, proving that primitive compound
norms are not `GL_Z`-invariant defects.  A production metric gain must be
measured in the fixed natural Roy metric and remain positive only after all
shear, saturation, complement and localization costs are charged.

For the `A=2, z=1` determinant, the integral target has also been sharpened.
The unit-strength primitive-content assertion is false at `n=9`, where the
primitive lowest coefficient has absolute value `81`.  The needed statement
is only `TwoPrimaryPrimitiveContent`: equality of the 2-adic valuation of the
lowest nonzero coefficient and the coefficient content, equivalently odd
primitive constant term.  This all-order equality remains open.

An all-order integral normalization now extracts
`D_n(q)=2^(2n)H_n(q)`, where `H_n` is the double binary-Hasse alternant with
entries `q^(jm) binom(m,a)binom(j,k)` for `a,k<=2`.  The order `n=5` has an
explicit one-dimensional mod-two kernel but is closed by its next Smith page.
For every other order the missing theorem is the exact equality of the
`q`-adic initial orders over `Q` and `F_2`.  Modulo two the Hasse pattern has
period four, reducing the issue to parity of minimum-cost perfect matchings;
exact data support an `n -> n+4` condensation law but do not prove it.  This
`BinaryDoubleHasseStrictness` is the current minimal A2 supplier.

At `n=7`, however, the exact tropical assignment minimum is 117 while the
binary determinant begins in degree 119; all minimum-cost matchings cancel
modulo two.  Thus an optimal-assignment or tropical-dual proof is insufficient.
Any four-residue transfer must retain the parity generating function for
successive cost layers.

The exact `n -> n+4` Laplace expansion supplies transfer geometry, but its
first twenty-state closure candidate is false.  A fixed-channel masked
anti-Monge exchange and the support recurrence `G_n -> G_(n+4)` hold at all
orders, proving support poisedness for `n=3,4` and all `n>=6`, with `n=5`
the unique support obstruction.  At `N=10`, however, a candidate-cost
matching uses `m=5`, and a genuine nonzero `m=5` Laplace state occurs at
excess three.  Therefore the `m=3,4` window cannot close through excess
three.  The corrected theorem is `ExpandedBoundaryClosure(e)`: enlarge the
exact parity state window at least through `m=5`, or first prove a parity-
preserving cancellation quotient, and then close the transition matrix.

The expanded `m=3,4,5` window has now been enumerated exactly through excess
three.  Its 84 states close with identical typed excess and initial parity on
the first complete residue cycle `r=7,8,9,10 -> r+4`; no `m=6` enlargement
is forced in that cycle.  There is a genuine preperiod, since `r=6 -> 10`
introduces a new excess-three state.  Thus the finite recurrent state set is
now explicit, but an all-order invariant/cancellation theorem is still
required before `ExpandedBoundaryClosure(3)` or binary strictness can be
claimed.

The same complete typed lists also survive an independent held-out cycle
`r=15..18`.  More importantly, a size-uniform deletion lemma proves that
Hungarian reduced-cost edges above three cannot affect the first four
normalized coefficients; all relevant held-out edges occupy a fixed-width
anti-diagonal band.  All-order closure is now reduced to explicit uniform
dual potentials and a coefficient-bearing four-step transfer identity.  The
second finite period alone is not used as an induction theorem.

The coefficient-bearing good sector is now proved all-order.  The 84 states
are explicitly the `(3,6)` exchanged-subset signatures with level counts
`1,18,45,20`, and the four-step Laplace sector has fixed `12 x 12` coefficient
blocks, period-four masks and affine-in-order exponents.  It nevertheless
does not close.  A retained state has an omitted assignment-excess-one edge,
although its characteristic-two contribution cancels until relative degree
five, so this only defeats estimates-only deletion.  A separate `r=7` state
gives the strict coefficient counterexample: the full determinant minus the
84-sector has valuation three and is nonzero modulo `q^4`.  That state is not
in the retained packet, so finite retained repetition remains intact while
uniform all-84 closure is false.  The active supplier is now a finite
two-sided signature enumeration followed by period-four dual potentials and
an exact transition on that enlarged graph.

That first two-sided signature type has now been exhaustively tested through
degree three on `r=7..14`.  Three residue transitions close, but `r=9->13`
has four strict new states because a structurally singular support component
at `r=9` becomes live.  Their exact characteristic-two sum first contributes
at normalized degree two.  Hence period-four closure of the present type is
false; a valid finite cocycle must add support-age/defect data or widen the
two-ended window before uniform dual potentials can be useful.

The degree-two discrepancy itself is now resolved: three entrants are
cross-`T` transitions from existing standard states and carry all `q^2`
mass, while the one genuine defect vanishes through relative degree seven.
The correct finite state records the pair `(E,H)` of low support and actual
bulk holes; scalar support age or `E` alone is false.  Closing the exact graph
for `r=7..10` gives a 119-state candidate (`84+34+1`).  Its all-order closure
is still open and is not inferred from this audited window.

The support transport itself is all-order: the shifted core has a fixed
twelve-column complement and an exact `12 x 12` four-step Hasse block.
However, a genuine external support source at `r=7` has normalized gap `17`,
so the 119 states are not closed without the degree-three cutoff.  The exact
remaining supplier is a uniform external-source degree bound or cancellation
through degree three.

An edgewise version of that supplier is false: an explicit external edge at
`r=10` has optimal-dual reduced cost three.  Completing the forced matching,
however, costs exactly 16 at `r=10,14,18` and produces one explicit external
state.  The valid all-order target is therefore a complete-source gap
`Gamma_r(tau,sigma)>=4`, not a per-edge bound.  A parametric primal-dual or
alternating-path reduction is still required; three period-four instances
do not prove it.

The external family is nevertheless finite uniformly in the order.  An
all-`r` support-preserving alternating swap proves that every degree-at-most-
three source has prefix-closed tail holes on twelve modulo-four chains.  For
the 119 targets, this bounds `|E|<=9`, `|H|<=12`, the highest hole level by
50, and the number of corner types by `49,250,019` per target.  The remaining
task is a parametric `Gamma>=4` certificate on this fixed finite family, not
an uncontrolled infinite-source argument.

A second all-order reduction replaces the coarse corner count by a fixed
twelve-type Hall problem.  The 4096 row subsets reduce to 49 sharp necessary-
and-sufficient capacity inequalities.  Substituting `c=a-e+ell` turns them
into linear constraints on prefix lengths and exposed low columns.  Feasible
prefix profiles fall from 1,352,078 to 356,703, and the exact per-target
corner count is at most 21,474,922, about 56 percent below the previous
maximum.  This is still support feasibility, not the required uniform cost
gap `Gamma>=4`.

The parametric core has now been reduced further without extrapolating the
finite scans.  Its twelve new rows have exact affine cost
`T_r=18r+kappa_(r mod 4)`, and every optimal interior Hungarian dual lifts by
`U_(j+4)=u_j`, `V_m=v_m+4m`.  All unresolved growth is confined to one
24-variable top-row/high-column boundary LP.  Symbolically, whenever source
and target core assignments obey the same-residue recurrence, the complete
source gap satisfies `Gamma_(r+4)=Gamma_r`.  The recurrence is not yet an
all-order theorem: five states are singular at `r=13` and first become live
at `r=17`, so unconditional period-four recurrence is false.  The remaining
target is a support-age-qualified finite preperiod and boundary-potential
certificate, followed by the finite check `Gamma>=4`.

That conditional recurrence is now an all-order theorem on the certified
119-state family.  A twelve-type Hall calculation gives every state's exact
support age and the smallest uniform cutoff `R=14`; the five late states
share one affine Hall defect.  Literal boundary rewrites and closed
cohort-age dual potentials prove
`A_(r+4)=A_r+4S_r+18r+d_rho`, with
`d=(88,88,87,88)` after residue anchors `(16,17,14,15)`.  Therefore every
fixed 119-state transition has exactly period-four `Gamma` after activation.
Five age-two states require one Boolean preperiod field
`age2_not_yet_paid`, used only at `15->19`.  The remaining A2 obligations
have now been reduced further: the 119 transition family is globally closed
at every order, and every external source has `Gamma>=4`.  The bound is sharp
in every residue and in both birth/stable phases.  The finite boundary has 12
rows and at most 18 columns; no state augmentation is required.  What remains
open is the parity/coefficient cancellation on the internal `Gamma<=3`
transitions of the closed 119-state system.

That last excess-three target is now refuted exactly.  Over
`F_2[q]/(q^4)` the four sparse `119 x 119` polynomial transfer matrices are
periodic and their birth/stable versions agree entrywise.  Residues zero,
one and three fix their anchor vectors, but residue two satisfies
`M_2 x_2=q x_2 mod q^4`.  Starting at `r=14`, the whole vector is delayed at
`r=18,22,26`; at `r=26` all 119 coordinates vanish through relative degree
three.  Thus the state census is not the defect.  The next valid computation
must raise precision to at least degree four and include the external
transitions with sharp `Gamma=4`.

## 11. Part VIII common-witness upgrade

The readable-book audit of Part VIII closes a structural ambiguity in the
transfer design.  `HypsAlt` has 46 fields, but it does not permit 46
independent witnesses: one family class and one selected bundle are chosen
first, and every local, spectral, lattice, metric, evaluation, period,
covolume, counting and error field is a projection of that same bundle.
Thresholds are intersected before the final selection.  Thus separate
eventual-existence statements cannot be combined after the fact.

The corresponding Schanuel target is the ten-field
`CommonRoyHypsAltLite`: one endpoint object, one dependency-ordered
selection, commuting maps, separating tests, compatible integral lattices,
reference/twist coordinates, a height bound for the actual quotient lattice,
counts on the same labels, one closed threshold ledger and a consumer that
accepts only the assembled record.  This is an interface theorem, not yet a
supplier theorem.  Howe duality, Siegel--Weil/Rallis identities, unitary
mass and volume formulas, Petersson/discrete-series estimates and the CM
theta kernel do not transfer without a genuine automorphic realization.

`CommonRoyHypsAltLite` remains OPEN: the same-object evaluation/period map,
actual quotient covolume/height bound and closed common selection have not
been constructed.  Gate I therefore remains open.

## 12. Kummer label provider boundary

For algebraic labels, the toric 1-motive `M_a=[Z -> G_m^s]` and its Poincare
biextension give a genuine label-sensitive same-object row.  A character
`b` evaluates to one algebraic number `alpha_b`; its finite valuations and
Kummer class, and its chosen archimedean logarithm modulo `2*pi*i`, are
realizations of that same labelled value.  This repairs the label blindness
of the naive finite Weil/theta envelope on the algebraic-exponential slice.

The exact candidate is `KummerBiextensionLabelPacket`, with a mandatory
branch/Tate ledger.  It does not close OM-4: product formulas control only
the real part of logarithms, the literal motive has a rank obstruction to
self-polarization for `s>1`, and a biextension plus the linear 1-period
theorem does not detect arbitrary polynomial relations.  The next typed
target is `LabelledKummerCommonRoyBridge`; its actual CommonRoy return,
positive Gram, once-paid radical-field costs and positive theta/Dwork net
gain remain OPEN.

The q=2 rank audit makes the finite attachment criterion exact.  The
CommonRoy active map modulo two has rank ten and kernel
`<e0+e9,e1+e10>`.  It is a faithful Kummer square-class packet exactly when
the twelve actual label classes have this same kernel.  A fixed ten-mode
packet is therefore impossible for inputs whose square-class span has rank
below ten.  The bridge must either emit a restricted rank-ten label packet,
factor the ten modes through the actual lower-rank Kummer quotient with every
complement cost paid, or make the active window rank-adaptive.  The latter
two repairs remain open.

The q=2 finite components are now assembled into one checked
`FiniteCommonRoyHypsAltLite`, rather than merely cross-referenced.  The same
HNF row map `R`, metric `M`, endpoint path, source lowering, descended
lowering, PeriodFinite Walsh window and 1024-character completion satisfy the
Gram, kernel, exchange and denominator identities on one source lattice.
This closes the finite common-witness core.  The remaining global content is
exactly: `L1` labelled Kummer/logarithm return, `L2` same-object adelic height,
`L3` dependency-ordered uniform selection, and `L4` positive multiplicity
after every cost.  None is closed by the finite assembly.

Part VII identifies the prerequisites for `L3`.  A
`CommonRoyResidualWindow` must union every exceptional centre before choosing
one interval, while a `CommonRoyFiniteLabelSeries` must keep persistent labels,
exact good-index image, nonnegative projector weights and same-index counts.
Only after both suppliers expose their dependency cutoffs may one intersect
thresholds and select a bundle.  The finite Walsh table supplies persistent
labels and exact orthogonality, but not an analytic/adelic label realization,
bad-part theorem or residual-window owner; therefore `L3` remains open.

## 13. Adaptive Kummer rank and metric boundary

An arbitrary square-class map `kappa:F_2^10 -> V_K` of rank `r_K` always has
an adapted coefficient basis which lifts to `GL_10(Z)`.  This costs no Smith
index and preserves the coupled quadratic form after congruence.  It is not,
however, an adaptation of the existing Walsh eigenspaces: fixed character
lines split exactly when precisely `r_K` original labels are nonzero and
independent.  Strict mod-two metric separation is equivalent to
`rank(kappa|_(ker kappa)^perp)=r_K`; two explicit rank-one maps for the actual
metric give opposite answers.  Therefore rank alone cannot define a universal
adaptive CommonRoy window.

The present positive orthogonal projection has a second exact obstruction.
For `L_0=ker_Z(G^T H)`, the gluing quotient of `im G direct_sum L_0` in
`Z^34` is cyclic of order `2288515494`.  Its generator is not preserved by
the source lowering.  Hence no integral `D` can simultaneously satisfy
`D G=G T` and `D P=P D` for the current metric and projection.  The odd cost
cannot be removed by changing only the complement action.  A changed metric,
controlled overlattice/isogeny, typed homotopy or new comparison object remains
possible, but each must return to the original labelled consumer and pay its
actual denominator.

## 14. Finitely generated field height supplier

For `K=Q(exp(t_1),...,exp(t_n))`, a chosen arithmetic model and polarization
give measured places, a product formula and Moriwaki/BPS heights for every
character value `gamma_m`.  Good Masser--Corvaja specialization can preserve
the complete multiplicative relation lattice of the selected unit group in a
single specialization.  This closes a useful algebraic `L1` and denominator
owner, not the required analytic `L2` field.

The separation is logically sharp: replacing `t_i` by
`t_i+2*pi*i*k_i` leaves `K`, the torus point, all divisors, Kummer extensions
and heights unchanged while changing branch-sensitive linear forms.  Thus no
invariant of `(K,P)` alone can recover the chosen logarithm lift.  A branch
ledger and a local-to-global theorem at the distinguished complex embedding
are mandatory.  `L1` is partially supplied; `L2`, the branch-aware return and
Gate I remain open.

## 15. A2 precision-four coefficient closure and successor boundary

The 119-state precision-four system is not closed, but its minimal
coefficient-closed extension over `F_2[q]/(q^5)` has exactly 133 states.  The
fourteen new states are forced by nonzero degree-four coefficients and create
no second frontier.  Exact preperiod enumeration for `r=7,...,13`, three
identical post-anchor cycles in every residue, and a symbolic cohort-age
reduction prove all-order coefficient closure.  Assignment-support closure
remains false: its external gap-four assignments have zero bottom constant
term and hence zero coefficient modulo `q^5`.

This proves the transition clause of coefficient-aware
`ExpandedBoundaryClosure(4)`, not binary strictness.  The correct four residue
operators are `133 x 133` matrices over `F_2[q]/(q^5)`; their 665-dimensional
binary lifts have ranks `22,48,46,35`, so they are highly singular and cannot
be reinterpreted as a hidden SISO PBH system.

The precision-five successor has now been constructed: 133-dimensional
anchor vectors, genuine 133-state output functionals, and the exact all-order
return identity.  The former 84-state output first fails at `r=8/H_12` in
degree four.  Residues 0, 1 and 3 remain nonzero, but residue 2 satisfies
`T_2x=qx`, starts at output `q^4`, and its first returned `H_22` is already
zero modulo `q^5`.  Thus fixed precision-five all-order nonvanishing is
refuted.  The next A2 field is precision at least six or a renormalized
unbounded valuation recurrence, followed by the integral/2-adic saturation
needed for `TwoPrimaryPrimitiveContent`; the separate trimmed `3n`-state PBH
problem remains open.

## 16. Descended lowering is not a multilevel amplifier

The finite descended operator has `rank(S)=2`, nonzero Smith factors `(2,4)`
and exact one-step two-adic content three on its saturated image.  But
`S^2=0`: its image already lies in its kernel.  Thus repeating `S` gives at
most one nonzero stage, and the factors `(2,4)` cannot be interpreted as a
full-rank or linearly accumulating theta multiplicity gain.  Every polynomial
in `S` is `a I+b S`; when `a=0` it is square-zero, while `det(a I+b S)=a^10`
shows that any full-rank divisibility for `a!=0` is an inserted scalar rather
than lowering gain.  `S R=R T` remains a valid exchange identity, but current
`S` cannot supply `L4`.  The source operator does not rescue the construction:
`rank(T)=4`, `rank(T^2)=1`, `T^3=0`, with Smith types `(1,2,2,4)` and
`(4)`.  Thus the whole fixed finite record has bounded chain length.  A new
graded or multi-object nonzero chain whose window grows with scale is required.

## 17. Branch-framed mixed Hodge candidate

Deligne's integral Hodge realization
`T_Z(M)=Lie(G) x_G X` retains the full torsor of logarithm lifts.  It does not
select the input lift.  Adding a lattice splitting `s_t` yields an honest
branch-framed object and mixed Hodge metrics can then assign it a positive
Hermitian norm.  This improves the interface: the branch need not be discarded,
but it is an explicit noncanonical field transformed by integral monodromy.

The Hodge attachment is downstream of an earlier CommonRoy construction.  The
old `Q_N^dp` notation is invalid here: `D_A`, the relation map `E_(p,N)` and
the returned rank-one `C_N^cert` have different types.  The complete
principal-Borel target is impossible by the pole-leading inaccessible
generator; it is not an open supplier.  The literal actual-image integral
first arrow, its free presentation, the induced Rees `z`-saturation and
finite-cutoff multilevel-lowering termination are proved.  Globally, the
earliest missing package is controlled actual-image multilevel source
enlargement, carried out simultaneously for `M_N=[c_N;B_N]` and `B_N`, with a
lowering-stable integral SKI, cancellation of common finite Smith and
Archimedean determinant bulk, and
`log|a_N D_N|+returned_chart_height=o(N^u)`.  Only afterward can one seek
`j_N:C_N^cert -> H_N(M(P),s_t)` and a functional satisfying the literal return
square.  The corrected downstream target is
`BranchFramedReturnedCertificate`; it must put finite `L1`, branch-sensitive
archimedean `L2` and the returned evaluation on that same certificate.

## 18. Overlattice and complement-metric repair boundary

The least lattice making the canonical lowering integral has quotient
`(Z/q)^2`, `q=381419249`, and index `q^2`.  Making both the positive projection
and lowering integral requires quotient `Z/q + Z/q + Z/(6q)`, index `6q^3`,
return exponent `6q`, and a further metric denominator `6q^2`.  This is an
exact isogeny ledger, not a cancellation of the odd cost.

Primitivity of `G` also gives an integral left inverse and hence integral
commuting maps `Q=GL`, `D_int=GTL` with index and denominator one.  Fixed-`H`
positivity forces the orthogonal projection, so this `Q` is not positive for
the old metric.  Changing the complement metric makes it positive while
preserving `(G,T,A)`, but it changes the current full common-witness field:
the path/character cross block acquires rank ten, the bottom block ceases to be
`M`, and the determinant changes from `1900` to `2288515494`.  Thus it is a
new reduced-consumer candidate, not a closure of the existing PeriodFinite
record.  Rebuilding tests, counts and analytic height for that metric remains
open.

## 19. Gram is not evaluation separation

A positive branch-framed Hodge Gram does not bound the actual period value.
Even with `J=I`, a unit certificate vector and a unit functional, the functional
value can be any `delta>0`; in dimension greater than one every scalar
functional has a kernel.  Thus a full Roy-lattice scalar frame is impossible,
and the deprecated `Q_N^dp` notation must not hide this type mismatch.

The corrected endpoint is the actual rank-one `C_N^cert`, not the full Roy
coefficient lattice.  The strengthened open interface is
`BranchFramedCommonRoySeparation`: it must supply an integral map on that
certificate line, an exact identity between its framed period functional and
the CommonRoy evaluation, finite and archimedean norms on the same certificate,
and a normalized period/evaluation-angle lower bound.  Metric positivity alone,
Ax--Schanuel and definability do not supply this separation field.

## 20. T4 all-window exact split-kernel block

For the actual labelled conormal/four-face endpoint in every production
window `q>=0`, the same fixed six-label vector `z_q` satisfies
`M_q z_q=3E_q`.  The constant row is `c_q=3u_q` with `u_q(z_q)=1`, so

```text
S_q=Z z_q direct-sum ker(u_q),
a_q=3, lambda_q=0, D_q=Dopt_q=1.
```

The inclusion-natural projection `P_q=I-z_qu_q` has a fixed 40-entry
correction and maximum coefficient nine.  In its bounded unimodular basis,
the adjacent pair is literally

```text
B_q=[0|B_q'],             M_q=diag(3,B_q').
```

Thus every finite lowering/enlargement already defined on `B_q'` is common
verbatim, the finite determinant-line ratio is three, and the standard
block-orthogonal volume ratio is three.  This closes pointwise simultaneous
algebraic SKI/common bulk for this T4 conormal-totalized family.  It does not
identify that source with the AFREC exterior-chart source, prove invariance
under the separately declared Roy lowering algebra, or transport an unknown
weighted T2 Gram.  Those same-object fields and the general subcritical Roy
return remain open.

## 21. Selected-Roy/AFREC to T4 bridge boundary

The apparent direct bridge from the existing AFREC `53 -> 22` chart packet
to T4 is impossible.  The AFREC object is already a four-fold Pluecker chart
map; after selecting `p_N` it gives only a `1 x 53` chart-value functional.
It is not the coefficient-functorial contraction
`M_N(p_N):S_N^Roy -> L_N^sat`.  Moreover every labelled row deletion of the
small chart map preserves rank 18, whereas T4 has a labelled adjacent
constant-line rank jump `70 -> 69` already at `q=0`.

The required order is therefore: emit the integral normal form `rho_N` and
tensor `T_N`; contract with the same selected `p_N`; split the labelled
constant row and construct its primitive return; only then exteriorize.  A
T4 comparison additionally needs pre-exterior maps `alpha_N,beta_N`, lowering
intertwining, saturated-H0 unit Smith data, and a based complement/exterior
volume when ranks differ.  These fields remain open for arbitrary primes.

## 22. T2/T4 weighted pullback boundary

The finite raw coefficient T2 packet does admit an exact all-window pullback
to T4.  In the integral SKI basis, however, its Gram has a fixed 23-entry
constant/bulk cross row (maximum absolute coefficient 594).  The unique
metric-orthogonal representative with `u(v)=1` has denominator two but
`Bv!=0`, so no weighted block-orthogonal SKI preserves the actual boundary
map.  Paying that denominator does not repair the incompatibility.

There is also a strict dimension obstruction: the T4 source has rank
`372q+420`, while one seven-layer Gram and the finite CommonRoy Gram have
ranks at most 45 and 34.  A direct pullback cannot be positive definite.
The minimal missing object is a `WeightedSKIAssembly`: a growing fibre
assembly, a positive form on its invisible kernel, based source/target
intertwiners, and an explicit SKI cross block.  Standard orthogonal volume
cancellation remains valid only for its stated metric and cannot substitute
for this weighted field.

## 23. Linear-prime filtered triangular lowering

The old requirement of a tangent-lowering-invariant returned complement is
impossible, even after arbitrary localization.  For every nonzero pure
constant collar vector `e`, there is a unit predecessor `x` with `Lx=e`.
Equivalently the returned rank-one module has a nonzero intrinsic connecting
class `[e] in K/K_0`, so no equivariant lift can split it.

The correct replacement is an integral two-step filtered triangular SKI.
The pure-constant collar is filtration degree zero, the associated-graded
positive-coefficient bulk intertwines exactly, and the only leakage arrows
have coefficients `1` and `m beta+alpha`.  In the localized rank-one chart
their one-time denominator `D_tri` divides the same pure constant `c_e`, so
`log D_tri=o(N^u)`.  Typed totalization with all Spencer/four-face companions
and an evaluation-compatible weighted contraction remain open.

## 24. Growing weighted assembly type boundary

An abstract growing multi-fibre positive Gram can be assembled once a linear
observation and a positive transverse complement are supplied.  The current
raw coefficient source cannot supply that observation to the seven-layer
Pluecker state: `(x,y)->x wedge y` is quadratic, and its positive energy
scales quartically.  No number of 45-dimensional fibre copies turns it into
a fixed quadratic Gram on the raw linear source.

The missing object is therefore a `LinearizedExteriorWeightedSKIAssembly`,
not more local fibres: a based linearized exterior resolution, injective
source map, growing fibre observation, positive kernel complement, endpoint
`S/T` maps and an explicit SKI cross-loss bound.  At `q=2` the true raw
cross loss is `19097/51414`, so the standard block-orthogonal metric cannot
replace the weighted one.

## 25. Raw weighted terminal bound

For the exact raw coefficient identity metric and its conormal pullback, the
terminal energy is nevertheless uniformly controlled in every window.  The
fixed six-label vector has raw norm squared 22 and maps to `E_q`; after the
factor-three pullback it has energy 198 and maps to `3E_q`.  The constant raw
row has squared norm two, so Cauchy--Schwarz gives the matching uniform lower
bound `9/2`.  Hence

```text
9/2 <= min{x^T G_q x : a1_q x=3E_q} <= 198
```

for every `q>=0`.  This proves `O(1)` reciprocal height for the raw metric
while retaining all cross terms.  It does not identify that metric with the
seven-layer falling/Birkhoff or CommonRoy metric.

## 26. A2 precision-six residue-two orbit

At cutoff five the unrestricted 133-state closure is false: five external
states create 38 gap-five entries.  On the actual residue-two determinant
orbit all five external states have zero constant coefficient, so their
contribution vanishes modulo `q^6`.  This yields the all-return identity

```text
x_(14+4j)^(6)=q^j x_14^(6) mod q^6,       j>=0.
```

In particular the normalized `q^5` coefficient of `H_22` is nonzero.  Fixed
precision six then loses `H_26`, exactly as the valuation-drift no-go
predicts.  Dividing out the common `q^j` does not make the state stationary:
the first two renormalized lifts already differ in residual degree five.
The next object is therefore a variable-precision leading-form recurrence
with a growing external-state window, not precision seven alone.

## 27. Integral divided-square Pluecker linearization

The Pluecker type error has a canonical denominator-free algebraic repair.
For integral maps `A,B:F->V`, the quadratic map
`c -> A(c) wedge B(c)` factors linearly through the based divided square
`Gamma^2 F`: diagonal generators map to `Ae_i wedge Be_i`, and off-diagonal
generators map to `Ae_i wedge Be_j+Ae_j wedge Be_i`.  No division by two is
needed.  The quartic raw energy becomes an ordinary quadratic Gram on
`Gamma^2 F`.

This supplies the universal linearization mechanism, but not the actual T2
vector-state maps, a T4-to-`Gamma^2` comparison, or the positive transverse
complement.  Those same-object and quantitative fields remain the live
weighted assembly target.

## 28. Raw-to-actual terminal spectral transfer

The all-window raw bound cannot be substituted directly for the actual
seven-layer/analytic metric.  It does, however, transfer exactly across a
same-object commuting square.  If `D_act T=U D_raw`, `e_act=Ue_raw`, and the
transported source metrics are spectrally comparable by `kappa_N`, then

```text
9/(2 kappa_N) <= mu_act,N <= 198 kappa_N.
```

Hence `log kappa_N=o(N^u)` simultaneously supplies the terminal quotient
norm and reciprocal transversality required by `WeightedTerminalEstimate`.
The remaining provider is now the based integral comparison preserving the
constant, evaluation, saturated relations and returned faces, with any
finite cokernel charged once.  Rank or Smith coincidence alone is not such a
comparison.

## 29. Actual finite post-frame divided-square packet

For the exact actual `B=5` odd and `B=6` even-recovered packets, clearing the
two post-defect frame columns produces integral maps on `F=Mat_2(Z)` whose
wedge is `(ad-bc)(n_0 wedge n_1)`.  The divided-square map has rank one and a
fixed primitive rank-nine kernel splitting.  An integral transverse
observation gives, in one unimodular basis,

```text
diag(||n_0 wedge n_1||^2,I_9),
```

so the finite packet has a positive denominator-free Gram.  This is a real
frame-change construction, not a map from the full raw or T4 source.  Its
all-parameter extension is blocked by the still-open central survival
`D_B tau_B!=0` and by the missing source comparison.

## 30. Weyl--Spencer correction to filtered totalization

The old four-face plus weighted `R/S/C` totalization is impossible as stated.
On multiplier degree at most `H`, tangent lowering obeys
`[L,M_X]=1-(H+1)P_H`; the upper face accounts for the projector but not the
identity curvature on every strict interior layer.  Moreover the old cell at
jet layer `k` is `k+1` times the primitive tangent Leibniz cell, with exact
comparison exponent `lcm(1,...,K+1)`.

Adding the unweighted primitive cell `R^0-S^0-C^0=0` on every live label
absorbs both filtered leakage arrows integrally and has logarithmic structural
height.  The existing cellular multiplier edge is nevertheless not an
augmented endpoint boundary because its evaluation can be nonzero.  The live
missing fields are an endpoint-compatible face-to-Weyl comparison and a
same-object contraction/Gram bound.

## 31. Stochastic discovery with deterministic certificates

Random analysis is admissible only before the final certificate boundary.
For exact rational observation rows `b_i` already defined on one actual
source, a sphere-net/Hoeffding argument proves that finitely many sampled rows
give a near-isometric Gram once the leverage and sample-size bounds hold.
The sample is then frozen as an integer frequency vector and both Gram
inequalities are verified exactly over `Q`; probability disappears and the
new averaging height is only `log m`.

This can sparsify or complete a positive observation family after the
actual/T4-to-`Gamma^2` map exists.  It cannot manufacture that map, a
primitive constant, or Smith content.  For A2 the Feynman--Kac path expansion
is exact, but positive real path mass does not control parity in `F_2`.  The
usable deterministic target is `OddMinimalPathProvider`: one canonical
minimal path, a fixed-point-free cost-preserving involution on all other
minimal paths, exclusion of lower paths, and an all-return translation rule.

## 32. Multilevel theta as simulated multiplicity

The precise transferable mechanism is now separated from ordinary zero order
and representation multiplicity.  Put independent alternating conditions on
distinct saturated associated-graded quotients.  A filtration-adapted block
triangular return makes their determinant valuations additive, while a based
return preserving the primitive constant line keeps one certificate `a_N`,
not `a_N^m`.

If `a_N|D_fin(N)` and an exact cumulative prefix/determinant identity gives

```text
v_p(c_(p,N) a_N) >= G_(p,N),
```

then

```text
sum_p max(G_(p,N)-v_p(c_(p,N)),0) log p
  <= log a_N <= log D_fin(N).
```

Strictly exceeding the right side is a direct contradiction.  At one prime,
separate scalar layer inequalities cannot be summed; they yield only a
maximum until a filtered determinant or prefix identity proves the cumulative
estimate.  The finite model has layer valuations `(3,3,3)`, global valuation
`9`, and no entry valuation above `3`, demonstrating a genuine bypass of a
single-jet ceiling.  Actual Schanuel use still needs the theta/Dwork kernel,
all-window independent quotients, prefix nonvanishing, same-`a_N` return and
the weighted CommonRoy consumer.

## 33. Primitive Weyl cells are coherence, not multiplicity

The primitive unweighted tangent Leibniz cells do not themselves instantiate
the simulated-multiplicity theorem.  In the formal label complex their
associated-graded blocks are independent and every prefix is injective, but
all Smith diagonal factors are units, so every finite-place determinant gain
is zero.  After mapping to the evaluation-compatible Roy endpoint, each
complete Leibniz packet is zero and the active prefix rank is zero.

Keeping an individual `R`, `S` or `C` role can give a nonzero evaluated vector,
but then it is not a complete boundary and has no same-`a_N` chain return.
The valid conclusion is narrower: primitive Weyl cells are integral
coherence carriers for a future nonunit theta/Dwork operator.  That operator
must separately supply active quotient blocks, positive valuation, prefix
nonvanishing and an endpoint-compatible return.

## 34. T4 has a graded packet but scalar evaluation collapses it

The actual all-window T4 endpoint contains primitive directions `z_s` with
disjoint supports and

```text
M_q z_s=3E_s,             0<=s<=q.
```

Thus every rank-`r` prefix is exactly `3I_r`, has Smith list `(3,...,3)` and
three-adic determinant valuation `r`.  The distinguished constant certificate
nevertheless remains `a_q=3`.  This is a genuine growing associated-graded
packet before evaluation.

The current scalar evaluation satisfies `lambda(E_s)=3^s` and contracts the
packet to `[3,3^2,...,3^(q+1)]`, whose only Smith factor is `3`.  All exterior
powers of degree at least two vanish.  Hence source preprocessing, including
random combinations, cannot return the cumulative determinant through this
one evaluation.  A future provider needs a same-object higher-rank alternating
consumer or multiple legal Roy evaluations with a controlled return.

## 35. A2 first-Bockstein leading form

Variable precision admits a much smaller candidate than the moving 133-state
window.  For `n=4d+2`, `4<=d<=20`, the tropically normalized constant matrix
has corank `d`, and the first Bockstein from its kernel to cokernel is the
`d x d` anti-identity in explicit bases.  The first-Bockstein lemma therefore
proves exactly on the scanned range

```text
ord_q H_(4d+2)=d,             [q^d]H_(4d+2)=1.
```

This finite scan has now been promoted to every `d>=4`.  A finite block-state
induction proves the closed period-four dual feasible and optimal, gives
kernel and left-null dimension `d`, proves the displayed bases complete, and
checks the first Bockstein is always the anti-identity.  Hence the `rho=2`
binary leading coefficient is one for every return.  The full renormalized
vectors are still not stationary; their first residual differences occur in
degrees `5,14,14,18`.  The rational initial order is now proved for every
`n>=7`.  The binary leading forms are now also proved in all four residue
classes, including a fixed two-dimensional first Bockstein in residue three.
Thus `BinaryDoubleHasseStrictness` holds at `n=3,4` and every `n>=6`; the
genuinely singular first page at `n=5` is closed on its second Smith page.
Consequently `TwoPrimaryPrimitiveContent` is proved for every `n>=3`.

## 36. Multinode Vandermonde restores rank but not the return

Stacking distinct integer coefficient-evaluation nodes sends the actual T4
graded packet to `3V`, where `V_(i,s)=tau_i^s`, so every finite prefix has
determinant `3^r product_(i<j)(tau_j-tau_i)`.  The scalar rank obstruction is
therefore not an obstruction to finite multinode linear algebra.

The exact return is `adj(V)(3V)=3 det(V)I`.  Dividing back to the coefficient
endpoint pays precisely the Vandermonde valuation; retaining it creates a new
rank-`r` resultant certificate rather than the original `a_q=3`.  No current
map preserves both rank and the rank-one CommonRoy integer.  Growing nodes
also lack arbitrary-relation descent into one Waldschmidt box.  For geometric
nodes at full Roy scale, determinant and row-height exponents are `99/50` and
`93/50`, both above `u=27/20`; the raw thin-family acceptance condition is
only `rho<3/20`, with no net gain theorem.

## 37. Existing higher-rank consumer inventory

No current CommonRoy/AFREC/T2/T4 map accepts the literal growing `E_s` packet
with its exterior rank intact.  Scalar evaluation and `Cone(3)` have rank
one; the actual T2 exterior orbit is a determinant line returning one scalar;
the AFREC `53 -> 22` chart has the wrong labels and fixed rank eighteen; and
uncontracted conormal coordinates are not Roy-small arithmetic functionals.

The minimal new object is `GradedAlternatingRoyConsumer`: it must own the
actual endpoint key, growing analytic evaluation rows, a nonzero integer
alternating certificate, Smith/resultant return, the same weighted T2 Gram,
all relation-descent and height costs, and a strictly positive net inequality.
Multinode evaluation is the only emitted construction passing its first type
test, but it fails the return and budget fields above.

## 38. RH prefix return versus interpolation

The exact RH mechanism does not invert the matrix producing divisibility.  Its
readable local chain supplies integral prefix identities

```text
Z_(v,b) K^[b] = p^P_v(b) K^[b] y_v,
```

where the output correspondence and input action preserve their integral
lattices; only the explicit exchange price `P_v(b)` is subtracted.  Prefix
induction chooses `max(B-P,A)` separately by place and layer and prepays the
positive enhancement shortfall once.

The short proof then keeps a high-rank chain Gram positive and factors its
determinant into the product of the one-lift Gram determinants times a
separately bounded transition scalar.  The real quadratic exchange cost is
retained; it is not the inverse determinant of the gain map and therefore
does not algebraically erase every layer gain.  The precise Schanuel-side
target is `T4IntegralPrefixReturnProvider`: integral prefix correspondences on
the literal `3I_r` packet plus a high-rank T2/`Gamma^2` weighted consumer.

RH also uses unramified trace-dual and Teichmuller coordinates: many local
directions can have pairwise unit differences, so their local Vandermonde has
zero `p`-valuation.  This supplies capacity, not the return; the Hecke prefix
identity still performs the cumulative transport.  For T4, an unramified
`3`-adic residue field of size at least `r` is a legitimate new branch, but it
must globalize the coefficient field, all conjugate heights, trace/norm,
relation descent and weighted Gram before receiving any credit.

## 39. Newton divided powers do not remove the resultant

On consecutive nodes the integral falling-factorial change is unimodular,
but evaluation becomes `Pascal*diag(s!)`.  The unitriangular binomial basis
divides the production direction by `s!` and lives in an over-lattice of
top-exterior index

```text
H_r=product_(s=0)^(r-1) s!=det V_(0,...,r-1).
```

The minimal common coordinate denominator is only `(r-1)!`, but the rank-`r`
determinant consumer must pay the full index `H_r`.  Existing Roy divided
powers act on coefficient degree `a`, and Hasse divided powers act on relation
jets; neither owns the production/Rees label `s`.  Newton coordinates thus
move the Vandermonde cost into a new lattice isogeny and leave `a_q=3` and the
high-rank consumer gap unchanged.

## 40. Rational A2 initial order is exact for every n

For every `n>=7`, a closed rational tropical dual has objective
`mu_n-(n-5)`, its normalized constant layer has nullity exactly `n-5`, and
explicit complete kernel/cokernel bases give a first Bockstein determinant
`+/-81`.  Symbolic boundary elimination is independent of `n` up to a
four-step sparse chain, so

```text
ord_q^Q H_n=mu_n=n(n-1)(n-2)/2+n+7.
```

Combining this with the all-`d` binary anti-identity theorem proves
`ord_q^Q H_(18+4j)=ord_q^F2(H_(18+4j) mod 2)=mu_(18+4j)` for every `j>=0`.
The remaining residues have constant-layer nullities `0,0,2`; the residue-
three first Bockstein is the `2 x 2` anti-identity.  Together with exact
small-order checks this proves rational/binary equality for every `n>=7`,
`BinaryDoubleHasseStrictness` at every nonsingular order, and
`TwoPrimaryPrimitiveContent` for every `n>=3`.

## 41. Unramified unit nodes remove the local Vandermonde loss

In the unramified degree-`f` extension of `Q_3`, any `r<=3^f` integral nodes
with distinct residues have unit pairwise differences.  The literal T4 packet
therefore has `v_3(det(3V_tau))=r`, with minimum
`f=ceil(log_3 r)`.  Lifting a degree-`f` irreducible over `F_3` globalizes
this in a degree-`f` number field where 3 is inert and unramified, with
`log|D_K|=O(f log f)`, node height `O(f)`, and
`log|Norm Delta|=O(f^2 r^2)`.

This proves local capacity and algebraic base change, not the return.
Restriction of scalars produces the new norm-resultant
`3^(fr) Norm(Delta)`, while the declared rational constant remains `a_q=3`.
The optimistic selected-packet ledger allows `2rho<u` and includes
`rho=33/50`; paying every full-window row separately instead requires
`t0+rho<u`, hence `rho<3/20`.  All-conjugate Roy smallness, the actual
weighted T2/`Gamma^2` complement, and a typed rational endpoint remain open.

## 42. The UUN Gram is real, but its Roy anchor is absent

Restriction of scalars gives the selected UUN packet the exact positive Gram
`Res(V)^T Res(V)` with determinant `Norm(Delta)^2`.  Primitivity of the
disjoint translated packet vectors extends it integrally to the full literal
T4 source.  This validates the conditional `2rho<u` selected-Gram cost, but
does not identify the form with the prescribed T2/Birkhoff metric.

Smallness at `lambda_3` does not imply smallness at the UUN nodes or their
conjugates: in the inert unramified field `Q(i)`, the nodes `0,1,-1,i` are
residue-separated while `F(U)=U-3` vanishes at 3 and has modulus `sqrt(10)`
at both conjugates.  The finite `Gamma^2(Mat_2)` provider also has analytic
image rank one.  Direct-summing one fibre per grade is abstractly positive,
but no actual map supplies those separate two-planes or their T2 assembly.

## 43. Same-node production-Hasse exchange removes Vandermonde algebra

At node three, divided production-degree rows give

```text
C_r[k,s]=binom(s,k)3^(s-k),
C_r(3)^(-1)=C_r(-3),
det(C_r)=1,       SNF(3C_r)=(3,...,3).
```

The full raw production matrix obeys the exact mixed exchange

```text
D_h Phi_q=sum_(i=0)^h J_(h-i) Phi_q A_i M_m^(h-i).
```

Pure production lowering fails; the ordinary-jet raising terms are essential.
This closes the selected/raw prefix-exchange algebra and yields a new
top-exterior certificate `3^r`, not the old rank-one `a_q=3`.  Because the
right side is a sum of mixed branches, it is not yet the RH-type single
composable scalar prefix identity with one exchange price.

The analytic rows are Hasse jets in the production/Rees variable, not yet the
declared Roy orbit jets or relation jets.  Arbitrary-relation non-tangent
totalization, literal T4 attachment of the proved `r` raw/coefficient-jet
Roy-small columns, a growing actual `Gamma^2`
assembly, and the high-rank weighted product formula remain open.

## 44. Production-Hasse rows fail the current analytic attachment

The production/Rees variable lowered by `partial_U^[k]` is not the
Waldschmidt disc variable in `P_N(z,exp z)` and is not the Roy orbit
derivation.  On the coefficient--Toeplitz target, the positive production-
Hasse row is supported on `(t,0,0)`, whereas the declared ordinary-jet row is
supported on `(t,0,k)`; for `k>0` these supports are disjoint.  Contracting
with `Phi` also kills every positive Euler-order column.

There is a strict relation-side obstruction.  For `I=(V-U^2)` at `(3,9)`,
zero-order evaluation descends but `partial_U(V-U^2)=-6`.  Hence the positive
row does not kill the prolonged relation boundary.  The split four-face
complex retracts to its constant face, so tensoring with it preserves this
defect.  A valid repair must construct dual conormal/four-face cocycles and
expand them with subcritical coefficients into the original Roy orbit rows;
Cauchy's inequality alone is untyped here.

## 45. Saturated Gamma-square direct sums close the scalar attachment

The unsaturated `B=5,6` visible-line contents are prime to three with gcd
eight, but this is repairable.  Every entry of the corresponding map is
divisible by its content `g_B`; dividing by `g_B` gives an integral saturated
map with primitive visible image.  A Bezout row then restores both the
primitive constant and `lambda(E_s)=3^s`.  The direct sum has one fixed
controlled-isogeny exponent `lcm(g_5,g_6)`, independent of the number of
copies, and retains a positive transverse Gram.

What remains is same-object rank, not scalar normalization.  Keeping the
direct sum gives abstract growing rank, while folding it into the one actual
T2 object spans only `p_5,p_6`.  The central defect has rank 28 with layer
ranks `(4,9,9,13,5,4,1)`.  A 28-direction saturated rotation/return on the
actual endpoint is still missing.

## 46. Dual graph-conormal Hasse cocycles are explicit

For a hypersurface relation with divided-Hasse multiplication matrix `M_f`,
the bare row `e_k` has defect `e_k M_f`.  Adjoining the graph-conormal arrow
`d_f=[M_f;I]` gives the canonical all-order completion

```text
H_k=(e_k,-e_k M_f),             H_k d_f=0.
```

The rows are prefix-compatible and extend across the split four-face factor.
For `V-U^2` at `(3,9)`, the first obstruction is `-6e_0`, killed by
`H_1=(e_1,6e_0)`; all higher corrections have bounded width and norm.

This closes the abstract dual conormal equation, but the identity graph arrow
cannot be added to the actual endpoint while preserving its homology.  The
graph cokernel is the ambient jet lattice, not `coker(M_f)`; in the parabola
prefix it changes the old Smith factor `6` to graph factors `(1,1)`.  Thus the
old target `ActualEndpointGraphConormalArrow` is false.  The honest target is
`FirstInfinitesimalConormalReturn`: work on the new thickened endpoint with
conormal layer `I/I^2`, then return its Smith/exterior content, Roy-small
family and weighted Gram to the original endpoint without erasing the old
certificate.  Mixed exchange still supplies only the right input action
`(lambda_3 D_k)Phi=lambda_3 Phi A_k`.

## 47. Raw and coefficient-jet survival are proved; totalized survival is not

Keeping the entire affine fibre in Waldschmidt's box argument, rather than
only one difference, gives

```text
q >= L-O(U^2/Delta)
```

linearly independent integral auxiliary polynomials in one coefficient
lattice, each individually satisfying the same enlarged Roy smallness
inequalities.  For the current exponents this is
`N^(9/5)-O(N^(17/10+o(1)))`, so raw supply exceeds every proposed packet rank
`N^(rho+o(1))` with `rho<=33/50`.

The earlier abstract warning used only the sharp dimension bound

```text
dim Q(S_short) >= max(0,rank(Q)-codim(S_short))
```

and a coarse single-section rank `N^(6/5)`.  It does not describe the actual
complete coefficient-jet map.  At the single node `(m,n)=(0,1)`, its first
`B+1` invariant jets contain an operator-Vandermonde block with

```text
det J=[3^(B(B+1)/2) product_(j=1)^B j!]^(A+1),
denominator(J^(-1)) divides 3^B B!,
log||J^(-1)||=O(B log(A+B)).
```

Hence every independent raw short family remains independent in the genuine
coefficient-jet endpoint, with wedge loss exponent
`rho+t1<=63/50<u=27/20`.  The full raw scalar Roy node-by-jet matrix is an
extended-Chebyshev collocation matrix and is full-column-rank because
`s0+s1=97/50>t0+t1=9/5`.  Thus neither of these real maps can kill the whole
short space.

The later quotient/totalization map `q_T4` has not been emitted, and it can
still lose rank or integral content.  Moreover full analytic rank alone is
not a lower singular-value estimate in the actual weighted metric.
Monomial shifts of one polynomial are coefficient-independent but have
evaluation determinant `(product_i f(x_i)) Delta(x)` and confluent Wronskian
`f(x)^r product_(j<r)j!`; they repeat one arithmetic certificate rather than
providing `r` independent ones.  Bombieri--Vaaler's full-kernel-basis product
bound controls a primitive row-Pluecker quotient, not the actual post-endpoint
T2 weighted Gram.

The precise target is now `TotalizedRestrictedRoySurvival`: construct the
literal based `q_T4` on the displayed injective operator-Vandermonde image,
prove rank at least `r`, own its Smith/Pluecker content and weighted angle,
and emit an analytic minor and arithmetic return on the same object.  Raw
columns, coefficient-jet survival and raw analytic survival are proved;
totalized weighted attachment and the product-formula return remain open.

## 48. Theta jet rank can overcome the endpoint-survival codimension

The single curve-section endpoint has rank exponent `6/5`, below the raw
short-space exceptional codimension exponent `2u-1=17/10`.  This explains
why the single-level dimension argument fails.  If the actual completed
Hasse/conormal jet endpoint of depth `r=N^(rho+o(1))` satisfies

```text
rank Q_jet >= c min(L,r R_curve),
```

then its rank exponent is `min(9/5,6/5+rho)`.  It beats `17/10` exactly when
`rho>1/2`.  The available choice `rho=33/50` lies in the nonempty admissible
window `(1/2,33/50]`; its uncapped rank exponent is `93/50` and its capped
rank exponent is `9/5`, both leaving a strict survival margin.

This is the precise useful form of multilevel theta simulated multiplicity:
the lifted levels must contribute distinct associated-graded symbols.
Repeating the same endpoint has unchanged rank.  The graph-conormal cocycles
make the Hasse rows homologically legal but do not prove symbol independence.
For the explicit principal thickened production map
`Theta_H(P)=sum_(h<H) f^h(D^hP)(V,3) mod f^H`, the rank theorem is now proved:
`rank Theta_H=min(H,B+1)(A+1)`, with a forward halo
`A+(H-1)deg f`.  Thus `ActualThetaJetEndpointRank` is closed on this
principal model.  It remains open on the literal all-prime four-face endpoint,
as do intrinsic normal-Hasse return, Smith content, the rank-28 weighted Gram
and the product-formula return.

## 49. Principal infinitesimal rank growth is real, but return can kill it

For a principal nonzerodivisor `f`, the honest thickening has exact layers

```text
(f^k)/(f^(k+1)) = S/(f),              0<=k<h.
```

For a monic normal relation of degree `d`, the bidegree box
`0<=deg_X<=D0`, `0<=deg_Y<=D1` has image rank at least
`(D0+1)min(D1+1,hd)` in `S/(f^h)`.  If `hd>D1`, the box map is injective.
Thus at the current exponents the principal thickened endpoint has rank
exponent `t0+min(t1,rho)=9/5`, strictly above `17/10`.  This proves the
module-theoretic theta rank law in the principal model.

The projection `S/(f^h)->S/(f)` keeps only the base layer.  Every extra
theta direction lies in its relative conormal kernel, so all the newly forced
small vectors may die on return.  Thickened endpoint survival is therefore
not original endpoint survival.  The exact remaining theorem is
`HigherInfinitesimalConormalReturn`: identify the literal all-depth endpoint,
attach Roy-small inputs, and return the relative Smith/exterior class and
weighted Gram without discarding the nilpotent layers.  The earlier
`FirstInfinitesimalConormalReturn` is its depth-two base case.

## 50. Moving thickening gives an integral Hasse return in the principal model

A non-tangent production translation does not act on the static quotient
`S/(f^h)`.  For the parabola it does act between moving thickenings.  With
`f=V-U^2` and `tau_t(U)=U+t`, `tau_t(V)=V`, one has

```text
f_t=f-2Ut-t^2,
(S/(f^h)) tensor Z[t]/t^(m+1)
  = S[t]/(t^(m+1),f_t^h)
```

through an explicit integral isomorphism whose inverse is translation by
`-t`.  It is prefix-compatible and transports the full relation Smith data.
The first conormal velocity at `(3,9)` is `-6`, so the old obstruction is
retained as motion rather than erased by a graph cokernel.

This proves the principal algebraic part of a moving Hasse return.  The new
target `MovingInfinitesimalHasseReturn` must identify this object with the
literal T4 four-face totalization, identify the mixed actions `A_k`, attach
the independent Roy-small family, and transport the primitive exterior class
and actual rank-28 weighted metric.  Those clauses remain open.

## 51. A synchronized theta parameter tuple is valid but not canonical

The alternative tuple

```text
(t0,t1,s0,s1,u;rho)=(6/5,2/3,41/30,41/60,11/8;2/3)
```

satisfies all nine expanded Roy inequalities and both Waldschmidt power
conditions.  Its short-space codimension is `7/4`, its capped theta rank is
`28/15`, and the margin is `7/60`.  All currently proved parameterized
per-column, Hasse, selected-UUN and local T2 costs remain subcritical.

It is not adopted globally.  The smallest analytic margin is only `1/120`,
`rho=t1` requires an exact shared finite cutoff rather than an arbitrary
positive polylogarithmic halo, and existing checkers encode the old tuple.
Moreover the explicit invariant-jet thickening already proves principal rank
growth for the old tuple.  The new tuple is therefore a valid synchronized
backup, not a proof and not a canonical replacement.

## 52. The all-cutoff Pluecker span is rank 28, but a fixed-defect fold is impossible

For the actual post-frame primitive Pluecker lines at `B=5,...,32`, the
ambient span in `Lambda^2 Q^10` has exact rank `28`.  The seven layerwise
projection ranks are `(4,9,9,13,5,4,1)`.  These are literal finite
certificates reconstructed from the actual boundary maps.

They do not live in one fixed defect space.  The ambient 28-space meets each
of `K_5` and `K_6` in dimension `11`, and only the matching line lies in
each corresponding fixed defect.  Hence the fixed-defect identity fold is a
strict no-go.  A saturated abstract ambient lattice exists, but its arbitrary
rotations are not actual T2 transports.

The finite Pascal/difference transform packages the 28 values into a
candidate `MovingDefectJetReturn` without a new Vandermonde denominator.
Its first missing typed arrow is
`J_s:Z p_(5+s)^prim -> r_s(F_T2(B_*))` inside one fixed T2 chain.  Until
this and its metric return exist, ambient rank 28 is a parameter-jet clue,
not a same-object multiplicity theorem.

## 53. The adjacent-residual moving T2 replacement fails as typed

The formal rational adjacent-window assembly has a unit lower-triangular
independence witness and positive pulled-back Gram.  But `p_B` comes from
the whole T2 complex with cutoff `B`, whereas `r_s` is a window in one
fixed-cutoff complex.  Changing `B` changes the caps, defect position,
parity recovery and bottom map; existing arrows do not compare them.

The actual changing-mode compounds also have denominators on the standard
`Z^45` lattices.  Across growing cutoffs, the only proved saturation bound
is `O(q^2 log q)`; for `q<=N^(6/5)` its exponent is `12/5>u=27/20`.
Thus the moving-chain replacement is neither an actual rank-28 provider nor
subcritical.  The RH-style distinction is exact: independent values across
different objects are not simulated multiplicity until prefix-compatible
operators transport them inside one object with controlled integral height.

## 54. The current first-jet q_T4 endpoint has free rank exactly two

For every window `q>=0`, `SNF(Phi_q)=1^(4q+5),2`.  The evaluated
first-conormal row has content three, and the split four-face differential
removes eight of nine copies by unit pivots.  Hence

```text
H_0(Tot_q)=Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6.
```

Its rational free rank is two, so every proposed `q_T4` into this endpoint
has zero third exterior power.  Increasing Hasse order after evaluating on
the reduced relation also leaves fixed free rank.  The replacement must
retain the layers of `S/(f^H)` or a Rees object before evaluation.

## 55. Canonical cross-cutoff transport has a rank-two defect

At `B=5->7`, the canonical T2 connection has
`rank[M_5;M_7C_5]=4` and
`rank((M_7C_5)|ker M_5)=2`.  It therefore fails defect descent over
`Q`; lattice changes, denominator clearing and contractible padding cannot
repair it.  A minimal rank-two correction gives a rational defect-complex
comparison but is new persistent data, not the existing T2 transport.

The horizontal direct limit has rank four and exterior capacity six, so an
actual deformation/Rees complex is required to house the 28 directions.
The next target is `RankTwoDefectCorrectionRealization`.

## 56. A primitive moving Roy-Hasse flag exists in one thickened endpoint

After one fixed monic localization, put every prefix in one `S/(f^H)) and
set `W_a=direct_sum_(h<a)f^hR`.  Monic triangularity gives a unit leading
minor at every prefix: the flag is primitive and its conormal readout has
Smith content one.  Translation `U->U+t` transports the full flag
integrally and prefix-compatibly, with inverse `U->U-t`.

On this flag, `rank Theta_a=a(A+1)`; the embedding adds no Smith height.
The candidate `TotalizedMonicMovingRoyFlag` still needs actual `q_T4`
flag preservation, returned-face homology control, the T2 weighted exterior
and a nonzero arithmetic determinant.

## 57. Nonmonic principal content is subcritical on the selected packet

A unimodular integral coordinate change makes the normal leading
coefficient of any fixed nonzero two-variable principal relation a fixed
integer.  Normal reduction and depth-`H` layer readout have selected
rank-`r` exterior loss
`O_f(r(B+dH)log(A+B+H+2))`.  Its exponent is
`2rho=33/25<u=27/20`, with margin `3/100`.

Thus principal localization/content is not the live obstruction.  The
remaining target `PrincipalMovingWeightedReturn` must bind the controlled
flag to the depth-growing literal four-face endpoint and the actual T2
weighted/product-formula return.

## 58. The depth-growing tensor endpoint has capacity, but no production-induced attachment

For a monic principal relation put `Q_H=R[U]/(f^H)`.  Tensoring the literal
production complex with `Q_H`, and then with the existing split four-face
complex, gives at every fixed window

```text
H_0 = Q_H^2 direct-sum Q_H/2Q_H.
```

The two free factors are literal top target rows and have total free
`R`-rank `2dH`.  A complete monic Roy--Hasse prefix flag embeds primitively
in either factor with content one.  This proves fixed-window homological
capacity and corrects any reading of the two rows as only two scalar
directions after coefficient thickening.

It does not construct the actual attachment.  The production differential
has zero projection to both top rows, whereas the desired `Theta_H` map is
nonzero.  Moreover the old top row becomes active in the next production
window.  The earliest type gap is therefore
`MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION`: an actual chain/augmentation map,
not another rank estimate or an arbitrary free-cokernel section.

## 59. Moving-frame return closes two flag clauses; the static frame is obstructed

In the natural moving `f_t`-basis, translation, inverse translation and the
coefficient readouts commute as based prefix maps.  The returned coefficient
operator is exactly zero, the primitive constant is fixed, and the vector
Roy readout is preserved.  The co-moving scalar augmentation also commutes.
Thus the returned-face and primitive-constant clauses of
`TotalizedMonicMovingRoyFlag` are proved on the restricted principal moving
flag.

The corresponding static assertion is false.  At a relation point `x`, the
first returned operator satisfies

```text
N_x([f^h])=h f_U(x)[f^(h-1)].
```

For `f=U^2-V` at `(3,9)`, it sends `[f]` to `6[1]`.  The split four-face
retract preserves this nonzero constant projection.  Hence a literal
`q_T4` comparison must include the moving connection or a genuinely new
non-product face coupling; the current static split endpoint cannot supply
the cancellation.

## 60. A depth-growing T2 carrier must grow, and its positive metric is new data

The first canonical T2 cross-cutoff defect has correction rank two.  After
tensoring with `H` Hasse layers, both the correction and the defect violation
have exact rank `2H`.  A fixed scalar two-dimensional residual is therefore
impossible for `H>1`; the restricted bundle
`W_H^2=<1,f,...,f^(H-1)>^2` has exactly the required rank `2H` inside the
full rank-`2dH` object `Q_H^2`, but is not yet an actual T2 chain homotopy.

The block-diagonal line Gram on `H` copies is positive and telescopes, but it
is an external direct sum of `H` actual determinant-line chains.  Returning
to the single actual T2 top and bottom has rank at most one.  There is also a
strict intrinsic obstruction to a multiplication-compatible scalar metric:
for `H>=2`, `v=f^(H-1)` is nonzero in `Q_H` and `v^2=0`, so every pairing
`B_lambda(x,y)=lambda(xy)` has `B_lambda(v,v)=0`.  A positive coefficient
Gram must therefore be emitted as genuine transverse metric data.

The determinant-height cost of a uniform layerwise construction would be
`O(H log N)=o(N^(27/20))` at `rho=33/50`.  The live obstruction is the actual
growing object and its metric, not the asymptotic budget.  The next typed
target is `DepthGrowingActualExteriorResolution` together with the missing
raw-to-row augmentation and arithmetic return.

## 61. Hasse rank returns a controlled factorial multiple, not a primitive constant

The coefficient/operator--Vandermonde matrix is integrally equivalent to
`A+1` copies of the weighted moment matrix `3^j j^h`.  Its exact Smith form
is

```text
diag(3^j j! : 0<=j<H), repeated A+1 times.
```

Thus it has full rational rank but only `A+1` unit invariant factors.  For
the original constant coefficient, the least universal integral extraction
multiplier is exactly `(H-1)!`.  An explicit primitive extraction row has
logarithmic height `O(H log H)`.  On an exterior rank-`r` packet the cost is
`r log((H-1)!)`, whose current exponent `2rho=33/25` is still below
`u=27/20`.

This is a controlled isogeny, not the same primitive constant.  Full rank,
primitive input, primitive output polynomials and a nonzero resultant do not
force a unit ideal.  Explicit examples give `(q_0,q_1)=(V,3V+4)=(V,4)` and
a full-rank primitive depth-three input whose entire output has content two.

For an actual output tuple `q`, the authoritative invariant is the
elimination ideal

```text
delta(q) Z=(q_0,...,q_(H-1)) intersect Z.
```

A primitive return requires `delta(q)=1`; returning the pre-existing
CommonRoy integer `C_N` requires `delta(q)|C_N`.  Either claim also needs an
explicit subcritical Bezout/Sylvester--Smith or norm-adjugate row.  A nonzero
resultant or norm supplies only a multiple, while norm `+/-1` supplies a
unit.  `ConstantCertificateExtraction` and the literal `q_T4` constant
return therefore remain open beyond the controlled factorial isogeny.

## 62. A minimal fixed-window non-product coupling makes the theta attachment strict

At `q_*=2`, the naked production/Spencer product cannot satisfy
`T Phi_2=Phi_2 D_S`: on a saturated kernel basis, `Phi_2 D_S` has rank four
and nonzero Smith factors `(1,2,2,2)`.  This is the first equation-level
obstruction, before `Theta_H` is attached.

There is an exact minimal primitive strictification.  Adjoin five explicit
target coupling rows and one unit source collar.  The resulting boundary
`B:Z^19->Z^21` has Smith form `1^19` and cokernel exactly the two literal
top rows.  A unimodular minor gives an integral left inverse `L`.  With
`S=diag(D_S,0)` and `T=BSL`, one has `TB=BS`, while `T` kills the two top
rows.  After tensoring by `Q_H`, the map
`P -> e_top tensor Theta_H(P)` is therefore a strict horizontal attachment
on this new fixed-window endpoint.

Five target rows are minimal: `Phi_2 mod 2` has rank 13 on 18 source
columns, so four kernel-splitting rows leave one modular defect.  One source
collar is then minimal to leave exactly two free quotient channels.

This construction cannot be accumulated across production windows.  The
next six source-collar columns have universal integral combinations whose
boundaries are exactly the two old top rows, so each old class has
persistence length one.  The fixed-maximal-window construction is valid;
wedging moving top classes from different windows is not.

The remaining actual-object gap is now narrower: realize these `5+1` cells,
or a chain-equivalent minimal coupling, using genuine relation/conormal and
four-face labels, and identify `BSL` with the moving connection and the
weighted T2 consumer.  The current coupling is a proved finite sufficient
model, not yet the literal T4 label map.

## 63. Random analysis has a precise unit-ideal sieve target

Recent primary-source work supplies useful templates but no classical
Schanuel proof.  The most relevant stochastic route is an arithmetic
Ekedahl/Poonen sieve on actual Roy-short outputs.  In the full uniform
coefficient model, a fixed degree-`e` irreducible divides all `m` outputs
with probability `p^(-me)`, while there are about `p^e/e` such factors.
The local bad probability is therefore `O(p^(1-m))`.  The first summable
range is `m>=3`, where the common-root bad locus has codimension at least
two.

This does not yet apply to the Roy-short family.  The required theorem
`RoyShortUnitIdealSieve` must prove: local admissibility in the actual output
image at every prime; near-uniformity of the anisotropic short lattice
modulo squarefree moduli; small/medium-prime control; a large-prime
geometric-sieve tail uniform in growing degree, rank, skewness and lattice
index; and an effective Bezout row of height `o(N^(27/20))` on the same
moving object.  Primes dividing the operator--Vandermonde Smith factors are
the first local test, since the output image need not be full there.

The 2026 skew-box Ekedahl result for discriminant singular loci shows that
anisotropy can be handled after family-specific nondegeneracy is proved; it
is not a black-box theorem for the Roy lattice.  Likewise recent arithmetic
holonomy/adelic slope methods give the right once-paid finite/infinite-place
ownership architecture only after the actual T4/T2 object exists.

## 64. The full Hasse box passes the local sieve; the Roy-short fibre does not yet pass the rational stage

For a good prime, the operator matrix is invertible and a uniform full input
box gives uniform output polynomials.  The common-factor probability obeys

```text
beta_p <= sum_(d>=1) p^(-d(H-1))/d = O(p^(1-H)),
```

so the Euler tail converges for `H>=3`.  At every singular prime as well,
the full operator image is locally admissible: the single input `P=Z` in
the zeroth layer gives `(q_0,q_1,q_2,...)=(V,1,0,...)` over every residue
field.  Exact small counts confirm positive good density in the full image.

This does not transfer to the actual Roy-short affine fibre.  The rational
bad subspace `q_h(0)=0` for all `h`, which forces the common factor `V`, has
codimension at most `H` with exponent `rho=33/50`.  The proved short-space
codimension has exponent `2u-1=17/10`, so the entire short span may still
lie in this bad subspace.  Even full rational rank is insufficient: an
explicit index-`5^H` full-rank congruence lattice has every output bad
modulo five.

Thus the first new lemma is rational common-factor avoidance inside the
same short fibre, followed by squarefree-modulus equidistribution and a
uniform thin-family large-prime tail.  Fixed-scheme Ekedahl results do not
provide these as `A,H`, dimension and skewness grow.  The exact conditional
record is `RoySmallEkedahlEquidistribution`; current stochastic tools do not
prove `delta(q)=1`.

## 65. The all-window minimal coupling exists in Smith coordinates but has no actual label owner

The fixed-window `5+1` repair generalizes algebraically.  If
`U_q Phi_q V_q=diag(1^(r-1),2,0,0)` with `r=4q+6` and `n=6q+6`, append the
`2q` kernel-coordinate rows and the one Smith-2 row of `V_q^(-1)`.  These
exactly `2q+1` rows make the stacked map primitive injective.  One additional
source collar then leaves a free cokernel of rank two.  The lower bound is
sharp: the kernel requires `2q` rows and the mod-two rank defect requires
one more.

No declared actual T4 cell realizes these rows.  The split four-face
lower-left block is zero; the global-resolution block factors through
`Phi_q` and kills its kernel; and dual graph-conormal cells have total
degree `2->1`, not the required `1->0`.  The closest labelled B/R tail sees
the full kernel over `Q` but leaves Smith torsion `2^(q+1)` and its row span
does not contain the minimal repair.

The next actual datum is therefore a label-local non-product arrow
`Gamma_q:P_1(q) tensor F_0 -> E_0(q)` which detects the production kernel,
saturates the mod-two direction, extends to a square-zero complex, preserves
the two moving `Q_H` channels, and owns the same weighted T2/evaluation
rows.  `ActualT4MinimalCouplingRealization` remains unconstructed despite
the complete abstract Smith formula.

## 66. Unit ideal alone has a sharp supercritical Bezout-completion cost

For `m>=3` polynomials of degree at most `A`, coefficient height `H`, and
unit ideal in `Z[V]`, an explicit Sylvester/local-lifting/Smith construction
gives

```text
log(1+sum_i ||b_i||_1)=O(A(log H+log(mA))).
```

The factor `A` is sharp.  The tuple
`(V^A,HV-1,HV-1,...)` is a unit ideal, contains a monic member and a unit-
resultant pair, yet every Bezout row has norm at least
`1+H+...+H^(A-1)`.  More outputs or a balanced resultant tree do not remove
this worst-case cost.

With `A=N^(6/5+o(1))` and `log H=N^(eta+o(1))`, generic completion is
subcritical only for `eta<3/20`.  The current output-height exponent is one,
so the cost exponent is `11/5`, exceeding `u=27/20` by `17/20`.  Moreover
the explicit generic multiplier degree can exceed the returned endpoint
window.

The sieve target must therefore be strengthened to
`RoySmallUnitIdealWithShortCompletion`: select the unit-ideal tuple together
with a based Bezout row of subcritical norm and supported degree, on the same
moving flag and fixed CommonRoy class.  Proving `delta(q)=1` without this
short completion is insufficient.

## 67. A label-local primitive Gamma cone closes the algebraic coupling gap on a new endpoint

Allowing explicitly new mapping-cone cells yields an all-window local
construction.  For `q>=1`, take coordinate rows `(s,0,0),(s,1,2)` for
`s<q` and `(q,1,2)`; at `q=0` take `(0,1,2)`.  This gives exactly the sharp
`2q+1` rows, each of width zero and coefficient one.  The stacked matrix
`[Phi_q;Gamma_q]` is primitive injective, with a unit minor
`det=(-1)^q`.

Adding one collar with boundary the row `(q+1,1,1)` leaves cokernel exactly
`Z^2`, represented by the two top value rows.  The family has explicit
adjacent strict chain maps of width one and maximum coefficient two.  Tensor
totalization with the relation resolution and signed four-face complex is
square-zero by the standard signs.  The new incidence height is at most
`log 2`.

This closes `ActualT4MinimalCouplingRealization` at the algebraic level only
after declaring the new cone cells; it does not claim they were present in
the old split endpoint.  The remaining work is to attach the moving
Roy--Hasse analytic rows, the actual T2 weighted exterior and the constant
certificate to this same Gamma cone.  The previous old-library no-go remains
valid and explains why the new cells are necessary.

## 68. Origin filtration refutes the actual unit-ideal route

The actual Waldschmidt/Roy-small vectors satisfy the exact origin equations
`(D^h P)(0,1)=0` throughout the active Hasse range.  Modulo two, `3^j=1`, so

```text
q_h(0)=(D^h P)(0,3) = (D^h P)(0,1) = 0  (mod 2).
```

Consequently every actual output ideal is contained in the maximal ideal
`(2,V)`.  Thus `delta(q)=1` is impossible on this origin-filtered family;
the full-box local witness from Section 64 does not lie in the actual fibre.
Likewise `P=Z (mod M)` contradicts the first origin equation for every
`M>1`, and adding a correction from the origin kernel cannot change that
residue obstruction.  Hence the prescribed-residue, primorial and actual
unit-ideal sieve branches are closed negatively, rather than merely waiting
for equidistribution.

The nonprimitive extraction remains arithmetically affordable.  For exterior
rank `r`, the controlled return factor

```text
c_N=((H-1)!)^r,
v_l(c_N)=r sum_(a>=1) floor((H-1)/l^a),
log c_N=N^(2rho+o(1)) log N,
```

has exponent `2rho=33/25<u=27/20` in the active range.  This only licenses a
controlled isogeny.  A literal return still needs one fixed endpoint and
CommonRoy class, once-only charging at every finite place, kernel invisibility,
the archimedean bound and a nonzero consumer.

## 69. The factorial return has zero certified simulated-multiplicity gain

For one coefficient block the moment operator has Smith factors `3^j j!` and
determinant cost

```text
G_p^blk = 1_(p=3) H(H-1)/2 + sum_(j<H) v_p(j!).
```

Subtracting only `v_p((H-1)!)` leaves a formal quadratic residual (about
`H^2/2` at `p=2` and `3H^2/4` at `p=3`).  But the full `G_p^blk` is exactly
the Smith saturation cost of that same block.  For `r` blocks the raw gain
and Smith cost both multiply by `r`, so the honest corrected gain is zero.

The explicit constant extraction row proves only `yJ=(H-1)! e_0`; its own
valuation gain is exactly the return factor and is also zero after charging.
The current scalar evaluation has rank one, hence its `r>=2` exterior return
vanishes.  Therefore the factorial multiplier can be used for controlled
extraction but cannot be reclassified as a same-CommonRoy multilevel-theta
provider.  The next viable target must create a new nonunit theta diagonal
after Smith saturation and a genuinely higher-rank prefix return on the same
Gamma-cone endpoint.

## 70. Existing nonunit factors vanish after honest Smith accounting

The fixed Spencer escape `(1,2,2,2)`, the all-window `2^(q+1)` tail defect,
the actual `3I_r` packet, moment/Vandermonde factors, weighted-role changes
and divided-square Pluecker contents are all owned by the Smith index of the
map that displays them.  After saturating the carrier and return images, each
has zero new valuation, or no full-rank return at all.  None is a hidden
post-Smith theta diagonal.

The earliest falsifiable window is `q=1`.  Its Gamma carrier is primitive and
has two grade quotients.  A genuine candidate must add a separately typed
chain endomorphism `Theta_1` and a rank-two same-object return.  The existing
`3I_2` restriction cannot be renamed as theta, because its threes are its own
Smith factors.

## 71. The Gamma cone has two channels but only one current analytic readout

After tensoring with `Q_H`, the collar quotient is exactly `Q_H^2`.  The
canonical descent of the actual node-three evaluation is

```text
Lambda_act_bar=3^(q+1) pi_0,
```

so the declared scalar return has rank one and every exterior power of degree
at least two is zero.  Adding `pi_1` makes the second exterior nonzero but has
Smith form `(1,3^(q+1))`; retaining the actual row requires both coordinate
rows `pi_0,pi_1` for a primitive augmentation.

Those coordinate rows are fixed-window chain cocycles of height zero, but
they are neither adjacent-window natural nor known Roy-small analytic
functionals.  Hence they identify the minimal algebraic repair without yet
creating the required CommonRoy consumer.

## 72. Two Roy-grid nodes remove the forced origin prime

For integral nodes `c_s`, the origin filtration forces a common maximal ideal
`(p,V)` exactly through primes

```text
p | gcd_s(c_s-1).
```

Thus the node-three obstruction is at `p=2`, node six is obstructed at
`p=5`, and the pair `{3,6}` has no common origin-forced prime.  It is the
best current same-object candidate because both nodes lie in one discrete
Roy orbit `(V,3)->(U+V,6)` and their fixed-node height remains subcritical.

This proves only local admissibility against the universal origin collision.
It does not prove that a selected polynomial's joint outputs generate the
unit ideal.  The next typed target is `TwoNodeDiscreteRoyConsumer(3,6)` on
the `q=1` Gamma carrier, with the same polynomial and relation descent,
joint Smith/content control, a nonzero rank-two certificate, one weighted
metric, a once-paid return and exclusion of every residual common zero.

## 73. The q=1 two-node finite consumer is exact but pays its resultant

On grades `(E_0,E_1)`, evaluation at `{3,6}` has matrix
`V=[[1,3],[1,6]]`, determinant three and Smith form `(1,3)`.  Composed with
the literal production packet `3I_2`, it becomes `3V` with determinant 27
and Smith form `(3,9)`.  It is invertible modulo every prime except three;
in particular, the individual origin obstructions at two and five disappear.

Returning node values to coefficient grades has minimum denominator three:
`adj(V)(3V)=9I_2`.  Thus one 3-adic unit is the node resultant/return cost,
and the remaining two are exactly the Smith cost of `3I_2`.  The finite
rank-two consumer is real, but it supplies no unowned theta valuation.
Analytic smallness at node six and its actual CommonRoy ownership remain open.

## 74. The formal rank-two T2 Gram crosses two different objects

The two saturated post-frame lines `p_5^prim,p_6^prim` form a primitive
rank-two matrix with Smith `(1,1)` and a strictly positive standard Gram.
They nevertheless belong to different actual T2 packets `B=5` and `B=6`;
each fixed-`B` consumer has rank one.  Moreover, the Gamma cokernel basis is
the two top-colour labels, not the production-grade basis `(E_0,E_1)`.

Hence no basis change composes the three rank-two lattices into one actual
weighted chain.  The missing provider must simultaneously construct a
Gamma-to-grade chain map and two independent Pluecker directions inside one
fixed T2 endpoint with its actual weighted Gram.

## 75. q=1 label-filtered theta maps are only scalar on the grades

The complete diagonal-plus-width-one label-filtered chain-map ansatz at
`q=1` has 43 variables, rank 38 and a five-dimensional solution space.  All
13 active source and target cells share one scalar `a`; the two free colour
channels have independent scalars and two boundary-invisible lowering arrows.
Every active source, target and Gamma lowering is forced to zero.

On the two saturated production grades every such map induces `aI_2`, so an
unequal diagonal such as `(1,p)` is impossible.  A formal `pI_2` exists but
is merely arbitrary multiplication by `p`; iterating it pays the same
archimedean height and has no arithmetic operator selecting it.  If the
ambient source map is required unimodular, `a=+-1` and every nonunit grade
diagonal is impossible.  Two new grade-to-top arrows are the minimum needed
even to connect these grades to the Gamma channels.

## 76. Grade-to-top comparison requires two explicit external arrows

The production, Gamma, collar, relation-resolution and returned-face blocks
all have zero projection from the two production grades to the top-colour
quotient.  At `q=1`, every possible top-valued comparison is `i_top B`; it is
primitive rank two exactly for `B in GL_2(Z)`.  Strict grade-to-colour label
preservation leaves only `diag(+-1,+-1)`.

Thus the minimum fixed-window repair is exactly two new height-zero external
augmentation arrows.  Making them degree-one boundaries would kill the two
desired homology classes.  They cannot be nonzero and adjacent-window natural,
and a fixed low-grade prefix has unbounded label width as `q` grows.  The
algebraic fixed-window comparison is complete; its Roy-small and weighted
same-object meaning remains unconstructed.

## 77. Current arithmetic operators give no post-Smith gain

On the integrally split `q=1` Gamma carrier, every Bockstein is zero.
Coefficient Frobenius is a unit, grade Frobenius exits the two-grade window,
Dwork is `diag(1,0)` before its unit composite with Frobenius, and the
PD-Hasse operations are nilpotent or unimodular.  Cartier is an isomorphism
after Frobenius twist.

The structural Witt identity `FV=p` genuinely forces a nonunit scalar, but
Verschiebung itself has Smith `(p,p)` on the rank-two model.  It therefore
owns the entire raw valuation, and the inverse return pays the same factor.
No Witt/F-crystal structure has in any case been attached to the Roy/Gamma
endpoint.  These mechanisms do not provide the missing theta.

## 78. Nygaard Frobenius gives the right diagonal only on a new geometric object

Nygaard-filtered prismatic cohomology is the first audited structure that
naturally forces an unequal two-weight diagonal.  In a crystalline prism
`I=(p)`, raw Frobenius has the schematic Smith form `(1,p)` on weights zero
and one.  This is arithmetic, unlike an arbitrarily selected `pI_2`.

Returning through divided Frobenius charges exactly the factor `p`, so its
corrected gain is zero.  Retaining raw Frobenius could be useful only after a
`RoyGammaPrismaticTheta` comparison realizes the selected Roy polynomial,
Gamma grades, two-node rows and one T2 consumer as a single prismatic/F-gauge
object with a different primitive return.  No such geometric realization or
grade comparison is currently known.

## 79. One fixed T2 packet contains a second positive Pluecker direction

The old fixed-`B` frame-change image is exactly one Pluecker line, but the
complete central defect at `B=5` has a 28-dimensional exterior image.  An
explicit primitive direction `q_*` in that same object is independent from
`p_5^prim`, and the pair has Smith form `(1,1)`.  Both its standard Gram and
the actual transported local weighted Gram are strictly positive definite.

The second direction has an explicit full-defect preimage and fixed
controlled denominator `49298`; hence its local operator ownership and
height are proved.  It is not owned by the existing top determinant line,
and the bottom map remains one scalar row.  The exact minimum extension is
one additional saturated top exterior line and one independent bottom
alternating row.  Propagation and return of that two-line chain are the next
finite targets.

## 80. The existing Gamma colours cannot be natural Hodge or Nygaard weights

The two free top classes have identical chain, production, jet, relation and
face degrees; only their colour labels differ.  Therefore every strict
grading induced from the present lci/conormal/jet complex puts them in one
grade of multiplicity two.  A comparison with `H^0/H^1(G_m)`,
`H^0/H^2(P^1)`, Kummer weights `0,-2`, or Nygaard grades `0,1` has rank at
most one.

A rank-two comparison is possible only after declaring a colour-dependent
filtration, or after the new grade-to-top arrows transport the production
grading.  Either choice is additional structure and still needs the Hodge
extension, period/Frobenius comparison and full same-object return.

## 81. The ratio Kummer motive has the right Frobenius but loses the node defect

For `M(2)=[Z->G_m]`, the crystalline/prismatic weight Frobenius at odd primes
has genuine Smith `(1,p)`.  Its return `V` has the same Smith form and
`FV=pI_2`, so the corrected gain is zero.  The Hodge and filtered extension
data correctly contain `log(2)` and `log_p(2)`.

However, passing from nodes `(3,6)` to their ratio `2` divides out their
common factor.  At the unique bad node prime `p=3`, that division is not
integral; at every prime `p>=5` where the comparison is integral, the node
resultant three is already a unit.  Hence the matching Smith shapes at
`p=3` have no canonical integral comparison.  `M(2)` supplies neither the
Gamma double arrows nor the two-node CommonRoy endpoint.

## 82. The fixed-B rank-two chain closes locally with exact bottom index 72

At `B=5` the new primitive pair `[p_5^prim,q_*]` lies immediately before the
bottom cap: there is no post-defect changing-mode arrow.  The two directions
therefore survive the whole existing post-defect chain, and their transported
weighted Gram remains positive definite.

The literal bottom row `beta_5` restricts to a row of content exactly `72`.
Consequently its determinant with every integral second row is divisible by
72.  This is a universal no-go for a primitive return retaining `beta_5`, not
a failed search.  The bound is sharp: an explicit second row has Smith form
`(1,72)`, while saturating only the restricted `beta_5` row gives Smith
`(1,1)`.  Thus the minimal local extension is one new top exterior line, one
new bottom row and one once-paid bottom saturation index 72.

This does not identify the endpoint with T4.  The `{3,6}` node return has
Smith `(1,3)`, so its relative determinant factor against the literal T2
return is 24.  More fundamentally, no chain map yet identifies Gamma top
colours, T4 grades `(E_0,E_1)` and the T2 lines `(tau_5,sigma_*)`.  The next
target is that label-preserving same-object comparison, not another search
for a local second Pluecker direction.

## 83. The double-arrow mapping cylinder does not create a Kummer weight

For the full `q=1` Gamma boundary, the standard cylinder of the primitive
grade-to-top map has Smith form `1^15`, degree-zero homology of rank two and
no degree-one homology.  Its cone is unimodular and acyclic.  The copied
grade is killed by the cylinder's `-I_2` block, so it cannot survive as a new
weight-zero or Nygaard quotient.

By contrast `M(3) direct-sum M(6)` has integral Hodge realization of rank
four, with weight ranks `(2,2)` and extension classes `(log 3,log 6)` modulo
`2 pi i Z`.  The double arrow records neither node labels nor extension
classes.  Thus an associated-graded resemblance cannot be upgraded to a
chain or filtered quasi-isomorphism.  A viable envelope must use genuinely
noncontractible cells and explicitly supply its Kummer period comparison.

## 84. The diagonal Kummer envelope manufactures an extra source direction

The diagonal object `E_(3,6)=[Z^2->G_m^2]` retains both node values but is
not the common-source motive `O_(3,6)=[Z->G_m^2]`.  At `p=3` their monodromy
boundaries are respectively `I_2` and `column(1,1)`: the apparent second
direction in the envelope is the added source generator, not multiplicity
of the original node problem.  Its boundary Smith form `(1,1)` owns no
factor three.

The envelope has Frobenius and Verschiebung Smith forms `(1,1,p,p)` and
zero corrected round-trip gain.  Any rank-two subquotient with `(1,p)` keeps
only one weight-zero and one toric line, hence only one linear combination
of `log 3` and `log 6`; it cannot retain both periods and their common
source.  The original motive embeds with quotient one pure weight-zero line,
so the two objects are not isogenous.  The next geometric target is the
rank-three common-source object itself, not the diagonal envelope.

## 85. One noncontractible cell realizes the common-source Kummer object

The correct two-node host is `O_(3,6)=[Z->G_m^2]`, with one source sent to
`(3,6)`.  Its Hodge weight ranks are `(1,2)`.  Since the `q=1` Gamma complex
already has primitive `H_0=Z^2`, adjoining exactly one nonboundary
degree-zero cell gives rank three and is minimal.

This enlargement admits an explicit strict integral filtered chain
quasi-isomorphism: the two Gamma top classes become the toric loops, while
the new cell is the common source.  A single period column
`(log 3,log 6,1)^T` records both extension coordinates, so the common-source
condition is retained rather than manufactured by a diagonal split.

This closes the geometric host problem at fixed `q=1`.  The node dictionary
is newly declared, however: it does not produce the missing map from the T4
production grades, and the one weight-zero source cannot serve as two
independent theta/T2 directions.

## 86. The common-source host has zero corrected F/V multiplicity

On the rank-three realization, covariant Frobenius and Verschiebung have
Smith forms `(1,p,p)` and `(1,1,p)` and satisfy `FV=pI_3`.  Log monodromy at
two and three is primitive rank one.  The two raw Frobenius factors are the
existing toric weights and are paid by the return; they are not a new theta
gain.

A toric rank-two quotient keeps both node labels but loses the source.  A
mixed rank-two quotient has Smith `(1,p)` and retains the source, but only
one character combination `r log 3+s log 6`.  Exterior powers merely
multiply the original slopes and again have zero corrected gain.  The T4
resultant `(1,3)` and T2 return `(1,72)` remain external lattices with no
canonical bridge, despite the numerical coincidence at the 3-primary part.

## 87. RH-style multiplicity is a tower, not a fixed-carrier endomorphism

The `q=1` post-Smith tests correctly rule out a cyclic implementation on one
rank-two carrier.  They are not a necessary test for the actual RH
architecture.  RH uses distinct integral lattices along an `m`-stage theta
tower, proves coefficientwise divisibility after explicit colength,
denominator, digit and jet costs, and transports it by an integral prefix
identity.  It never inverts the matrix that generated the gain.

The terminal object remains a high-rank period lattice.  A nearly tight
family of period maps and a two-sided slope squeeze aggregate the stagewise
gains.  Thus there are now two honest branches: the cyclic Gamma/T4/T2 route
still needs post-Smith gain and a primitive return, while an RH-style route
may avoid that endomorphism only by constructing a growing labelled tower,
integral prefix intertwiners, a high-rank CommonRoy period lattice and the
full frame/slope comparison.  None of those growing-tower suppliers is yet
available for arbitrary algebraic exponential relations.

## 88. The fixed-q production-to-Kummer comparison is primitive

At the extracted `q=1` grade quotient, the two external unit arrows can be
used as a degree-zero comparison map rather than as a differential.  The
induced homology map is `(I_2,0)^T` from `(E_0,E_1)` to `(t_3,t_6,g)`, has
Smith `(1,1)`, and leaves precisely the common-source line as cokernel.  It
is strict for the Kummer weight filtration and for a secondary ordered node
filtration, and its toric period square commutes.

This closes the fixed-window dictionary `E_0->t_3,E_1->t_6`.  It is not a
map of the full production/relation complex.  Nor is it adjacent-window
natural: the old top classes become boundaries at the next cutoff, while the
new comparison must remain primitive rank two.  No chain homotopy can repair
zero versus primitive homology.

## 89. T4 and T2 admit an unlabelled comparison of exact index 24

Using the actual matrices, a unimodular shear of the T2 top basis gives an
integral commuting diagram with bottom comparison Smith `(1,24)`.  This
realizes the determinant ratio `72/3` and assigns its primary costs as
`2^3` and `3`.  The identity comparison and all signed permutations fail
integrality, so the successful shear mixes `tau_5` with `sigma_*` and does
not preserve the declared labels.

After saturating the restricted T2 bottom row, a primitive bottom comparison
exists, but the top then owns Smith `(1,3)` and the literal ambient
`beta_5` is replaced by `beta_5^sat`.  Thus abstract integral lattice
compatibility is constructed; literal label and chain ownership is the
remaining obstruction.  The factors 72, 3 and 24 may not be charged
independently because `72=3*24` is the same determinant ledger.

## 90. The common-source Kummer object does not seed a standard theta lift

The literal motive has weight ranks `(1,2)`, while its Cartier dual has
`(2,1)`.  Their pairing is perfect, but no polarization isogeny or canonical
self-quadratic lattice exists.  A positive-definite auxiliary dual pair gives
a genuine theta series but loses the source and node labels at finite places.

A split `SO(2,2)` completion can encode the rational element
`diag(3,1/3,6,1/6)`, yet rational translation merely permutes the vectors in
the global theta sum.  Its label difference is zero, and at the bad primes
the forward and return lattice lengths agree.  Archimedean Jacobi variables
retain the logarithms only analytically.  Hence no standard construction
passes the first RH-style stage with typed nonvanishing, integral label
preservation and positive net divisibility.

## 91. A renormalized Gamma direct system preserves only stable homology

Every Gamma window has an integral deformation retract onto its two top
classes.  The maps `T_q=i_(q+1) pi_q` in degree zero and zero in degree one
are integral chain-homotopy equivalences, have coefficient height zero and
label width one, compose exactly, and extend by the identity on the common
source.  They preserve the full rank-three Kummer period object and make the
fixed grade-to-toric sections natural.

This removes the apparent absolute adjacent-window obstruction: the earlier
no-go applies to the production cutoff map, not to all chain maps.  But the
renormalized transfer kills the entire production and contractible bulk in
one step.  Its direct limit is only `Z^3[0]`; it cannot accumulate Hasse
layers, Roy-small directions, T2 rank or theta multiplicity.

## 92. Kummer characteristics add level data but no net theta gain

Transporting a lattice, characteristic and Schwartz vector together leaves
the rational theta distribution invariant.  Holding the lattice fixed and
changing its coset gives real vector-valued components, but introduces
extra non-equivariant adelic level data.

For `(3,6)`, the Kummer division image is `(Z/n)^2`.  It has no canonical
quadratic form; its standard hyperbolic completion adds the dual group and
has discriminant order `n^4`.  Fourier orthogonality contributes `n^2`, but
the exact inverse and character projector normalization divide by the same
`n^2`.  The finite module also loses the logarithm paths and treats the
common source as metadata.  Hence characteristics do not supply the missing
first growing theta stage.

## 93. The T2 shear can be absorbed into a labelled fixed-packet direction

After separating the raw and primitive scales, the successful top shear is
an actual full-defect direction.  Put
`sigma_tilde=sigma_5^q-tau_5^prim`; then its image is
`q_*-p_5^prim`.  The new target pair remains primitive, its actual weighted
Gram is positive, and the literal `beta_5` return retains Smith `(1,72)`.

The exact source denominator is `197192=2^3*157^2`.  Relative to the old
normalized second direction this adds only a once-paid factor four; the huge
raw content `g_5` cancels down to denominator eight on the primitive first
preimage and is not charged again.  With the dictionary
`E_0->tau_5^prim,E_1->sigma_tilde`, the fixed `B=5` label-preserving
endpoint diagram is constructed and its T4 comparison has Smith `(1,24)`.

The new line is still a controlled-isogeny extension rather than a line in
the old integral cap.  The remaining task is to stabilize this construction
over growing parameters and attach a genuine multiplicity tower.

## 94. A homotopy-corrected adjacent transfer preserves the growing bulk

Adding the homology repair to the production continuation gives a chain map,
and an explicit integral homotopy correction makes the top-section square
commute exactly.  In formulas,
`S_0=J_0+i_(q+1)pi_q-dh_qpi_q`, `S_1=J_1`, with
`d h_q=J_0 i_q`.  The witness has uniformly bounded coefficients, and the
simplified transfer has adjacent coefficient height `log 2` and width one.

Both degree maps are primitive injections for every `q`.  Their composites
remain primitive; degree-zero coefficients stay bounded by one, while the
degree-one height grows only as `N log 2`.  Extending by the identity on the
common source preserves the node dictionary and complete Kummer period
matrix.  Hence a genuine growing primitive Gamma/production direct system is
constructed.

The added directions remain contractible and do not automatically create
new homology or a theta valuation.  The advance is narrower but essential:
the algebraic growing carrier and its fixed label/period interface now
exist, so the next missing field is a stagewise arithmetic gain on this
carrier and a high-rank terminal consumer.

## 95. Growing common-source Kummer rank does not create theta gain

The natural rank-`r+1` host `O_c=[Z->G_m^r]` retains exactly one Roy source
and all `r` logarithm labels.  Its weight ranks are `(1,r)`, so for `r>1`
it has no self-polarization.  All label-bearing exterior information lies
in the extra determinant-line column; the rank-`r` quotient that appears
balanced deletes the labels.

Frobenius and Verschiebung have Smith forms `(1,p,...,p)` and
`(1,...,1,p)`, and their round trip is `pI`.  Thus the apparent exterior
gain is exactly repaid.  Replacing the host by `[Z^r->G_m^r]` supplies
balance only by adding `r-1` independent sources and changing the CommonRoy
problem.  Integer node separation also costs at least
`product_(k=1)^(r-1) k!`; common-origin admissibility does not make that
Vandermonde a unit.  Hence growing node count is a period host, not the
missing high-rank theta consumer.

## 96. The labelled T2 extension stabilizes through B=8 only samplewise

Complete central-defect computations construct primitive, weighted-positive
second directions for `B=6,7,8`, using column pairs `(0,7)`, `(2,3)` and
`(1,7)`.  They preserve the literal return row and give bottom Smith forms
`(1,54)`, `(1,96)`, `(1,96)`, with T4 relative indices `18,32,32`.
The `B=6` and `B=8` packets each survive one genuine changing-mode step.

This is evidence for stabilization, not an all-parameter rule.  Reusing the
fixed pair `(0,1)` already fails primitivity at `B=6` (minor gcd `2`) and at
`B=8` (minor gcd `13`).  No rational, polynomial or residue-class selector
covering every `B` has been proved.  Gate I therefore owns the samples but
keeps the all-`B` stabilization field open.

## 97. RH multiplicity requires linear, not quadratic, tower cost

The readable RH reconstruction distinguishes the raw tower from the
successful amplifier.  A length-`m` tower with cumulative cost `m^2`
balances as `x/m+m^2` and stops at a `2/3`-type scale.  The integral
division/gluing step reduces total lift cost to `m`, so `x/m+m` reaches the
square-root scale.  Multi-level theta lifting is useful only when all
denominator, exchange and transition charges remain linear in tower length.

The homotopy-corrected Gamma system meets this cost-side test: its `N`-step
degree-one height is `N log 2`.  It still has zero certified stagewise
arithmetic gain.  The next gate is a local formal-group/Hasse operator whose
accumulated positive valuation dominates this already-linear cost.

## 98. Dual and Poincare completion balance rank but erase labels on closure

The hyperbolic completion `H_c=O_c direct-sum O_c^vee` has balanced weight
ranks `(r+1,r+1)`, retains the original common-source summand and all
logarithms, and owns a perfect integral pairing.  The price is exactly `r`
new independent dual character sources.  Both summands are totally
isotropic, so this pairing is not a positive label-sensitive Gram.

Writing the dual period matrix as `Q=tau P^(-T)` gives
`P^T Q=tau I`.  Thus canonical Poincare evaluation and every closed duality
contraction cancel the logarithms exactly.  Keeping tensor legs open retains
labels but also retains the new dual sources.  Frobenius and Verschiebung
have identical Smith forms `(1^(r+1),p^(r+1))`; their middle exterior return
is `p^(r+1)`.  Tensor and integrally rescaled End constructions reproduce
the same zero-net ledger.

This is an exact no-go only for the unframed canonical route.  A candidate
with an additional positive involution, branch metric, labelled certificate
maps and a proved near-tight bound remains logically possible, but none of
that data is supplied by duality or the biextension itself.

## 99. Every adjacent Gamma layer is integrally chain-split and arithmetic-unit

For the corrected transfer, both cokernels are free of rank six.  In
explicit saturated quotient bases the induced differential is a fixed
matrix `D_Q` independent of `q`, with determinant one and Smith form
`(1,1,1,1,1,1)`.  Integral sections block-diagonalize the new differential
as `diag(d_q,D_Q)`.  The growing carrier therefore splits at each stage by
integral chain maps, not merely rationally or on homology.

Hasse/jet prolongations are diagonal copies of `D_Q`; integral connection
changes preserve unit Smith data.  All 384 filtered coordinate two-step
cases have no nonunit graded Smith factor, and `D_Q mod p` is invertible for
every prime, so every ordinary Bockstein is zero.  Artificial `pI` or Witt
`FV=p` factors are exactly repaid by saturation or return.

The carrier has linear transition cost but no native arithmetic layer to
amplify.  A positive route must enlarge the same-object complex with genuine
prismatic/Witt/relation filtered homology and a primitive return that does
not invert the credited factor.

## 100. The minimum arithmetic enlargement is a resonant free rank-two fiber

For `K(phi,a)=Cone(phi-p^a I)[-1]`, every nonresonant full-rank case has
only finite torsion homology.  Any integral map from that torsion to the
free CommonRoy/Gamma label lattice is zero; a rational linking return uses
the exact same denominator.  Its post-saturation net valuation is therefore
zero, independently of the Smith profile.

The only rank-minimal formal positive case is resonance on a free summand:
`phi=p^a I_r`.  Keeping both labels `t_3,t_6` requires `r=2`.  It would give
valuation `2a` and determinant height `2a log p` per layer, both linear in
tower length.  But no current Gamma/Kummer/Roy geometry supplies this
Frobenius or identifies its free fiber with the actual relation endpoint;
the finite valuation is also exactly matched by its naive archimedean
height, so no product-formula surplus is known.

All rank-minimal Witt factorizations `FV=p^a` and bare Rees/Nygaard divided
Frobenius models pay the full factor through their own Smith or filtration
index.  The next falsifiable supplier is thus a same-object geometric
rank-two resonant fiber, a primitive CommonRoy return, and a conjugate-place
metric producing a strict adelic surplus.

## 101. Positive branch framing preserves labels only with growing metric cost

On the hyperbolic completion, the fixed integral involution gives identity
Gram and an exact tight frame, but it is independent of every logarithm.
The branch-conjugated Gram `G_L=(1/t)P_H^*P_H` is genuinely positive,
Hodge-compatible and label-sensitive over the reals.  Its Riesz map is
generically nonintegral.

If `R^2=sum |ell_i|^2`, its exact condition number is
`(lambda_plus/t)^2`, asymptotic to `R^4/t^2`.  For distinct increasing
positive integer nodes this is at least `Omega(r^2 log^4 r)`.  Whitening
restores condition one only by a branch-dependent nonintegral coordinate
change whose condition is `lambda_plus/t`; it moves rather than removes the
height loss.  Branch shifts cannot reduce the real logarithmic lower bound.

The F/V and middle-exterior return identities are metric-independent.  Thus
the missing terminal theorem must construct labelled certificate maps whose
pulled-back Gram remains quantitatively near-tight after the frame-change
height and finite return are both charged.  A positive real Gram alone is
not that theorem.

## 102. The 28 coordinate-pair selector fails, but the full T2 kernel survives

At `B=10`, the complete central defect and even recovery make all 28 pairs
of the eight canonical kernel columns nonprimitive.  Their joint maximal-
minor gcds lie in `{3,5,9,15,18,45}`.  This exactly refutes every all-`B`
selector whose alphabet is restricted to those coordinate pairs.

It is not a full-kernel obstruction.  The noncoordinate plane
`u=e_3-e_4, v=e_2` has Smith `(1,1)`, source denominator one and positive
actual weighted Gram at the same `B=10`.  At `B=24`, coordinate pair `(1,5)`
also becomes primitive again.  Hence neither a permanent-even no-go nor an
all-Grassmannian no-go follows.

The T2 stabilization problem must now be formulated as a controlled
integer-shear selection theorem in the rank-eight kernel, with uniform
denominator, propagation and Gram bounds.  Further enumeration of one fixed
coordinate alphabet cannot prove the required all-parameter statement.

## 103. Actual Kummer toric resonance loses the common-source class

For the full basis `(t_3,t_6,g)`, every weight-preserving Frobenius lift has
the form `F_c=[[p,0,c_3],[0,p,c_6],[0,0,1]]`.  The cone of `F_c-pI` has free
rank two in each degree, with kernel exactly the toric labels and only
prime-to-`p` torsion in the cokernel.  The common-source class is absent, so
no full rank-three primitive return exists.

The defect `(p-1)log(c_i)-tau c_i'` in the mixed-Hodge comparison is nonzero
and invariant under branch changes.  Intrinsically, source identity permits
only torus identity on `[Z->G_m^2]`; torus multiplication by `p` requires
source multiplication by `p`.  Multiplication by `p` on the full motive is
only the scalar model whose height and F/V return repay all valuation.
Thus the real Kummer toric resonance is not the required same-object fiber.

## 104. Walsh averaging improves conditioning by radializing the labels

A weight-preserving Walsh/cyclic family of fewer than `2r(r+1)` channels
changes the branch Gram to
`diag(1,(t^2+R^2/r)I_r)`.  This removes the raw `R^4` condition growth, but
also removes all linear logarithms and cross terms, retaining only `R^2`.
On the hyperbolic completion the residual condition tends to `r`.

Full coordinate averaging is exactly tight only by mixing source, toric and
dual weight types.  Adding one distinguished label channel restores the
linear logarithms with strength `1/(M+1)` and hence pays back the family
size.  Moreover signed permutations relabel or invert a generic Kummer
object rather than act as same-owner automorphisms; descent or synthesis
again owns the averaging denominator.  The Walsh family is a useful radial
analytic preconditioner, not a label-sensitive integral terminal.

## 105. Monodromy forces the Kummer slope gap; Tate twists cannot align it

For primitive rank-one log monodromy, `N phi=p phi N` and the Kummer weight
filtration force `phi=lambda*diag(1,p,p)`.  Nonzero `N` is incompatible with
a scalar Frobenius, while a Tate twist only multiplies all three slopes by
the same scalar and preserves their relative gap.

Two integral Hyodo--Kato-style totalizations have the same rational complex
but move `p`-torsion between degrees.  Their comparison has index `p^3`,
and their common free-rank profile is `(1,1,0)`.  The moved torsion is exactly
a lattice-normalization cost; no rank-three CommonRoy return results.  The
F/V and Tate-twist determinant ledger remains zero after return.

## 106. Random signed frames attain the sharp square-root recovery tradeoff

For an arbitrary signed-permutation distribution, the averaged Gram is
controlled exactly by the mean and covariance of `SL`.  Uniform radial
second moment with full linear-label recovery implies recovery norm at least
`Omega(sqrt(r))`; the previously suspected universal `Omega(r)` bound is
false.

For Hadamard orders, exactly `r` signed matchings give bounded frame
condition, recovery norm exactly `sqrt(r)`, and averaging denominator `r`.
This is sharp.  Full-rank covariance needs at least `r` channels, while
random approximation uses `O(r log(r/delta)/epsilon^2)` samples.  Generic
labelled nodes have trivial signed-permutation stabilizer, so nontrivial
randomization still enlarges to a relabelled owner orbit.  Random analysis
therefore supplies a real near-tight analytic preconditioner, but not a
same-owner integral terminal or a change in F/V return.

## 107. Sparse one-shear alphabets fail; dense height-one T2 planes survive

The controlled alphabet of all coordinate planes and elementary one-shear
planes `span(e_i+-e_k,e_j)` has 364 primitive members.  After full defect
propagation and even recovery, none is primitive at `B=14`.  This exactly
refutes any all-`B` selector restricted to that finite sparse alphabet.

The obstruction is support, not coefficient height or the full kernel.  At
the same `B=14`, an explicit dense pair with coefficients in `{-1,0,1}` has
Smith `(1,1)`, source denominator one and positive weighted Gram.  At `B=12`
the sparse alphabet has exactly one successful plane, also denominator one.

A deterministic Hermite/Bezout enumeration by height, support and lexical
order is now defined and terminates on every checked instance.  No uniform
termination bound in `B` is proved.  Plucker decomposability prevents a
prime-by-prime linear exterior argument from automatically producing an
actual plane, so the symbolic all-parameter selector remains open.

## 108. Orbit-stack Fourier descent preserves sqrt-r recovery only rationally

For a Walsh orbit of size `r`, the induced labelled stack has rank
`r(r+1)`.  Its character matrix satisfies `H^T H=rI`, has inverse `H^T/r`
and Fourier-image index `r^(r/2)` in the label sector.  Every rank-one
character projector has exact denominator `r`.

Thus Hadamard `sqrt(r)` recovery survives over `Q`, but integral descent must
pay denominator `r`, accept a nonsaturated image of exponent `r`, or keep
all `r` channels.  The identity `Trace o Diagonal=rI` gives the same
obstruction without coordinates.  The current signed orbit is only a direct
sum of renamed/inverted Kummer owners, not a geometric Galois descent datum;
Fourier transformation does not change F/V return.

## 109. A linear depth-two Kummer chain is not a mixed Heisenberg supplier

The minimum chain `q -> u -> g` with Frobenius slopes `(2,1,0)` produces a
quadratic `tau^2 N^2/2` term.  Exact total cohomology at both toric and
depth-two resonance shows that all free survivors are pure toric directions;
no mixed source--toric--depth-two free class remains.  The factor `1/2`
also owns a divided-power or index-two integral cost.

More fundamentally, if `[u,v]=q` is a genuine Heisenberg commutator and `g`
is central, the derivation law with `N(u)=g,N(v)=0` forces `N(q)=0`, contrary
to the linear chain.  A repeated nilpotent square is not the antisymmetric
two-log iterated period.  The F/V depth-two ledger again has zero net gain.
A viable depth-two route now requires an actual noncommutative fundamental-
group supplier and new label/comparison theorems.

## 110. The T2 full-kernel selector is conditional only on central transversality

Let `S_B,Z` be the saturated rank-eight central image lattice.  Its exterior
square is a saturated rank-28 direct summand.  For every surviving primitive
decomposable orbit vector `p_B`, extend its saturated two-plane to an
integral basis `s_1,...,s_8`; then
`p_B=+-s_1 wedge s_2` and `q_B=s_1 wedge s_3` have joint Smith `(1,1)`.
There is no remaining local determinantal or Plucker obstruction.

Fixed-dimensional Hermite/Bezout completion gives coefficient height and
source denominator `B^O(1)`, with positive local weighted Gram.  The entire
all-`B` selector is therefore proved conditional on exactly one earlier
lemma: actual central transversality
`D_B tau_B!=0`, equivalently `rank(K_B U_B)=2` or `G_B>0`.  An exact adaptive
construction at `B=20` confirms the method where bounded sparse searches
failed.  Proving `G_B>0` for all `B` is now the sole T2 selection target.

## 111. Genuine Galois descent replaces group order by the different

Semilinear descent over a number field does not intrinsically divide by its
degree.  Recovering one specified embedding or logarithm branch, however,
uses the trace-dual lattice `O_K^#=Different^(-1)`, whose quotient over
`O_K` has order `|D_K|`.  Trace-Gram Smith factors give the exact local
denominators.

The cyclic cubic discriminant-49 example avoids a degree-three denominator
but pays different exponent seven.  Log branches additionally form an
integer `2*pi*i` cocycle unless geometric transport trivializes it; totally
positive real conjugates are the favorable zero-cocycle case.  In growing
degree, full discriminant logarithmic cost is `Omega(d)`, generally larger
than the `sqrt(d)` frame recovery.  Genuine descent improves the ledger but
does not create a discriminant-free terminal or alter F/V return.

## 112. Two noncommuting monodromies create a primitive mixed free class

The four-dimensional integral Heisenberg module with
`[N3,N6]=C` cannot be totalized by the ordinary two-variable Koszul
complex: its square is the nonzero central operator.  The correct
Heisenberg Chevalley--Eilenberg complex has integral cohomology
`(Z,Z^3,Z^4+Z/2,Z^2)`.  Its degree-two `p^4` block contains the explicit
primitive nonboundary class `kappa=q X*Y*+v X*Z*`, and the `p^4` mapping
fiber has free ranks `(0,0,3,3,0)`.  This is the first current model in
which an antisymmetric two-label mixed class survives integrally.

The positive result is formal, not yet geometric.  The `Z/2` records the
ordered/BCH divided-power comparison, and the complete F/V/return ledger is
still zero.  A genuine unipotent path torsor must now produce the specified
periods `log(3),log(6),I_36`, compatible integral realizations and a
nondecomposable antisymmetric label.  Until that supplier and a positive
terminal return are constructed, the class is a new tool rather than a
Schanuel proof step.

## 113. Galois return preserves kappa but loses the linear labels

Flat base change to `O_K` preserves the primitivity of the Heisenberg class.
It does not turn the central channel into a label-preserving terminal.  The
multiplication map `O_K tensor O_K -> O_K` has kernel rank `d^2-d`, and its
canonical equivariant split is the separability idempotent with coefficient
matrix equal to the inverse trace Gram matrix.  Thus a specified component
return pays the inverse different even though it need not divide by `d`.

Tensor and exterior near-tight contractions cannot restore the discarded
rank; their trace determinants cost `D_K^(2d)` and `D_K^(d-1)` respectively.
The ordered-to-antisymmetric coordinate change has exact Smith index two,
while the complete CE F/V return remains zero.  Hence `kappa` can supplement
retained lower-depth labels, but it cannot replace them or close the terminal
gate by itself.

## 114. The Heisenberg mixed class has a genuine punctured-line supplier

On `P1-{0,1,infinity}` from the tangential base point at zero to `z=1/3`,
the integral alphabet change
`[[-1,0],[-2,-1]]` sends the two standard first periods to exactly
`log(3),log(6)`.  Its determinant is one.  The depth-two unipotent path
torsor therefore supplies an integral Heisenberg quotient and the ordered
periods
`I_36=log(3)^2+Li_2(1/3)` and
`I_63=log(3)log(6)-log(3)^2-Li_2(1/3)`.

The S-unit vectors of `1/3` and `2/3` have wedge determinant one, so the
motivic cobracket is primitive.  The rational weight-two primitive Ext group
is zero, but that only removes an additional primitive generator; it does not
kill the bracket of the two weight-one unit directions.  Thus the
Betti--de Rham/motivic supplier is now constructed.

At `p>=5` the rational crystalline realization and graded Frobenius
`(1,p,p,p^2)` exist.  The endpoint is not Frobenius-fixed, so a Coleman path
introduces triangular logarithm/dilogarithm corrections.  Their exact
integral Smith form is uncomputed, while `p=2,3` require log-semistable
lattices.  The earlier formal diagonal return therefore remains conditional.

## 115. Integral endpoint translations preserve the Heisenberg Smith profile

Every depth-two torsor Frobenius has the structural form
`left translation * graded dilation * right translation`.  In ordered
Heisenberg coordinates, integral endpoint corrections force the two
linear-to-central coefficients to be divisible by `p`.  Elementary integral
operations then give the exact Smith factors `(1,p,p,p^2)`, independently of
the actual p-adic logarithm and dilogarithm values.

This removes explicit Coleman evaluation as a prerequisite for the Smith
calculation, but not integrality.  A nonintegral correction can lower the
second factor to one.  The `z=1/3` supplier is therefore reduced to proving
that its correction paths lie in the selected ordered integral word lattice;
rational crystalline existence and associated-graded slopes alone do not
prove this.  The lemma preserves, rather than improves, the zero F/V ledger.

## 116. Keeping both labels with kappa repairs rank but gives only equality

The joint ordered terminal retaining `(x,y,kappa)` is a saturated direct
summand with Smith factors `(1,1,1)`, an integral retraction and singular
values `(1,1,sqrt(2))`.  This completely repairs the label loss of a
central-only contraction.  It does not give strict gain: the two primitive
label directions force the least singular value to be exactly one, and both
path-coordinate and CE F/V ledgers normalize exactly to one.

The complete ordered-to-BCH change has index two.  Over a number field the
three retained channels additionally pay different covolume `|D_K|^3`, and
the forward/backward embedding-frame product is at most one.  Thus the
ordered rational packet is a critical equality; BCH or nontrivial Galois
return is a strict loss.  A positive terminal must add genuine same-object
rows that raise the two lower-depth directions, not merely repeat the
central class.

## 117. T2 central transversality reduces to a two-adic unit lemma

Exact computation finds every central minor nonzero with odd reduced
numerator throughout the tested window, and the fixed minor remains odd at
`B=500`; exact rank-two tests through selected high values find no
counterexample.  A modular search excludes all overdetermined parity Ore
ansatzes of order at most ten and coefficient degree at most eight.

Finite odd numerators are not an all-parameter proof.  The precise remaining
statement is `TwoAdicCentralUnit`: fraction-free top-to-defect propagation
must compute a finite two-adic valuation and an odd leading unit for at least
one minor for every `B>=5`, without assuming that minor is nonzero.  This
would imply `G_B>0` and make the conditional Hermite--Bezout selector
unconditional.  It is not yet proved.

## 118. The actual good-prime Heisenberg Smith return is integral

Chatzistamatiou's integral iterated-integral theorem applies directly to
`P1` with divisor `{0,1,infinity}`, tangential source and endpoint `1/3` for
every `p>=5`.  It constructs an integral Frobenius-invariant path, and its
comparison proposition identifies this with the Coleman/Besser path.  The
previously conditional endpoint translations therefore lie in the ordered
`Z_p` word lattice.

Combining this theorem with the triangular-Frobenius lemma gives the actual
Smith factors `(1,p,p,p^2)` at every good prime, without evaluating a p-adic
dilogarithm.  This closes the good-prime supplier gate.  It does not change
the zero F/V ledger or the joint terminal's least singular value one; the
bad-prime lattice and strict terminal gain remain open.

## 119. Same-owner linear terminal stacking cannot cross the threshold

The full `p^4` CE free quotient has basis `(pure_x,kappa,pure_y)` and only
one mixed direction modulo the pure labels.  After charging exact support,
its best raw `sqrt(2)` gain normalizes back to one.  The canonical depth-three
label-count contraction has Smith `(1,3)` and gives normalized square
`13/37<1`.  One Frobenius-difference row has label rank one; two tight rows
or any number of same-owner copies again normalize to at most one.

More generally, for stacked blocks `B_i` with support cost
`C^2=sum ||B_i||_op^2`, one has `sum B_i^*B_i <= C^2 I`, so the normalized
least singular value is at most one.  F/V is neutral, while BCH or a
nontrivial different makes the inequality strict.  This rules out the
current class of depth-preserving linear contractions and replications.  A
future terminal needs a genuinely new owner, a non-contractive cross-depth
interaction, or an independently normalized positive arithmetic form.

## 120. The next terminal must be nonlinear or have a genuinely new owner

The combined positive and negative results now give a clean design boundary.
The local mixed-Tate/Heisenberg supplier and its good-prime integral Smith
return are available, but the complete class of charged depth-preserving
linear same-owner stacks has normalized gain at most one.  Motivic cobracket
nonvanishing cannot be substituted for complex-period algebraic
independence.

A viable next certificate must be a regulator, height, arithmetic
intersection, non-contractive cross-depth product or genuinely new owner
with independent normalized support.  It must retain a finite-place gain
after saturation and F/V return, couple quantitatively to the theta/Roy
smallness engine, and prove `gain-cost>0` on the explicit two-log path.
Until such a certificate exists, the toolchain is not ready for a claimed
Schanuel proof phase.

## 121. Fraction-free T2 propagation needs a multilevel observation state

The ambient cap frame admits an exact primitive integral recursion that
extracts every common factor, including all powers of two, before the next
step.  It does not assume central nonvanishing.  However, the six current
central minors do not determine the next packet under either `B->B+2` or
`B->B+4`.  At `B=5`, consecutive pulled-covector ranks are
`2,4,6,8,10,10`, so five packets are the first complete linear observation
state.

The tested two-adic depth ranges from zero to six; fixed level zero is false.
The residue class `B=5 mod 8` remains level zero throughout the checked
window, but no infinite proof exists.  The next exact T2 lemma is therefore
a multilevel observability/unit theorem on the distinguished fraction-free
orbit, with `ResidueFiveUnit` as a useful weaker target.  Low-order scalar
minor recurrences cannot replace that state.

## 122. Weight-two regulators vanish; weight three is the first pivot

The symbol `{1/3}_2` has primitive boundary determinant one, so it is not a
global Bloch-group or `K3` class.  Any rational boundary-zero completion over
`Q` lies in a rank-zero indecomposable `K3` group.  Independently, the
Bloch--Wigner regulator vanishes at the real point `1/3`.  Hence the positive
ordered commutator period is extension data, not a nonzero weight-two Borel
regulator.

Borel's rank formula gives rank zero for `K3(Q)^ind` and rank one for
`K5(Q)`.  The earliest standard regulator family that can survive over `Q`
is therefore weight three.  A trilogarithmic candidate must still couple to
both logarithm labels, retain its full coproduct boundary, pay its integral
return and pass the strict nonlinear design gate; none is yet constructed.

## 123. The weight-three owner inventory is now exact

Kupers--Rudenko--Sierra's 2026 number-field theorem identifies the
Goncharov Lie coalgebra with the motivic Lie coalgebra and identifies the
cobracket kernel with the algebraic K-theory cogenerators.  On the selected
subcoalgebra generated by the two S-units and the weight-three primitive,
the complete degree-three inventory is therefore two free-Lie bracket
directions plus one primitive `K5(Q)` direction.

The iterated cobrackets of `{1/3}_3` and `{2/3}_3` have attachment vectors
`e3` and `e2-e3`; their determinant is `-1`.  Thus the double-trilog packet
is saturated and formally controls both labels.  Its symmetric cubic top
symbols have Jacobian determinant `3*b^2*(a-b)^2`, nonzero at
`a=log(2), b=log(3)`.  The primitive K5 direction is genuinely new but has
zero cobracket, so it does not itself add a label row.  Motivic completeness
still does not imply injectivity of the complex period map.

## 124. The depth-three good-prime arithmetic carrier is integral

Chatzistamatiou's integral Frobenius path theorem applies to the entire
unipotent category, not only depth two.  On all 15 ordered words of length at
most three, left and right path translations are integral unitriangular.
The exact good-prime Frobenius Smith multiplicities are consequently

    weight 0,1,2,3: (1,2,4,8),
    factors: (1,p[2],p^2[4],p^3[8]).

This closes the integral carrier for the trilogarithmic packet at every
`p>=5`.  It does not create a post-return surplus; bad primes and the strict
terminal remain separate obligations.

## 125. The naive weight-three coproduct terminal fails normalization

A single `Li_3(1/3)` has only one new label leg.  The pair at `1/3,2/3` and
the full six-element `S3` orbit reach label rank two and Smith `(1,1)`, but
all rows are the old Heisenberg bracket tensored with old S-units.  They are
therefore one-owner measurements.  The two-row packet has normalized square
`(3-sqrt(5))/2<1`; the full orbit has exact normalized square `3/7<1`.

The direct cubic-symbol Hessian has determinant `-4*log(3)^2` and is
indefinite.  Squaring it returns to an operator-norm-charged same-owner
contraction.  Hence neither the ordinary symbol nor its automorphic orbit
breaks the strict-terminal no-go.  Only an independently normalized positive
height or regulator remains admissible in weight three.

## 126. Primitive K5 is a new owner but not a two-log control owner

The standard `K5(Q)` Borel regulator is nonzero and its rational owner is
new.  Closing a trilogarithmic boundary to obtain that primitive removes the
intrinsic lower-weight incidence; direct sum leaves the two-log gain one,
and scalar tensor stacking normalizes exactly to one.

There is also a local mismatch.  Nonvanishing is known for the fixed
`zeta_p(3)` at `p=2,3`, where the path lattice is bad, while the integral
path return is closed at `p>=5`, where the cited results do not prove fixed
weight-three nonvanishing uniformly.  Existing Bloch--Kato and regulator
formulas are determinant-line identities, not a strict real/p-adic metric
surplus.  Thus the standard primitive K5 package does not pass the nonlinear
terminal gate.

## 127. The TwoLift64 target is now a two-congruence graph-carry lemma

For `B=64n+13`, the saturated defect covector lattice modulo two is now
proved symbolically for every `n`: it has basis
`e0+e2+e9, e1+e3+e9`.  The desired orbit-side dual vectors reduce to two
explicit congruences modulo 32 for the top-normalized graph matrix
`H_B=16G_B`.  This statement, `GraphCarry64`, together with two base cases,
would prove central transversality on the entire subsequence.

The reduction is rigorous, but `GraphCarry64` is not proved.  A complementary
Hensel calculation proves that the raw local transfer has unbounded two-adic
carry along an explicit branch.  Therefore no naked fixed-modulus automaton
can close the induction; a valuation/carry counter or a projectively
normalized graph recurrence is mandatory.

## 128. Complete real trilogarithm polarizations are still one-owner

The full single-valued real `L3`, the Grassmannian trilogarithm on its special
stratum and the depth-one Hodge correlator do not provide three different
positive mechanisms.  They reduce to the same real trilogarithm plus explicit
decomposable cubic logarithm terms.  Genuine variation of the algebraic point
lies on `exp(Y)=1+exp(X)` and has tangent rank one.

On the formal two-label plane, each cubic product-sector Hessian is
indefinite.  More strongly, every nonzero real linear combination of the
`1/3` and `2/3` sector Hessians is indefinite; the controlling quadratic
form has positive determinant.  Replacing a Hessian by its Gram square makes
it positive but also makes its normalization the norm of the same operator;
the exact sample normalized square is `1/5`.  Thus real, Grassmannian and
Hodge-correlator presentations do not break the same-owner no-go.

## 129. Standard Arakelov and height packages do not supply the missing form

Sign-reversing the radial curvatures of `L3(1/3)` and `L3(2/3)` and stacking
their complementary formal covectors produces an SPD matrix, but the full
support-normalized value is only `0.0458967148...`.  Both symbols are
nonclosed K5 classes.  Their bad-prime exponent matrix has determinant one,
yet the elementary tame symbols at 2 and 3 are trivial, so this support is
not a finite regulator gain.

Goncharov's Arakelov motivic construction is a regulator cone, not a proved
positive two-label pairing, and its cited all-place arithmetic cone remains
unconstructed.  Classical biextension positivity is typed for a polarized
weight-minus-one middle piece and does not apply to the `Q(0),Q(3)` Tate
extension with two Kummer labels.  Hodge correlators are signed cyclic/Lie
functionals rather than a supplied positive symmetric form.

The exact remaining target is therefore a rank-two arithmetic polarization
supplier: an independent owner, integral lattice and intrinsic form `q3`
with comparison `c` satisfying

    lambda_min(c^T q3 c) > C3^2,

where `C3` is the complete independently owned support and return cost.  It
must also survive good and bad finite places and attach to the theta/Roy
packet.  No reviewed construction proves this lemma.

## 130. Weight-three self-duality forces a four-step height object

A three-weight generalized biextension with endpoints `0,-6` cannot be a
nontrivial self-dual Hodge--Tate object.  Endpoint-preserving duality sends a
middle weight `b` to `-6-b`, so a single middle weight would have to be
`b=-3`; nonzero pure Hodge--Tate structures have even weights.  The smallest
self-dual Hodge--Tate weight set is therefore `0,-2,-4,-6`, and controlling
two logarithm labels requires the palindromic rank vector `(1,2,2,1)`.

The standard higher-cycle generalized-biextension height in the `n=m=1`
case is alternating under exchange.  Its two-label matrix has zero quadratic
form and cannot be a positive polarization; Gram squaring again pays the
same operator norm.  Existing continuity and comparison theorems do not
supply positivity for the required four-step object.  The surviving target
is an explicit self-dual mixed-Tate object with graded ranks `(1,2,2,1)`, an
integral arithmetic realization and an intrinsic symmetric form whose least
eigenvalue remains strictly larger than its complete support cost.

## 131. The current weight-three object has zero typed label pairing

For `M=Q(0)+Q(1)^2+Q(3)`, every weight-compatible `Q(3)`-valued pairing
pairs degree `i` only with degree `3-i`.  Its multiplicities `(1,2,0,1)` are
dual to `(1,0,2,1)`, so the whole two-dimensional `Q(1)` label plane lies in
the radical.  The direct pullback matrix is exactly zero and its least
eigenvalue is zero.  This is basis-invariant and cannot be repaired by
rescaling a regulator.

The minimal self-dual completion must add two genuine `Q(2)` directions.
The degree-two free-Lie part generated by two weight-one labels has dimension
only one, so it cannot supply them.  Higher-Chow zero-regulator heights also
give no rational supplier over `Q`: the selected unit regulator has zero
rational kernel, as does the one-dimensional `K5(Q)` regulator line.  Known
Ceresa/Gross--Schoen positivity belongs to a different, non-Tate owner and
does not furnish the missing comparison or the bad-prime return.

## 132. Artin--Gorenstein duality supplies the shape but not surplus

The apolar algebra of `F=X^3+Y^3` has graded ranks `(1,2,2,1)` and a
perfect pairing between its two degree-one and two degree-two directions.
For the Lefschetz element `L=a u+b v`, multiplication from degree one to
degree two is `diag(a,b)`.  At `(a,b)=(log(2),log(3))` this is positive and
nondegenerate, so the required four-step shape is algebraically consistent.

However, the form and its support are the same multiplication operator.
Complete support normalization gives the exact value
`log(2)/log(3)=0.630929...<1`; a fixed tight Lefschetz element reaches only
one.  The two degree-two vectors are decomposable symmetric powers, not two
independent arithmetic owners, and integral symmetric-power projectors add
factorial indices.  Strong Lefschetz therefore proves nondegeneracy but does
not pass the strict terminal gate.

## 133. A toric Kummer four-step object exists but its natural return loses

The cohomology ring `Z[x,y]/(x^2,y^3)` of `P1 x P2` has ranks
`(1,2,2,1)`.  The mixed object `K(2) tensor Sym^2 K(3)` attaches the two
logarithm labels to `x,y`, supplies the two degree-two directions `xy,y^2`
and has top coefficient `log(2)log(3)^2/2`.  Thus the typed four-step object
is not merely formal; it has a concrete toric Kummer realization.

For an integral ample class `L=A x+B y`, the raw Lefschetz form on the label
plane has determinant `-B^2`, while the sign-corrected Hodge metric is
`diag(B^2/(2A),A)`.  Cup product with `L` has Smith factors `(1,B^2)` when
`gcd(A,B)=1`.  Consequently its metric volume divided by the integral return
index is `1/(sqrt(2)B)<1`; if the return is unimodular, the least metric
eigenvalue is at most `1/2`.  A different arithmetic height/return on this
same object remains possible, but the natural Hard-Lefschetz ledger fails.

## 134. A third S-unit repairs formal rank but not arithmetic ownership

Adding `u=log(5)` makes the free-Lie ranks `(3,3,8)`.  The two proposed
degree-two directions `[x,u],[y,u]` are saturated, and their four degree-three
brackets are also saturated.  A chosen degree-three functional can therefore
manufacture any `2 x 2` matrix.  But this functional is exactly an arbitrary
choice of a bilinear form on the original label plane, not a canonical
polarization derived from the free-Lie structure.

Both corresponding CE cup products are exact, higher bar Tor vanishes and
`K3(Z[1/30]) tensor Q` has rank zero.  Forgetting the auxiliary unit kills
both new directions; retaining it gives same-owner normalized gain at most
one and adds bad prime 5.  The construction closes a formal rank problem but
does not provide an independent arithmetic owner.

## 135. Generic Grassmannian trilogarithms remain decomposable

Two explicit general-position six-point configurations with `2,3`-supported
Plucker data give a saturated rank-two attachment of Smith type `(1,8)`.
Their full alternating boundaries cancel all temporary prime-5 and prime-7
rows, but the surviving packet lies in the old decomposable
`(Lambda^2 U) tensor U` owner.  The primitive `K5(Q)` line still has zero
label cobracket.

Every nonzero combination of the two cubic-correction Hessians is
indefinite.  Gram squaring the favorable attachment gives eigenvalues
`18+-2sqrt(65)`, while the same-map support cost is the larger eigenvalue.
Thus genuine generic configurations improve rank but do not evade the
same-owner normalization theorem.

## 136. GraphCarry64 needs a valuation-carry quotient

On the legal 32-step block at `B=205`, two integral graph inputs congruent
modulo 32 have different GraphCarry target projections modulo 32.  The actual
target on this block needs input precision modulo 64, and the full output
graph needs modulo 128.  Thus even the projectively normalized graph is not
a closed fixed-modulus state.

The normalized Smith slopes of the block are
`(-108,-41,-4,0,0,0,2,4,53,94)`.  Equality of the fourth and fifth slopes
rules out the standard strict `Gr(4,10)` contraction.  The remaining exact
target is an invariant valuation-carry quotient of the multiplicity-three
zero-slope sector; `GraphCarry64` and `TwoLift64` remain unproved.

## 137. Rank-two strict positivity requires a discriminant rebate

For an integral rank-two owner form `q3` of discriminant `D` and an integral
comparison `c` of index `I`, the pullback has determinant `I^2 D`.  Therefore
its least eigenvalue is at most `I sqrt(D)`.  If the complete squared return
cost is at least this determinant-line quantity, strict surplus is
impossible.

In particular, a unimodular owner with ordinary index-charged return reaches
at most the critical bound, and a unimodular owner plus comparison has least
eigenvalue at most one.  This is a conditional cost theorem, not a universal
no-go: a successful nonunimodular arithmetic height must prove a canonical
all-place normalization with cost strictly below `I sqrt(D)` and identify
the exact source of that discriminant rebate.

## 138. Canonical toric adelic translation has zero label Hessian

For `P1 x P2` with `O(A,B)`, the exact polytope moments show that the roof
correction from the rational torus translation `(2^r,3^s,1)` cancels
pointwise across infinity, 2 and 3 by the product formula.  Its global label
Hessian is therefore the zero matrix for every integral polarization.
Deligne pairing repackages the same principal/base null class and does not
remove this cancellation.

The arithmetic Hodge index theorem can produce an SPD energy after choosing
two independent nonconstant toric model potentials at finite places.  But
their profiles, breakpoints and integer amplitudes are additional data, and
their finite-place `log(2),log(3)` costs are explicit.  The Kummer labels do
not canonically select those potentials.  Thus toric Arakelov positivity
exists only after changing the typed owner; it does not supply the required
canonical discriminant rebate or theta/Roy attachment.

## 139. Lorentzian and Chow positivity pay the same discriminant

The minimal Lorentzian cubic `XY(X+Y)` has apolar Hilbert vector
`(1,2,2,1)` and a genuine geometric realization on `SL3/B`.  For an integral
ample class `(a,b)`, the Lefschetz return has Smith factors
`(1,D)`, `D=a^2+ab+b^2`.  Its raw Hessian has signature `(1,1)` and the
degree-one primitive space has rank one.

After the Hodge--Riemann sign correction, the positive metric has determinant
`D`, so metric volume divided by integral return is `1/sqrt(D)<=1/sqrt(3)`.
The `U(3,4)` matroid lift only adds a factor two that is exactly repaid by
the grouping covolume.  Lorentzian, AHK and Timorin theory therefore certify
positivity within the same intersection owner but supply neither a Kummer
attachment nor an independently normalized arithmetic form.

## 140. `log(2)log(3)` irrationality is not an available input

The six exponentials theorem applied to rows `log(2),log(3)` and columns
`1,log(2),log(3)` only forces at least one of
`exp(log(2)^2)`, `exp(log(2)log(3))`, `exp(log(3)^2)` to be transcendental.
If the product were a nonzero rational `r`, then `exp(r)` would already be
transcendental by Lindemann--Weierstrass, so the theorem's conclusion would
be satisfied rather than contradicted.

Current arithmetic-holonomy results prove irrationality for other nearby
products of logarithms but explicitly leave `log(2)log(3)` open.  The known
irrationality and transcendence of the quotient `log(2)/log(3)` must not be
confused with the product.  Consequently product irrationality cannot be
used as a premise anywhere in the Schanuel assembly.

## 141. Elliptic positivity cannot functorially receive the Kummer labels

The generalized Jacobian of the three-pointed projective line is `G_m^2`, so
it preserves `log(2),log(3)` but has no abelian part; its Cartier-dual
Poincare pairing is hyperbolic of signature `(2,2)`.  Conversely an elliptic
curve has a positive Neron--Tate form, but every algebraic group morphism
between `G_m` and an elliptic curve in either direction is zero.  Arbitrarily
renaming two independent elliptic points as the units is not a same-object
comparison.

At one Tate place the lifted tropical Gram is an outer product and has rank
at most one.  The complementary matrices at 2 and 3 arise from two different
local Tate hosts; their formal sum is not one global owner, and quotienting
by `q^Z` loses the ordinary logarithm modulo `log(q)`.  Existing
semiabelian, generalized-Jacobian and Neron height theories therefore do not
supply the required polarized Kummer bridge.

## 142. p-adic heights require the same missing self-dual object

Nekovar heights pair `H1_f(V)` with `H1_f(V^*(1))`.  Directly on Tate graded
pieces this pairs `Qp(1)` with `Qp(0)`, not with the required `Qp(2)` weight-
three dual.  The unique type repair is first to construct
`M ~= M^*(3)` and then take `V=M(-1)`; a symmetric cohomological height also
requires an alternating coefficient polarization.  Neither datum currently
exists.

At one good prime the two Kummer labels localize through the single row
`(log_p(2),log_p(3))`, so the local Gram determinant is zero.  Global idelic
rows recover rank two but their linear sum vanishes by reciprocity; Gram
squaring them is not a Nekovar height.  Syntomic regulators can test a
separately constructed weight-three class, but provide no real SPD order and
do not close the saturated `p=2,3` Lie-lattice return.

## 143. The T2 carry state is nonlinear with an unbounded exact counter

For `B=64n+13`, the unique unbounded denominator contribution in the final
32 regular layers has exact counter
`nu(n)=6+v2(192n^2+423n+233)`.  Its polynomial has an odd derivative and a
simple 2-adic root, so the counter is unbounded by Hensel lifting.

On the legal `B=205` block, two first-carry digits that are separately
invisible change the selected output when inserted together.  Therefore no
linear quotient of the first carry layer with linear readout can close the
ambient graph dynamics.  The correct next object is `NonlinearCarry64`: an
actual-orbit state retaining quadratic graph-chart interactions together
with `nu(n)`.  `GraphCarry64` remains open.

## 144. Ronkin curvature works analytically; rank-two ownership needs six terms

The trinomial Ronkin function has an exact SPD `A2` Hessian in the two log-
coefficient directions.  A nonsingular four-term three-variable point
`1+2X+3Y+Z` also has a positive Hessian with parameter eigenvalues
`0.0308479...` and `1.1413206...`.  Thus Mahler/Ronkin curvature is a genuine
rank-two analytic mechanism, not another indefinite cubic Hessian.

However, a support with `m` terms and affine rank `n` has coefficient-moduli
dimension at most `m-(n+1)`.  Triangles and tetrahedra have dimension zero;
the symmetric weight-three value `m(1+X+Y+Z)=7 zeta(3)/(2 pi^2)` also lies on
a contour where its diagonal Hessian diverges logarithmically.  A
three-variable rank-two coefficient owner needs at least six monomials.  No
six-term integral weight-three regulator packet, fixed-field arithmetic jet
or theta/Roy attachment is yet constructed.

## 145. Arithmetic holonomy does not yet reach `log(2)log(3)`

The direct Apery parameters `(a,b)=(3,2)` encode the product exactly, but
their near-diagonal error is `1/2`.  The exact two-puncture log radius
`0.761533...` and even an elementary upper bound `1.459883...` lie below the
denominator exponent `4` and the full CDT threshold `4.253826...`.

Finite even ramification cannot repair this: the relevant `R4` monodromy is
nontrivial logarithmic unipotent with local exponents `(0,0,1,2)`, so no
finite power kills it.  High radical lifts can enter the `3e-6` window at the
principal embedding, but canonical rational trace introduces fixed conjugate
logarithmic punctures and loses the conformal gain.  A place-asymmetric slope
theorem, charge-cancelling local system or joint independence of three
quadratic logarithm forms remains open.

## 146. A minimal six-term circuit lattice attaches the labels at index one

The support `(0,e1,e2,e3,e1+e2,e1+e3)` has a saturated rank-two affine
relation lattice generated by its two parallelogram circuits.  For
`1+X+Y+Z+2XY+3XZ`, the circuit monomials are exactly `2` and `3`; the prime-
exponent comparison matrix is `I_2`.  Hence a six-term coefficient quotient
can carry `(log(2),log(3))` without an auxiliary prime, finite quotient or
comparison discriminant.

This closes only the integral attachment problem.  Finiteness and positivity
of that polynomial's coefficient Hessian, a motivic height owner and a
theta/Roy return are not inferred from the circuit calculation.

## 147. Six-term coefficient Mahler curvature is rigorously SPD

The integral family
`16+X-2^s X^-1+Y-3^t Y^-1+Z` has affine-rank-three support and two saturated
circuit parameters.  A uniform torus gap of at least eight permits an exact
constant-term expansion.  At all four points `2^s in {1,2}` and
`3^t in {1,3}`, rational partial sums through order ten plus an explicit
absolute tail bound prove that the circuit log-coefficient Mahler Hessian is
positive definite.  After the `(s log 2,t log 3)` substitution its least
eigenvalue lies between `0.00171...` and `0.00349...` in these tests.

This is the first strict rank-two analytic form on genuine six-term
coefficient moduli in the ledger.  It is not the spatial Ronkin Hessian: the
origin lies in an amoeba-complement component, so that Hessian is zero.  The
family still lacks boundary-tempered extension, an integral weight-three
height comparison, all-place normalization and a theta/Roy attachment.

## 148. One higher normal function may have rank-two variation, but needs completion

It is not necessary in principle to exhibit two unrelated motivic symbols in
each fiber.  One global admissible higher normal function can have a rank-two
infinitesimal invariant on the two-dimensional circuit base.  This is the
correct possible interpretation of the Mahler Hessian.

The type calculation remains decisive.  The coordinate symbol lies in
`H_M^3(V,Q(3))`; its Deligne extension kernel is `H^2(V)(3)`, of weight `-4`.
The ordinary positive biextension-line theorem is for weight `-1` and does
not apply directly.  A usable construction must functorially add the missing
rank-two weight `-2` dual layer and weight `-6` endpoint, producing the full
`(1,2,2,1)` self-dual object, then identify its higher height with the
certified Hessian.

## 149. Canonical Kummer character descent cannot cancel the CDT conjugates

For any nontrivial transitive Kummer orbit, a rational scalar residue vector
is constant on the orbit.  The vector retaining only the principal embedding
is therefore not Galois invariant.  Rational one-dimensional characters have
only `+1,-1` values and vanish nowhere; a nontrivial intermediate trace is
supported on an entire subgroup orbit.  Neither construction can keep the
principal `R4` charge while killing every nonprincipal tagged residue.

For the high-root pair `(2660,4216)`, the formal orbit has order `11214560`;
all four rational characters are nonzero on the explicit bad conjugate.  The
canonical character/trace escape is closed.  Only a new geometric local
system proving exact puncture collisions with opposite residues, or a place-
asymmetric slope theorem avoiding rational scalar trace, remains open.

## 150. Actual-orbit carry nonlinearity reduces to `ProjectedCarry128`

On the actual cap-generated boundary, the first two carry layers are
`c1=(h6-h5)/32` and `c2=(h7-h6)/64`.  At `B=269`, an integral legal face in
the two first-carry coordinates `(0,5)` has a nonzero quadratic Boolean ANF
coefficient, including a selected target bit.  The corresponding legal
coefficients vanish at `B=141,205`, so there is no block-independent linear
first-carry template.

For `n=2,...,9,17`, the selected GraphCarry readout computed from `H mod 128`
is correct; `H mod 64` already fails at `n=2,4,8`.  The stress point `n=17`
has raw counter `nu=12` but still passes modulo 128, showing that raw
unbounded valuation and projected readout precision can separate.  This is
finite evidence, not closure.  The next exact theorem is `ProjectedCarry128`:
prove cancellation of the `nu(n)` factor in the two selected states and
closure of their 64-step transition modulo 128.

## 151. Direct six-term Mahler height has zero asymptotic slope rebate

For a Laurent polynomial with at most six monomials, the bounded-monomial
Mahler theorem gives `H/16 <= M <= 6H`, where `H` is coefficient height and
`M` is multiplicative Mahler measure.  Thus logarithmic Mahler measure and
log coefficient height differ by `O(1)` uniformly in exponents and
coefficients.

Along the arithmetic rays with coefficients `2^(Ns),3^(Nt)`, both normalized
heights tend to `max(s log 2,t log 3)`.  The certified local SPD Hessian is
therefore compatible with zero direct asymptotic height rebate.  It can enter
proof assembly only after identification with a different four-step higher
height whose return is not the already-paid coefficient-height slope.

## 152. Multiplicative Euler jets remove the growing-field obstruction

Write the six-term family over `Z[a^+-1,b^+-1]` and set `a=1+T,b=1+U`.
The exact target `(a,b)=(2,3)` is the rational base point `(T,U)=(1,2)`.
Its two log directions are the Euler derivations `a partial_a,b partial_b`,
with identity circuit comparison.

For every order `q`, the operators `binom(a partial_a,q)` and
`binom(b partial_b,q)` act integrally on every Laurent monomial because their
eigenvalues are generalized integer binomial coefficients.  Thus all-order
fixed-field multiplicative jets exist without adjoining `2^(1/q)` or
`3^(1/q)`.  The remaining denominator problem is downstream: construct an
integral admissible Gauss--Manin/regulator return, not a dense S-unit sample.

## 153. The certified six-term Hessian is a Jensen boundary weight drop

The support `(0,+-e1,+-e2,e3)` is a lattice pyramid: both circuits lie
entirely in its five-point two-dimensional base.  Writing
`P=Q(X,Y)+Z`, the certified chamber has `|Q|>=9>1`, so Jensen gives the exact
identity `m3(P)=m2(Q)`.  Every entry of the SPD parameter Hessian is therefore
inherited from a two-variable boundary period.

Motivically, the closure at `Z=0` is `Q=0` and the tame residue of
`{X,Y,Z}` is `{X,Y}`.  Without a temperedness/torsion theorem the coordinate
symbol is not an unramified weight-three class.  A replacement six-term
family must be nonpyramidal, avoid Jensen elimination and close every boundary
residue while retaining its SPD circuit form.

## 154. Twist duality is typed, but the old real Hessian has zero Levi form

For a projective surface, cup product correctly pairs
`H^2(2) tensor H^2(3)` into `Q(3)`, and an extension plus its `Q(3)`-dual is
formally self-dual.  Its natural alternating form has zero quadratic form and
the symmetric cross form is hyperbolic; neither is SPD.  The actual affine
fiber of the old pyramid family is `(G_m)^2\C`, whose `H^2` has an elliptic
weight-three rank-two part and a weight-four rank-four boundary part, not a
pure weight-two group.

Moreover, in the zero-free coefficient chamber the Mahler measure is the
real part of a holomorphic constant-term series.  Its full real Hessian is
`diag(H,-H)` and its complex Levi form is zero.  Thus the positive real slice
cannot equal positive biextension curvature.  The natural surviving old-
family object is a non-Tate elliptic three-weight candidate of weights
`0,-3,-6`, with boundary correction and height still open.

## 155. A nonpyramidal interior-tempered six-term SPD candidate exists

There is a genuine three-dimensional replacement with four tetrahedron
vertices and two strict interior monomials.  Its normalized volume is seven;
all vertex coefficients are roots of unity, so every edge is cyclotomic and
every facet tame residue is rationally Steinberg-zero.  It is not a lattice
pyramid and cannot undergo the old width-one Jensen reduction.

An exact constant-term computation through order 30 with geometric
derivative tails proves its two circuit coefficient-log Hessian SPD at all
four `(a,b) in {1,2}x{1,3}` points.  The first full-rank term occurs at order
seven.  This is the first ledger candidate simultaneously passing genuine
three-dimensionality, rational boundary extension and analytic rank-two
positivity.

The costs are exact.  Its circuit comparison matrix is
`[[-2,1],[1,3]]` of index seven, and index seven is minimal for two strict
interior points in a six-term three-variable simplex.  At the target its
primitive toric discriminant is
`9025567713591=3*11*13*1249*16844371`.  No cancellation of the auxiliary
Gauss--Manin primes, integral boundary torsion, higher-height comparison or
theta/Roy return is yet proved.

## 156. The two interior monomials index a rank-two holomorphic Hodge bundle

The volume-seven simplex has age spectrum `(0,1,1,2,2,3,3)` and Ehrhart
`h*=(1,2,2,2)`.  Its two age-one classes are exactly the two strict interior
points.  For a nondegenerate toric compactification they index two residue
forms, so `h^(2,0)=2`; the two variable interior coefficients align with the
complete rank-two holomorphic-form bundle.

This is a genuine geometric ownership signal, but not a rank-two rational
flat subsystem.  The integral owner is the full primitive `H^2` lattice with
its conjugate and possible `(1,1)` directions.  The saturated circuit-to-
Gauss--Manin comparison, positive arithmetic Hodge normalization and
all-place return remain open.

## 157. Ambient `ProjectedCarry128` is refuted after scalar cancellation

The unbounded `q_-(e)` valuation is a common scalar denominator of the regular
transfer and cancels identically in the projective graph action for every
parameter.  It can still reappear through degeneration of the fraction-free
top block, so this does not prove precision closure.

At the legal `B=205` chart, an exact integral perturbation invisible to both
selected input projections changes their output.  Even complete graph inputs
congruent modulo 128 can have different projected outputs modulo 128.
Moreover `[X,T^-1 X]` already has rank four and determinant valuation `-2`,
so the first inverse-direction closure restores the full top space and loses
two bits.  Only a special recurrence restricted to the one-parameter cap
orbit can still evade this ambient no-go.

## 158. Auxiliary GM primes are genuine nodes but absent from the CT coefficients

The interior candidate's affine relation lattice is already saturated, with
GKZ boxes `d3*dq-dp^2` and `dp*dq^3-d0*d1*d2*d3`.  At each of
`11,13,1249,16844371` the target fiber has one ordinary toric node and crosses
the discriminant transversally.  These primes are genuine bad reduction of
the full Gauss--Manin system, not apparent singularities removable by a
primitive-lattice change.

The selected dominant-monomial constant-term branch is more favorable:
every finite Euler jet has termwise coefficients in `Z[1/2]`, so none of the
four odd primes is forced by this complex period expansion.  This does not
give p-adic convergence at the nodal primes or prove zero vanishing-cycle
pairing.  Facet non-torsion residues are Steinberg-zero and the remaining
root-of-unity residue has exponent at most two, yielding boundary extension
only after inverting two.  The exact next gate is class-specific vanishing-
cycle cancellation plus log-crystalline return.

## 159. The coordinate symbol has zero local singularity at every auxiliary node

For the one supplied motivic class `xi={X,Y,Z}`, all four auxiliary nodes
lie inside the algebraic torus: the exact reductions of `X,Y,Z` are nonzero
at `11,13,1249,16844371`.  On the exceptional divisor of a nodal resolution
their three orders are therefore zero, and the Milnor tame formula gives
`partial_E{X,Y,Z}=0` integrally.  The corresponding motivic
Picard--Lefschetz singularity invariant is zero at each node; these odd
primes impose no local tame localization cost on this particular class.

This does not remove the nodes from the full Gauss--Manin system, whose
vanishing monodromy remains nonzero.  Only one independent class has been
defined, and zero tame boundary does not construct an integral
log-crystalline/syntomic comparison.  The rank-two owner, second class,
semistable regulator return and theta/Roy attachment remain open.

## 160. Rational syntomic comparison is not an integral return

The correct local framework is semistable log-syntomic cohomology together
with the Hyodo--Kato `(phi,N)` module and de Rham filtration.  Abstract
existence of that rational comparison does not provide an integral stable
lattice, its index, or compatibility with the arithmetic height and actual
theta/CommonRoy lattice.  The `Z[1/2]` complex constant-term expansion also
does not determine these p-adic data.

Assembly now requires an explicit semistable model and one common return
record at each auxiliary prime: the extended motivic class, integral
log-crystalline lattice, syntomic regulator comparison, all indices, height
normalization and based theta map.  Zero exceptional tame residue supplies
only one part of this record for one class.  The all-place integral return
therefore remains open.

## 161. The single-fiber optimum is `A=8`, but index seven still dominates

At `b=3` the zero-free condition only requires `A>7`, so the smallest
positive `{2,3}`-unit is `A=8`; the earlier `A=32` served a four-fiber
uniform audit and is not the optimum target.  The sixteen vertex sign choices
reduce to four circuit-sign orbits, with exactly one SPD orbit.  Exact
rational constant terms through order 200 plus tails give
`lambda_min=8.00113e-5` and `lambda_max=0.11340447`, improving the former by
about `10425` over `A=32`.

The improvement does not cross the integral comparison threshold.  Even the
most favorable determinant bound after the unavoidable circuit index is
`sqrt(det H)/7=4.30321e-4<1`.  An exact enumeration of all 112 distinct
`A=2^i3^j>7` with `i<=12,j<=8` makes `A=8` the determinant maximum and finds
no index-seven strict gain or `{2,3}`-smooth discriminant.  This is a bounded
enumeration, not an all-exponent theorem.

The optimized discriminant is `874628343=3^2*97180927`.  The previous
class-specific node calculation at `11,13,1249,16844371` belongs to the
`A=32` fiber and cannot be transferred formally.  The `A=8` semistable and
coordinate-symbol local analysis at `3` and `97180927` is resolved in the
next audit, while the integral comparison remains open.

## 162. Elementary Laurent symbols cannot supply the second owner

Multilinearity gives
`{X^u,X^v,X^w}=det(u,v,w){X,Y,Z}`, so every pure Laurent triple lies in the
same rational rank-one direction.  Adding exactly one rational constant
produces a component in `Q^* tensor Lambda^2 M`; contraction with the four
primitive facet normals is injective, so every nonzero such component has a
nonzero toric boundary residue.  Components with two base constants factor
through `K_2^M(Q) tensor Q=0`, while pure base classes have no two-parameter
Hessian.

Thus neither a new monomial basis nor decorating it by `2,3` constructs the
second class.  This is only a no-go for decomposable Laurent-unit symbols:
nondecomposable higher-Chow, `1-f`, relative-family or GKZ/polylogarithmic
cycles remain unconstructed and unexcluded.  At the old `A=32` auxiliary
nodes every Laurent-unit entry is a unit and hence has zero exceptional tame
boundary; the obstruction found here is the toric compactification boundary.

## 163. The optimized fiber has zero symbol tame cost but tangential `p=3` reduction

For `A=8,b=3`, the prime `97180927` gives one transverse ordinary torus node.
The prime `3` also gives exactly one ordinary special-fiber node, but the
arithmetic section meets the smooth discriminant with multiplicity two:
`v_3(Delta)=2`.  Hence the original `Z_3` total space is not already a
transverse semistable model and still requires a resolution/log comparison.

At both nodes the exact coordinates `X,Y,Z` are units.  Their pullbacks
remain units on every exceptional divisor, so
`partial_E{X,Y,Z}=0` and the local motivic Picard--Lefschetz singularity of
the existing coordinate class vanishes at both optimized bad primes.  The
proper Newton faces do not depend on `A`, so the earlier boundary result also
persists: non-torsion facet residue zero and residual exponent dividing two.
What remains is the integral log-crystalline/syntomic return, especially at
the multiplicity-two prime `3`, and a second independent class.

## 164. Doran--Kerr validates the method but does not create a second class

The toric K-theory construction of Doran--Kerr rigorously connects a
tempered coordinate symbol to a completed motivic class and a constant-term
regulator period.  This supports the one-class interpretation of the current
Mahler series.  Their main construction, however, completes the single
coordinate symbol in a one-parameter anticanonical pencil attached to a
reflexive polytope.

Our simplex has two strict interior points and nonpalindromic
`h*=(1,2,2,2)`, hence is not reflexive and is outside that direct theorem.
The paper does not turn two coefficient derivatives into two classes.
Adapting its localization method would still require a new literal cycle,
Gersten closure and regulator independence; it cannot close the second-owner
gate by citation alone.

## 165. The tangential prime-three node has an explicit strict semistable blow-up

Hensel lifting the critical equations at `A=8,b=3` gives a unique critical
section with critical value `9 epsilon`, `epsilon=2 mod 3`.  The unimodular
Hessian and formal Morse lemma identify the completed local equation as
`uv+alpha*w^2+9*epsilon=0`, with `alpha=2 mod 3`.  Blowing up
`(u,v,w,3)` gives a regular strict semistable model: the resolved old
component and a smooth exceptional quadric both have multiplicity one and
meet transversely in a smooth conic.

The ordinary surface-node monodromy is a reflection, so the double
arithmetic contact gives `T0^2=1` and `N=0` on the local vanishing summand;
it is not a nonzero doubled nilpotent.  The coordinate functions remain
units on the blow-up, closing the local log-Milnor extension and all new tame
residues for `{X,Y,Z}`.  The global toric log model and the integral
weight-three comparison at `p=r=3` remain open: Frobenius, Nygaard,
Hyodo--Kato lattice, torsion and period normalization have not been computed.

## 166. The term-ratio GKZ/polylog sector has zero cohomology modulo `B3`

The first non-Laurent enlargement uses all thirty signed ratios of the six
terms in `B2(F) tensor F*`.  Keeping the arithmetic character lattice
`<2,3,X,Y,Z>`, each horizontal `1-f` divisor imposes `d wedge G=0`; its
kernel is the single direction `G=Qd`, exactly the boundary of `{f}_3`.
Exact incidence checks for all 435 block pairs show that distinct binomial
divisors share no curve on the surface, so the two GKZ relation vectors
cannot transfer boundary between blocks.

The resulting 150-dimensional chain space has closure rank 120, kernel
dimension 30 and `B3`-exact dimension 30.  Its quotient kernel is zero, so
this entire signed term-ratio/dilogarithm sector supplies neither a second
class nor a regulator direction.  This does not compute the full higher
Chow group.  The next honest search must include partial sums of at least
three terms, five-term Bloch relations or auxiliary curves, together with
their full Gersten incidence and regulator pairing.

## 167. Actual cap-orbit top normalization and low-rank difference both fail

Exact boundary frames at `B=141,205,269,333` isolate the one-parameter orbit
left open by the ambient counterexamples.  The adjacent canonical top-frame
comparisons have rational Smith spreads `324,534,751`; scalar multiplication
cannot change a spread, so they are not scalar multiples of `GL_4(Z_2)`
matrices.  The three exact graph differences `H_(n+1)-H_n` all have full
rank four, and `H_n mod 128` is not period one.

These results refute scalar-unit top normalization and every universal
rank-at-most-three first-difference repair.  They do not refute a nonlinear
moving-flag quotient: on all four certified blocks, the exact final 32-layer
maps still return the required selected residues.  Thus
`ActualOrbitProjectedCarry128` and `GraphCarry64` remain open, now confined
to a genuinely orbit-specific selected cocycle rather than a full graph or
fixed-frame recurrence.

## 168. The optimized Mahler Hessian has zero complex Levi form

In the chamber `|A|>|b|+4`, including `(8,3)`, the nonpyramidal Mahler
measure is the real part of a holomorphic constant-term function in
`u=log A,v=log b`.  Consequently its complex Levi form is zero.  At the real
target the certified SPD label Hessian `H` extends to the four-real-variable
Hessian `diag(H,-H)`, of signature `(2,2)`.

Thus the stronger `A=8` curvature still cannot itself be a positive
Hermitian/biextension curvature.  This obstruction is independent of the old
Jensen reduction.  A surviving terminal must construct an independently
normalized four-step higher height and prove an explicit lower comparison
with `H`; equality with Mahler measure or a direct Chern-curvature reading is
unavailable.

## 169. The prime-three node block is integral; the global Nygaard saturation is not

Over the unramified quadratic splitting field, the exceptional divisor
weight chain is
`Z_3 -> Z_3^3 -> Z_3` with maps `(1,1,1)^t` and `(-2,1,1)`.  Its middle
homology is the torsion-free line generated by the difference of the two
quadric rulings, with norm `-2`, Frobenius `-3` and `N=0`.  The third
Nygaard source is `9Z_3 h`; the local syntomic differential is `[10]`, a
3-adic unit.  Thus the node correction itself contributes no 3-torsion or
hidden Hyodo--Kato index.

The remaining integral defect is global and explicit.  At `p=r=3`, a naive
PD generator `gamma_3(x)` with `phi(x)=3u` satisfies
`phi(gamma_3(x))/27=u^3/6`, of valuation `-1`.  The saturated divided-
Frobenius source has inclusion matrix `[3]` and cokernel `F_3`.  Rational
syntomic comparison erases this quotient.  Assembly must compute the global
prismatic Nygaard matrix `D_syn=iota-phi_3` and the coordinate of
`reg_syn{X,Y,Z}` in its saturated lattice; zero tame residue does not decide
that coordinate.

## 170. The coordinate symbol has no mod-three logarithmic Gersten obstruction

Each special-fibre component is a surface over a perfect finite field, so
its function field has p-rank two and `Omega^3=0`.  Bloch--Gabber--Kato then
gives `K_3^M/3=0` at every component generic point.  Thus
`dlog X wedge dlog Y wedge dlog Z=0` modulo three.  Exceptional/crossing
residues are zero, and the remaining toric-facet residue has exponent two,
so the full logarithmic Gersten class has no 3-primary residue obstruction.

This argument alone does not determine the coordinate of the symbol in the
source-side `F_3` Nygaard saturation quotient: a nontrivial Bockstein can map
to zero differential symbol.  Section 172 resolves that coordinate instead
by the integral multiplicative Kummer construction.

## 171. A bare moving Plucker flag does not close the actual carry

On the exact blocks `B=205,269,333,397`, the normalized Schur inverse-plane
Plucker vector is constant modulo 16, but its four modulo-32 lifts are all
different.  In particular two consecutive inputs with the same mod-16 flag
lead to different next mod-32 flags.  Hence no naked transition
`flag mod 16 -> next flag mod 32` exists on the actual orbit.

The inverse-direction closure has rank four throughout this window, so the
stable two-plane alone is not a dimension reduction.  Positively,
`H_B[x_s,x_t] mod 32` is constant on four blocks and the final selected
readout is correct on all five tested blocks.  These are bounded exact facts,
not an all-`n` theorem.  A viable `MovingFlagCarry32` must retain the missing
lift/carry bits or prove the selected congruence directly for every
`B=64n+13`.

## 172. Multiplicative Nygaard filtration removes the symbol's index-three defect

Each of `X,Y,Z` defines an integral weight-one Kummer/syntomic Chern class.
The multiplicative Nygaard filtration sends their triple cup product
canonically into `N^{>=3}`.  Product compatibility identifies this class
with `reg_syn{X,Y,Z}`.  Therefore its coordinate in the specific naive-PD
quotient `F^3_naive/N^{>=3}=F_3` is zero.  This conclusion uses the integral
cup-product representative, not the vanishing BGK differential symbol.

The same integral product gives a mod-nine lift, so its coefficient
Bockstein modulo three is zero.  Independently, the toric Frobenius defect
`(phi(P)-P^3)/3` has zero remainder in the saturated logarithmic Jacobian
algebra, killing the first conormal candidate.  The possible index-three
cost from Section 169 therefore does not hit this decomposable coordinate
class.  Full global primitivity/nonvanishing, all remaining Nygaard Smith
factors, period-lattice comparison and a second motivic class remain open.

## 173. Boolean partial sums do not create the second weight-three owner

The complete finite Boolean partial-sum alphabet has 25 horizontal letters
and 1,710 Bloch arguments after full symmetry closure.  All internal
five-term relations give a 90-dimensional `B2` quotient, hence a
2,700-dimensional weight-three middle term.  Exact rank certificates give
right-boundary rank 2,195 and `B3`-image rank 505.  Since
`2195+505=2700`, its middle cohomology is zero: this sector contains neither
a second motivic class nor a second regulator direction.

This separates two roles that must not be conflated.  Multi-level theta or
jet lifting deepens vanishing along an already owned direction; it is a
vertical multiplicity amplifier.  In a two-class implementation, Schanuel
assembly would still need a second non-boundary owner, which theta lifting
cannot manufacture.  Section 174 supplies the distinct one-class
alternative: the coordinate normal function itself has a rank-two
Gauss--Manin derivative.  Non-Boolean partial sums, the 237 auxiliary
zero-dimensional incidences, relative blow-up cycles and genuinely
log-syntomic classes remain possible sources of a second class, but are no
longer mandatory merely to obtain rational rank two.

## 174. One coordinate normal function has rank-two infinitesimal variation

Doran--Kerr Lemma 4.17 applies after pullback to every analytic curve in the
two-parameter base.  For a toric hypersurface whose variable interior
coefficients are `beta_j`, it gives

```text
nabla AJ({X,Y,Z}) = sum_j d beta_j tensor [omega_j],
```

where the interior-monomial residues `omega_j` form a basis of the
holomorphic top forms.  Here `beta_p=A`, `beta_q=b`, and `p,q` are precisely
the two strict interior points.  In logarithmic coordinates at `(A,b)=(8,3)`
the derivative matrix is `diag(8,3)`, hence has rank two.  The primitive
circuit comparison has determinant `-7`, so it preserves rational rank and
retains the already recorded index-seven integral cost.

This proves the one-class rank-two infinitesimal-owner alternative and
removes the logical requirement for a second unrelated fiber class.  It
does not yet supply a rank-two integral self-dual height owner: saturation,
the positive higher-height comparison, remaining Nygaard/period factors,
all-place costs and the same-object theta/CommonRoy attachment remain open.

## 175. The top symmetric theta layer has exact all-order Smith data

Combining the target derivative `diag(8,3)` with the primitive circuit matrix
gives

```text
C=[[-16,8],[3,9]],  SNF(C)=(1,168).
```

For every `h>=0`, functoriality of integral symmetric powers and the Smith
form of `C` prove

```text
SNF(Sym^h C)=(1,168,...,168^h),
rank Sym^h C=h+1,
|det Sym^h C|=168^(h(h+1)/2).
```

Thus the highest symmetric layer realizes linear simulated multiplicity with
quadratic log-index.  At `h=N^(33/50+o(1))` its exponent is `33/25`, below
the height exponent `27/20` by `3/100`.  Keeping all layers through `h`
would instead have cubic index and exponent `99/50`, so it is excluded.

This is a theorem for the principal symbol of a genuine symmetric tensor
owner, not for ordinary derivatives inside the fixed finite-rank
Gauss--Manin system.  The integral motivic/syntomic symmetric realization
and its top-layer CommonRoy evaluation identity remain open.

## 176. The explicit relative blow-up contributes no second rational class

The family contains the degree-two multisection

```text
Y=-4, Z=-3/4,
2187X^2-48(1+A+3b)X+64=0.
```

At `(8,3)` it is etale and splits at `X=8/81,8/27`.  Blowing up this centre
adds `H_M^1(C,Q(2))` to weight three; on the target fiber this is two copies
of `H_M^1(Q,Q(2))`, whose rational rank is zero.  The minimal exceptional
Bloch candidate, all exceptional-only pushforwards, and their original
period projections are therefore zero.  The prime-three semistable blow-up
is an isomorphism after inverting three and likewise creates no generic
class.  Mixed cycles with nonzero pushforward are not excluded, but no
exceptional divisor supplies a free second owner.

## 177. The resolved surface has a full transcendental owner of rank four to six

The Newton fan is a `(Z/7)^2` quotient of `P^3`, and the optimized surface is
the quotient of the explicit degree-seven surface

```text
-u0^7-u1^7+u2^7-u3^7
 +8u0u1u2u3^4+3u0^2u1^2u2^2u3=0.
```

Resolving its three `1/7(1,5)` and three `1/7(1,6)` points gives
`pg=2,q=0,c2=36,K^2=0,h11=30,b2=34`.  The 27 exceptional curves and a
polarization imply `28<=rho<=30`, hence the transcendental rank is in
`[4,6]`.  The exceptional discriminant is `7^6`, so this resolution block
is unimodular at three and the group-averaging projector is 3-integral.

This also corrects a weight trap: known indecomposable `CH^2(S,1)` classes
and Suslin `K3^ind` have weight two and do not directly supply
`CH^3(S,3)`.  Their cup product with a base unit has motivic degree four,
not three.

## 178. Full H2 supplies the correctly typed self-dual realization

Put `L_B=H^2(S(C),Z)/torsion`.  Poincare duality makes this rank-34 lattice
self-dual.  The coordinate-symbol extension and its `Z(3)`-dual therefore
have graded ranks `(1,34,34,1)` and perfect middle pairing
`L_B(3) tensor L_B(2) -> Z(3)`, at least over `Z[1/2]` where the boundary
completion is available.  The rank-two normal-function derivative lands in
`F^2 L_B,C`; Hodge--Riemann gives a canonical positive Hermitian Gram form
on its image.

This closes the former type/capacity obstruction without selecting a
rank-two flat subsystem.  The Hodge Gram is still only an archimedean fiber
metric, not an adelic height or independent product-formula gain.  The
prime-two completion, normalized lower bound, local height terms and
same-owner CommonRoy map remain open.

## 179. The coordinate class factors through an explicit elliptic K2 owner

On the degree-seven cover set `t=xyz`, `U=x^7`, `V=y^7`.  The surface has the
elliptic fibration

```text
UV(U+V+1-8t-3t^2)=t^7,
Y^2+(1-8t-3t^2)XY+t^7Y=X^3.
```

Its fibers are `I_21`, `IV*`, and seven `I_1`; their Euler numbers sum to
36.  The trivial elliptic lattice has rank 28, so Shioda--Tate gives
Mordell--Weil rank in `[0,2]`.  The visible `(0,0)` section has order three
and zero Neron--Tate height.

The raw fiber symbol has flex residues
`partial{U,V}=(t^7,t^-7,1)`, while
`partial{t,U/V}=(t^-3,t^3,1)`.  Consequently

```text
eta=3{U,V}+7{t,U/V}
```

is an integral unramified `K2` class on the generic elliptic fiber.  Over
`Z[1/2]` it satisfies

```text
eta cup {t}=147{x,y,z}.
```

This gives a literal polarized odd-weight middle owner `R^1 pi_*Z` for the
coordinate `K3` class.  The next height problem is no longer abstract:
extend `eta` over `I_21+IV*+7I_1`, compute its dual elliptic normal function
and local heights, and attach the resulting adelic object to the top
symmetric theta layer.

## 180. The elliptic owner is a level-three Eisenstein symbol

After `X=c^2x`, `Y=c^3y`, and `z=t^7/c^3`, the generic fiber becomes

```text
y^2+xy+zy=x^3,
j(z)=(1-24z)^3/(z^3(1-27z)).
```

This is the universal `Gamma_1(3)` Tate form with the order-three point
`P=(0,0)`.  In the two-coefficient family `c=1-At-bt^2`, the logarithmic
derivatives of the modular map are `3t/c` and `3t^2/c`, which are linearly
independent.  The divisor diamond of `{U,V}` is `(-3,6,-3)` on
`(O,P,-P)`, so the indecomposable regulator component of
`eta=3{U,V}+7{t,U/V}` is `27 D_E(P)`; the correction term has zero diamond.

This identifies the nonzero regulator as the pullback of the classical
level-three Eisenstein normal function and explains the two-parameter rank.
It does not give a positive Neron--Tate height: `P` is torsion and its point
height is exactly zero.  The remaining positive object must be the
biextension height of the Eisenstein normal function paired with its dual,
including vertical admissibility and all local terms.

## 181. The first non-Boolean GKZ box sector has no actual second class

The canonical box ratios reduce to

```text
x=(3W^2-1)/(16W),  y=(9W+8)/(3W+8).
```

Their normalized 30-letter five-term closure has `B2` dimension four and
weight-three dimensions `40 -> 30`, with `B3` image rank ten.  Hence its
middle cohomology is zero.  The complete signed 84-letter hull has five
finite-alphabet formal survivors, but all eight horizontal residue fields
are totally real.  Suslin--Borel rank zero, localization, and the
projective-bundle formula put every survivor in the zero rational group
`H^2(P1_Q,Q(3))`.  Relations outside the finite hull therefore kill all
five.

Thus this first non-Boolean extension supplies neither a second motivic
class nor a second regulator direction.  It is distinct from the nonzero
elliptic owner: the box variable is `W=YZ=t^7/U`, while `eta` lives on the
elliptic pencil over `t`.  Integral torsion in the box sector and the full
higher-Chow group remain uncomputed, but neither is needed for the already
proved one-class rational rank-two mechanism.

## 182. The elliptic K2 regulator has the exact non-Tate self-dual middle

For a smooth elliptic fiber,
`eta in H_M^2(E,Q(2))=CH^2(E,2)` has regulator in

```text
Ext^1_MHS(Q(0),H^1(E)(2)).
```

The middle `V=H^1(E)(2)` has rank two, weight `-3`, Hodge types
`(-1,-2),(-2,-1)`, and a unimodular alternating pairing
`V tensor V -> Q(3)`.  Hence `V=V^vee(3)` and the graded self-dual type is
`(Q(0),V,Q(3))`, with ranks `(1,2,1)` and weights `(0,-3,-6)`.

This bypasses the earlier no-go for a pure Hodge--Tate odd middle: the
elliptic middle is genuinely non-Tate.  It closes only the realization-type
obstruction.  The classical weight-minus-one Poincare biextension curvature
theorem does not automatically extend to this weight-minus-three regulator.

## 183. The explicit eta has a nonzero I21 vertical boundary

Resolving the three `xy=t^7` vertices at `t=0` gives the 21-component
`I_21` polygon.  On every component the tame symbol of `eta` is, up to a
two-primary sign, the seventh power of an oriented component coordinate.
Its rational localization boundary therefore has winding `+/-7`, not zero;
`eta` does not extend to the compact regular model, even rationally.

The level-three odd Eisenstein divisor space is one-dimensional.  Since
`B3(1/3)=1/27` and `B3(2/3)=-1/27`, its cusp-boundary map is injective.
The only boundary-zero level-three line is even and loses the detected odd
elliptic dilogarithm.  A logarithmically admissible normal function on the
punctured disk still exists, with this winding as its singularity.  Any
compact repair must leave the odd level-three sector and use a decomposable,
higher-level, regulator-kernel or non-Eisenstein generic-fiber class.

## 184. The remaining singular fibers have no odd-primary eta boundary

All seven residual discriminant roots are simple nonzero `I_1` fibers, and
their unique vertical generic points see `t,u,v` as units.  At infinity the
cubic base change

```text
s=r^3, x=r^4 X, y=r^6 Y
```

turns the `IV*` fiber into good reduction and sends the symbol to
`3{X,Y}` after exact cancellation of every `r` term.  Direct calculations
on the central component and the three `A2` quotient chains show zero tame
boundary in `K1(k(D)) tensor Z[1/2]` on all seven components.

Thus the vertical obstruction is localized at `I_21` away from two.  The
two-primary refinement at `IV*`, global motivic extension and local heights
remain open.

## 185. Existing Eisenstein heights do not supply the positive 2x2 terminal

At a fixed `t`, both coefficient directions factor through the single
modular parameter `z`, so any scalar modular Hermitian form pulls back to
an outer product and has rank at most one.  Integrating over `t` against a
positive density would be strictly positive because `3t/c` and `3t^2/c`
are independent, but no theorem identifies that integral with the height
of `eta` or supplies its finite terms.

More decisively, the 2026 Burgos Gil--Goswami--Pearlstein construction
applies to `p=q=n=2` on a curve but Proposition 5.20 makes its first height
zero because `p,q>dim(E)`.  Its second height has no proved positivity or
global all-place construction.  Higher arithmetic intersection supplies a
global height only on the zero-real-regulator domain, while `eta` was chosen
for its nonzero Eisenstein regulator.  The canonical positive `2x2`
arithmetic Gram therefore remains open.

## 186. A Hodge--Deligne integrated Gram is natural but not yet adelic

Let `F(t,A,b)=t^7/(1-At-bt^2)^3` be the modular map, `lambda` the Hodge
line on `X_1(3)`, and pair `F^*lambda` with the fixed `O(1)` polarization
on the marked `t`-line.  The Deligne curvature formula integrates the
pointwise modular outer product against the `O(1)` curvature.  On every
regular compact region containing two distinct `t` values, the resulting
coefficient Gram is strictly positive because `3t/c` and `3t^2/c` are
functionally independent.

The fixed vertical polarization is essential: the self-pairing of the
pulled-back Hodge curvature is zero because it comes from a one-dimensional
target.  This auxiliary pairing is not the Chow--Mumford line.  On the
affine parameter plane its algebraic Hodge line is the fixed `O_P1(3)` and
only the metric varies.  The naive projective homogenization has Deligne
class `O_P2(1)`, giving
`max(m log 2,n log 3)+O(1)` on `A=2^m,b=3^n`; its boundary has base loci, so
the canonical resolved degree is still open.  Every fixed resolution has
only linear logarithmic coefficient growth.  Cusp regularization, finite
metrics and identification with the height of `eta` remain unproved, and
there is no automatic strict Common--Roy gain.

## 187. No coordinate/base K2 correction cancels the I21 winding

Allow arbitrary symbols generated by `u,v,w` and functions in `Q(t)^*`.
Modulo `K2(Q(t))`, the three horizontal tame equations force every
unramified class to have the form

```text
kappa=s eta+beta,  beta in K2(Q(t)).
```

Indeed, after writing
`a{u,v}+{H(t),u}+{K(t),v}+beta`, the flex residues give
`K=H^-1` and `H^3=t^(7a)`, hence rationally `a=3s`, `H=t^(7s)`.
The base term has zero coefficient Gauss--Manin derivative, whereas
`s eta cup {t}` has the nonzero rank-two derivative `s diag(8,3)`.
Therefore the zero-cup condition forces `s=0`.

The remaining base class has only constant vertical residues and zero
component-coordinate winding, so it cannot cancel the `+/-7` winding of
`eta`.  This is a complete no-go for the coordinate/base-symbol subgroup,
not for full `K2(E)`: higher-level torsion, non-Eisenstein and
regulator-kernel classes remain open.

## 188. The top theta symbol has a genuine same-eta filtered owner

On the punctured base let `E_eta` be the admissible extension with kernel
`V=H^1(E)(2)`.  Filter `Sym^h(E_eta)` by the number of `V` factors.  Its
top graded piece is `Sym^h(V)`, and for a framed lift `e` with first symbol
`D` one has

```text
gr_top nabla^h(e^h)=h! Sym^h(D).
```

After Hasse/divided-power normalization the top symbol is exactly
`Sym^h(D)`, hence at the target it is the previously audited
`Sym^h(C)`.  This closes the rational same-normal-function principal-symbol
gate; the symmetric Smith profile is no longer merely a linear-algebra
analogy.

The natural integral moment lattice is `TSym^h`, not the polynomial
coinvariant `Sym^h` lattice.  Their rank-two comparison has diagonal
`binom(h,i)` and index

```text
I_h=product_(i=0)^h binom(h,i),
log I_h=h^2/2+O(h log h).
```

It retains the same `N^(33/25)` power scale.  The comparison is unnecessary
for Hasse evaluation against the perfect integral dual, but reappears if the
elliptic polarization is used to identify `TSym^h` with itself and must then
be charged in the self-dual height ledger.  Known elliptic-polylogarithm Eisenstein moments give
genuine `TSym^h` motivic/syntomic classes, but they have weight `-h-2` and
cohomological degree one, whereas `Sym^h(E_eta)` has top weight `-3h` and
is a length-`h` mixed variation.  Moment maps are not multiplicative, so
these higher classes do not prove the same-eta Common--Roy evaluation.
The `I_21` singularity and integral all-place consumer remain open.

## 189. Universal level three has no cuspidal K2 correction

The modular signature of `Gamma_1(3)` is PSL index four, genus zero, two
cusps of widths one and three, and one elliptic point of order three.  The
weight-three valence budget is one, whereas a cusp form would vanish at
both cusps and cost at least two.  Hence

```text
S_3(Gamma_1(3))=0,
H^1_par(Y_1(3),Sym^1 H)=0.
```

The standard local system has no global invariant vector and each cusp
contributes one boundary line.  Localization therefore makes restriction
`H^1 -> Q^2` an isomorphism.  Every universal level-three cohomological
class is Eisenstein boundary data; there is no boundary-zero cuspidal
direction.  Thus no compact/unramified class descending from the universal
family can retain the nonzero rank-two realization of `eta cup {t}`.

This is not a computation of full `K2` after the ramified base change
`z=t^7/(1-8t-3t^2)^3`.  The base-changed surface has new holomorphic
two-forms, so a non-descended parabolic or transcendental correction remains
possible and must be found on that surface itself.

## 190. The TSym Hasse dual is integral and costs no comparison index

On the orbit-sum basis the actual divided-power action satisfies

```text
SNF(TSym^h(C))=(1,168,...,168^h).
```

The integral Hasse coefficient consumer is the perfect pairing
`TSym^h(L) x Sym^h(L*) -> Z`; its pullback is `TSym^h(C)^T`.  Consequently
the evaluation comparison index is one.  The binomial product
`product_i binom(h,i)` is instead the discriminant of the tensor
polarization on `TSym^h`, so it remains a real cost only for a polarized
self-dual return.

The old Common--Roy scalar line has rank one and cannot by itself carry the
`h+1` directions.  A rank-`h+1` vector Hasse endpoint is therefore required
before the primitive scalar descent.

## 191. The I21 winding gives no rank-two height jump

Admissibility gives the weight-minus-three eta extension a Deligne
logarithmic connection on the punctured disk, but not a compact motivic
extension or a canonical height line.  The standard Neron/biextension
height-jump theorems assume weight minus one and cannot be obtained by a
Tate twist without changing the top endpoint.

For a single boundary coordinate every homogeneous degree-one asymptotic
function is linear, so the strict height jump is zero.  The two diagnostic
graph values

```text
winding-flow energy = 7^2/21 = 7/3,
component correction = 7(21-7)/21 = 14/3
```

belong to different variational problems and neither is identified with the
higher-cycle height of `eta`.  Moreover the winding is constant in `(A,b)`,
so every local term depending only on it has zero coefficient Hessian.  The
`I_21` singularity cannot supply the missing positive rank-two Gram.

## 192. The TSym packet has an explicit production-Hasse vector model

For `F(U,V)=sum a_i U^(h-i)V^i`, dehomogenization `f(T)=F(1,T)` identifies
the perfect Hasse dual integrally with the degree-at-most-`h` production
coefficient lattice.  At the existing node `T=3`, the vector of divided
derivatives has matrix

```text
J_h[k,i]=binom(i,k)3^(i-k).
```

It is upper unitriangular with inverse `J_h(-3)`.  Therefore

```text
SNF(J_h TSym^h(C))=(1,168,...,168^h),
rank(J_h TSym^h(C))=h+1.
```

This closes the integral algebraic vector endpoint with no Vandermonde,
factorial or binomial comparison index, and the zeroth Hasse row is a
primitive rank-one scalar quotient.  What remains open is the based map
showing that these exact rows and eta columns belong to the same selected
Roy-small object after relation totalization, together with determinant
smallness and nonzero scalar descent.

## 193. Reduced relation totalization collapses the vector Hasse packet

For the smooth principal relation `P=(x)`, evaluated at `x=0`, the order-`h`
Hasse relation differential is

```text
R_h[r,b]=r if r=b+1, and 0 otherwise.
```

It has rank `h`; a row descends to the quotient exactly when `ell R_h=0`,
whose solution is the single primitive constant row `Z e_0`.  Unimodular
Hasse translation changes its representative but not this rank-one result.
Thus arbitrary-relation Hasse functoriality does not transport the full
rank-`h+1` vector endpoint through a reduced fibre.

The current literal T4 relation endpoint is also too small: its rational
free `H_0` rank is two for every production window, so it cannot carry the
eta packet for `h>=2`.  A positive construction must retain at least `h+1`
nonreduced normal/Rees layers before evaluation and prove that the resulting
boundary quotient, augmentation and Roy-small columns survive together.
In the exact local model `x^nu`, the descended free rank is
`min(nu,h+1)`; hence full survival occurs if and only if `nu>=h+1`.

## 194. One Roy polynomial supplies a growing small Wronskian

Let `q=D^aP_N`, where `D Z=1`, and use rows `D^i` and columns
`q,Zq,...,Z^h q`.  Centering the coordinate makes the matrix triangular and
gives the exact identity

```text
det(D^i(Z^j q)(z0))=(product_(j=0)^h j!) q(z0)^(h+1).
```

Thus one nonzero Roy jet supplies all `h+1` analytic columns; no independent
auxiliary-polynomial selection theorem is needed.  The full declared jet
halo makes every entry Roy-small, and the factorial cost has exponent
`2rho`.  The analytic determinant is not yet an arithmetic certificate:
the `D` rows are neither the integral production Hasse rows nor tangent to
the relation, and `q(z0)^(h+1)` is not identified with the integer `a_N`.
The old scalar projection has zero top exterior power.

## 195. The degree-seven new sector cannot cancel the I21 boundary directly

The rational map `t -> t^7/(1-8t-3t^2)^3` has trivial deck group and
geometric monodromy `S_7`, not a cyclic character decomposition.  On the
pulled-back elliptic local system,

```text
dim H1(open)=14,  dim boundary=8,  dim H1_par=6,
dim ker(transfer)=12.
```

The trace-zero boundary has dimension six and consists exactly of
differences among the seven `I_1` fibers.  Its `I_21` component is zero,
also motivically because transfer commutes with localization.  Hence a pure
new-sector class cannot have boundary `-partial eta`.

The only formally remaining correction had the mixed realization

```text
delta=-eta+beta_par,
beta_par cup {t}=eta cup {t},
```

where `beta_par` lies in the six-dimensional parabolic space with Hodge
numbers `(2,2,2)`.  A subsequent compact Deligne-regulator audit excludes
this candidate: full componentwise Gersten boundary cancellation makes
`beta_par` an everywhere-unramified rational `K2` class, while `q=0` and
`H^2(Q(2)) intersection F^2=0` force its Deligne regulator, and hence the
regulator of `beta_par cup {t}`, to vanish.  This contradicts the certified
rank-two normal-function derivative of `eta cup {t}`.

## 196. Synchronizing theta depth with the old normal cutoff is feasible

The survival rank requires only `rho>1/2`; it does not require the former
maximal choice `33/50`.  Keep the Roy five-tuple unchanged and take

```text
h=B_N=floor(N^(3/5)),       nu=h+1.
```

Then the local thickening retains all `h+1` rows exactly, while

```text
min(t0+t1,t0+rho)=9/5 > 17/10       margin 1/10,
2rho=6/5 < 27/20                    margin 3/20.
```

The full prefix still fails since `3rho=9/5>27/20`.  This closes the
finite-cutoff and exponent synchronization, not the raw-to-Rees augmentation,
four-face chain map, actual growing T2 metric or determinant-line descent.

## 197. The synchronized raw-to-Rees top augmentation exists at fixed depth

Set `H=nu=h+1` and let `Theta_H` be the truncated Hasse readout in
`Q_H=R[U]/(f^H)`.  On the homotopy-corrected Gamma carrier define

```text
A_(q,H)(P)=i_q(e_j) tensor Theta_H(P).
```

Because the corrected transfer satisfies `S_(q,0)i_q=i_(q+1)`, this map has
the strict same-polynomial adjacent naturality

```text
(S_(q,0) tensor id) A_(q,H)=A_(q+1,H) raw_inc_q.
```

On the selected normal flag it is a primitive rank-`H=h+1` integral map and
its quotient readout is exactly `Theta_H`.  The transfer-height exponent is
`6/5<27/20`, with margin `3/20`.  The uncorrected production continuation
still fails, and depth varies naturally only by reverse truncation
`Q_(H+1)->Q_H`; no canonical forward ring section exists.  Still open are
the arbitrary-relation/four-face comparison, same Roy-small columns, actual
weighted T2 consumer and determinant-to-scalar descent.

## 198. Full rational K2 cancellation of the eta boundary is impossible

If `beta` cancels the complete componentwise Gersten boundary in the mixed
candidate `-eta+beta`, then

```text
beta in H^0(S,K2) tensor Q = H_M^2(S,Q(2)).
```

For the degree-seven elliptic surface, `q(S)=0`, `p_g=2`, and the parabolic
Hodge numbers are `(2,2,2)`.  The Deligne exact sequence has zero left term,
while rational Hodge symmetry gives
`H^2(S,Q(2)) intersection F^2 H^2(S,C)=0`.  Hence every such compact
rational `K2` class has zero Deligne regulator.  Regulator multiplicativity
then makes `beta cup {t}` regulator-zero, whereas `eta cup {t}` has the
nonzero rank-two derivative `diag(8,3)`.

Thus coordinate, universal Eisenstein, pure trace-zero and mixed parabolic
compact corrections are all excluded.  The viable elliptic branch must
retain the logarithmic singularity of `eta` and construct a genuine
weight-minus-three all-place height, or change motivic degree/owner.

## 199. The full Wronskian line cannot descend formally to the Common--Roy integer

For `r=h+1`, rescaling `P` by an integer `c` rescales the full Wronskian
orientation by `c^r`, whereas the adjacent Common--Roy certificate generator
`a_N` scales by `c`.  Primitive exterior saturation has weight zero, while a
finite norm or resultant has a positive multiple of weight `r`; the old
rank-one consumer has zero `r`th exterior power.  None can identify the full
Wronskian line with the same `a_N`.

The unique natural weight-one exit is the adjacent flag quotient

```text
delta_r/delta_(r-1)=(r-1)! q(z0),
```

or `q(z0)` for divided derivative rows.  This loses the `r`-fold analytic
gain and neither the analytic value nor the coefficient content is the
relation-descended integer `a_N`.  The synchronized factorial exponent is
still only `6/5<27/20`, so the obstruction is structural, not budgetary.
An abstract based line comparison is empty information, and one Wronskian
chart cannot determine `a_N`.  The complete actual cofactor cover does recover
`a_N` by a gcd, but generic primitive Bezout synthesis is supercritical.
The viable replacement is to keep a nonprimitive nonzero chart determinant,
or better the full rank-`h+1` exterior certificate described below.

## 200. The reduced actual four-face endpoint kills the positive Rees layers

There is a strict based comparison from the corrected Gamma/Rees carrier to
the evaluated reduced relation/four-face endpoint, but for the smooth model
`x=0` it factors through `Q_H->Q_1`.  The evaluated relation differential has
rank `H-1`; after the complete four-face totalization the free `H_0` rank is
exactly two, independent of `H`.  Contractible returned faces and chain
homotopies cannot recover the killed layers.  Thus the fixed-depth external
augmentation cannot be relabelled as the existing reduced actual endpoint.

## 201. A labelled relative-Rees returned cylinder preserves every layer

For a fixed monic principal relation `f`, use

```text
Q_H=R[U]/(f^H)=direct_sum_(a<H) f^a Q_1,
I_H=(f)/(f^H).
```

Split the normal derivative as `D_H=N_H+R_H`, where `N_H` preserves layers
and `R_H(U^r f^a)=a U^r f^(a-1)f'`.  Insert the returned term by the mapping
cylinder column `z->(-R_H z,z)`.  Its private unit collar makes every new
Smith factor one and the cylinder retracts to `Q_H`; all `H` layers survive.
It commutes strictly with corrected Gamma transfer at fixed `H` and with the
complete four-face tensor.

The local returned minor is
`((H-1)!)^d Res(f,f')^(H-1)` and has exponent `3/5`.  It may be used only on
bounded top channels: repeating it across all Gamma cells has forbidden
exponent `9/5`.  Unit-collar Smith elimination and window transport retain
the acceptable exponent `6/5`.  Arbitrary multivariate-prime monicization
and overlap syzygy cylinders remain open.

## 202. Primitive cofactor synthesis is unnecessary

The complete adjacent cofactor cover recovers the scalar generator by
`gcd_J c(y_J)=a_N`, but a sharp bidiagonal family with unit Smith content has
unique primitive certificate norm `H^s`.  Generic Bezout/Siegel/Nullstellensatz
bounds therefore have exponent `11/5`, exceeding `27/20` by `17/20`.

Cauchy--Binet instead selects an actual chart with nonzero integer value
`E_J`, and a nonzero integer is sufficient for the contradiction.  In rank
one the selector obeys

```text
a_N ||x_J||/|E_J| <= sqrt(n-s) covol(Q).
```

No primitive return is required; the quantitative field is the same-object
quotient Gram/covolume.

## 203. The chart selector works directly in rank h+1

For `A=[B;C]` with `C` containing `r=h+1` vector Hasse rows, each
`(s+r)`-column chart has an integral exterior `omega_J` satisfying

```text
(Lambda^r C)(omega_J)=E_J=det(A_J).
```

The exact identities

```text
sum_J E_J^2=det(AA^T),
sum_J ||omega_J||^2=binom(n-s,r)det(BB^T)
```

select a nonzero chart with

```text
||omega_J||/|E_J|
 <=sqrt(binom(n-s,r)/det(C P_ker(B) C^T)).
```

The logarithm of the binomial chart cost has exponent `3/5`.  This replaces
the scalar `a_N` route by a genuine rank-`h+1` integer determinant.  The
remaining based bridge must identify this exact Schur-complement Gram with
the same eta/TSym Hodge consumer and the same Roy-small columns.

## 204. The eta TSym packet has a positive Tate determinant consumer

The polarized Hodge metric on `V=H^1(E)(2)` induces a positive rank-`h+1`
metric on `TSym^h(V)`.  If `G` is the rank-two Hodge Gram, then

```text
det G_TSym=I_h(det G)^(h(h+1)/2),
I_h=product_i binom(h,i).
```

The perfect Hasse dual has reciprocal determinant, and pullback by
`TSym^h(C)^T` multiplies it by `168^(h(h+1))`.  All logarithmic charges are
`O(h^2)=N^(6/5+o(1))`.

Moreover

```text
det(TSym^h V)=(det V)^(h(h+1)/2)=Z(3h(h+1)/2).
```

Thus the pure top determinant owner is an explicit Tate line, and the eta
derivative sends its primitive source generator by the multiplier
`168^(h(h+1)/2)`.  This supplies the growing positive consumer without the
old fixed T2 line.  It does not yet identify the actual Rees Schur complement
or Roy Wronskian section with that Tate line.

## 205. Kato supplies the correctly typed weight-three height

Kato's `h_(0,3)` applies exactly to
`0->H^1(E)(2)->M_eta->Q(0)->0`.  At infinity it is expressed by the `K2`
regulator and at finite places by tame/monodromy data.  In the standard
`I_21` model

```text
N(e0)=7b,  N(b)=21a,  N^2(e0)=147a,
```

with candidate primitive norm `21*7^2=1029`.  The geometric local height is
positive when the primitive component is nonzero.  Full arithmetic finite-
place rationality, ell-independence and integral normalization for this
mixed extension are not yet proved in the ledger.

The cusp data `(21,7)` are constant in `(A,b)`, so their coefficient Hessian
is zero.  They normalize the singular extension but do not generate the
rank-two Gram; that Gram comes from the interior Hodge regulator.

## 206. The final determinant argument needs pointwise norms, not curvature

At the fixed coefficient point `(8,3)`, an adelic determinant product formula
requires one rational line, one rational section and compatible local norms.
It does not require a positive-curvature theorem on the whole coefficient
surface.  The pure top line and its complex metric are already explicit by
Section 204; the `I_21` term is a fixed local normalization.

The reduced missing record is a pointwise comparison sending the actual
Roy/relative-Rees top exterior to the same Tate line, with the Wronskian norm
at infinity, the same TSym lattices at finite places, and all mixed/boundary
indices of total size `o(N^(27/20))`.  Curvature would be useful for moving
coefficients, but is not a formal hypothesis of the fixed-point product
formula.

## 207. Rank-one covolume does not follow from the full TSym determinant

A determinant bound on the complete `h+1` packet cannot by itself control a
selected rank-one quotient: determinant-one diagonal Grams can have an
arbitrarily long chosen direction.  A rank-one return would require an exact
sequence comparing the transverse determinant as well.  This is the same
homogeneity gap between weight `h+1` and weight one.

The shorter route is therefore to retain the full rank-`h+1` exterior and
use Section 203's nonzero integer chart.  The critical open map is now the
`ActualReesTSymSchurComparison`, not primitive scalar descent.

## 208. The geometric I21 Kato norm is exact; vertical primes are generically zero

At the geometric `t=0` valuation, choose `<a,b>=1` with `N_V(b)=21a`.
The tame winding gives `[N(e0)]=+/-7[b]`; changing the lift by `lambda a`
does not change the primitive pairing.  Therefore its exact value is

```text
<N_V(+/-7b+lambda a),+/-7b+lambda a>=21*7^2=1029.
```

This closes rationality, ell-independence and positivity for that geometric
valuation.  At the generic vertical codimension-one primes `2,3,7`, the
discriminant is nonzero and `t,u,v` are units, so the pure and mixed
monodromy and primitive norm are zero.

These facts do not compute a number-field specialization, since no `t_0`
has been fixed, and they do not resolve the two-dimensional intersections
`(p,t=0)`.  Integral log/Hyodo--Kato/syntomic lattices and their TSym/Rees
Smith comparison remain open there.  Pointwise norms are sufficient only
after the same rational section and all its local norms have been constructed.

## 209. The actual relative-Rees Schur Gram is positive in full rank

On the labelled returned cylinder write

```text
D=[-R;I],  B=D^T=[-R^T,I],  C=[L,LR],  LL^T=I_H.
```

The collar correction in `C` is forced by descent: `CD=CB^T=0`, whereas
the naive rows `[L,0]` give `-LR`.  In the literal unsheared Euclidean
coordinates the exact quotient Gram is

```text
C P_ker(B) C^T=C C^T=I_H+(LR)(LR)^T >= I_H.
```

Consequently its determinant is at least one.  Taking the `H` coordinates
selected by `L` together with every private collar gives an explicit integer
chart with determinant exactly this Gram determinant.  Thus the relative
Rees endpoint now supplies the full rank `H=h+1` nonzero integer exterior;
no rank-one `a_N`, primitive Bezout return or unproved covolume comparison is
needed.  Its logarithmic cost is `O(H log H)`, of exponent `3/5`.

The remaining interface is not this Schur algebra.  Sections 210--212 below
replace the formerly proposed divided-row identity by the exact ordinary
Roy attachment and isolate the coefficient-base-to-Tate comparison.

## 210. The correct analytic attachment uses ordinary Roy rows

For

```text
Theta_H(P)=sum_(a<H) f^a(D^aP)(V,3),
q_P(t)=P(log 3+t,3 exp(t)),
```

the exact same-column identity is

```text
ev_(V=log 3) coeff_(f^a) Theta_H(P)=q_P^(a)(0).
```

These are ordinary derivatives.  Passing to `q_P^(a)(0)/a!` has the unique
universal rational row factor `diag(1/a!)`; it is nonintegral from order two.
The minimal witness is `P=W`, whose second ordinary value is `3` and divided
value is `3/2`.  The correct integral route therefore retains ordinary Roy
rows and pays `product_(a<h) a!` once.  Its logarithmic exponent is
`2*(3/5)=6/5<27/20`.

## 211. A local relation chart exists exactly in the noncharacteristic case

At the contrary relation point `xi`, suppose the prime is smooth and some
lci generator `f_1` satisfies `D f_1(xi)=lambda!=0`.  Then `x=f_1` is an
etale normal parameter along the same Roy orbit.  Substitution from the
orbit parameter to `x` is triangular on depth `H`, preserves every raw
column, and has determinant

```text
lambda^(H(H-1)/2).
```

Fixed monic, Jacobian, lambda and factorial denominators have total exponent
`6/5`, still subcritical.  If `lambda=0`, the triangular matrix is singular
and full rank `H` is impossible in that chart.  A fixed point germ needs one
noncharacteristic chart, so no overlap cost is required there; an arbitrary
Schanuel relation prime is not yet known to possess this property at the
selected Roy point.  The remaining typed local map is the explicit same-row
identification `T-3 <-> f_1`.

## 212. Actual collars preserve the complete Roy Wronskian

Let `S=L^T` insert the selected residue coordinate in every normal layer and
let `W_(i,j)=D^i(Z^jD^aP_N)(V,3)`.  Replacing the selected coefficient
columns of the literal collar chart by these same raw columns gives

```text
M_raw=[[I,-R^T S W],[LR,W]],
det M_raw=det G_Rees det W
         =det G_Rees (product j!)q(V,3)^H.
```

Thus the returned-face correction changes neither the Roy columns nor their
nonvanishing; it only contributes the already controlled Rees Gram factor.
The same-polynomial Wronskian supplies simultaneous smallness, and the
factorial plus Gram cost has exponent `6/5`.

This closes the ordinary analytic operator and actual-collar attachment.
The determinant first lives over the residual coefficient base, typically a
localization of `Z[V]`.  The critical remaining bridge is now its based
identification with the same rational section of
`det(TSym^h H^1(E)(2))=Z(3h(h+1)/2)` and with the corresponding finite-place
lattices.  A nonzero polynomial in `V` may not be relabelled as a nonzero
integer certificate.

## 213. RH theta multiplicity is only a methodology source

The examined RH corpus uses repeated theta lifts between different unitary
groups.  Their level count accumulates finite-place valuation/divisibility
gain; it is not literal zero multiplicity of one analytic function.  What
transfers rigorously is the gain-versus-complexity budget and the Stirling /
confluent-Wronskian operator package.  The latter is exactly the ordinary
Roy construction in Sections 210--212, including its factorial index.  No
claimed RH theorem supplies the relation descent or the Tate adelic
comparison, and the local RH mirror is not accepted as an independently
verified proof of RH.

## 214. Production T, Roy t and relation-normal x are different parameters

There is no universal based identity `T-3=t=x`.  If production `T` is read
as `W`, the raw polynomial `P=Z-Z_0` has every `W`-Hasse row zero but
`DP=1`; reading `T` as `Z` has the dual witness `P=W-W_0`.  Hence production
Hasse rows cannot factor the Roy orbit jets on the full raw lattice, even
over `Q`.  On the restricted subspace `P(W)` a Stirling comparison exists,
but the active Wronskian columns `q,Zq,...` do not stay in that subspace.
An `ArithmeticOrbitFactorization` on the selected columns would be sufficient
but is not currently constructed.

## 215. An orbit-jet packet bypasses the production-parameter no-go

Define the actual orbit-jet lattice

```text
J_H(R)=direct_sum_(a=0)^h R e_a,
P |-> ((D^aP)(V,3))_(a=0..h).
```

The based map `X^(h-a)Y^a -> e_a` identifies `J_H(R)` with the perfect
Hasse dual `Sym^h(Z^2*) tensor R`.  Transporting the eta consumer gives the
literal matrix `TSym^h(C)^T`, with Smith factors
`(1,168,...,168^h)`.  On the same Wronskian columns,

```text
det(TSym^h(C)^T W_D)
 =+/-168^(h(h+1)/2)(product j!)q(V,3)^H,
```

and the returned cylinder multiplies this only by `det G_Rees`.  Entrywise
Roy smallness is preserved and every new cost has exponent at most `6/5`.

This replaces the failed production parameter comparison at the level of
based lattices and analytic rows.  It does not yet give `J_H` a Hodge
filtration, Galois action or Tate twist, and there is no geometric map from
the eta variation to this orbit-jet object.  The positive eta Hodge metric
may not be assigned to it until an `OrbitJetEtaRealization` is constructed.

## 216. The coefficient line is not yet the eta Tate line

The Roy/Rees determinant is currently a based line over
`A_N=Z[V][Delta_N^-1]`, with section

```text
d_N(V;P)=det G_Rees (product j!)q(V,3)^H.
```

The eta determinant is the realized Tate line
`Z(3h(h+1)/2)`.  Base extension can identify their underlying rank-one
modules over `A_N`, but it does not supply the Tate Hodge/Galois structure.
The analytic specialization `V->log 3` does not factor through a number
field.  The scaling laws also refer to different actions: `P->cP` scales the
Roy section by `c^H`, while `cI_2` scales the `TSym^h` determinant by
`c^(hH)`.  Rank one, equal matrix size and a chosen complex generator do not
constitute a based adelic comparison.

## 217. Direct pure-Tate descent fails; the repair must retain Kummer data

No `Q`-algebra map `Q[V]->Q` realizes `V=log 3`, and no rational linear
functional on `span(1,V)` equals this evaluation.  Replacing it placewise by
`log_p(3)` also fails to define one rational section.  In the standard
branch `log_3(3)=0`, while the missing branch-independent local datum is
`ord_3(3)=1` and its semistable monodromy.  The tuple of local logarithms is
period data, not an idele carrying a scalar product formula.

The minimum viable owner is the full Kummer 1-motive
`M(3)=[Z->G_m]`, retaining logarithm, valuation/monodromy and Tate period.
Its determinant alone is insufficient because the determinant of its
triangular period matrix forgets the extension entry `log 3`.  The new exact
target is therefore `RoyKummerEtaAdelicComparison`: a motivic lift of the
actual orbit-jet determinant, followed by a specified pure-Tate projection
to the eta line with compatible finite lattices.  Neither field is currently
constructed; the geometric `I_21` norm `1029` does not supply it.

## 218. The complex Roy determinant has an explicit mixed Kummer owner

Write the Kummer comparison matrix as

```text
P_3(L)=[[1,L],[0,2 pi i]],  L=log 3.
```

For `q(V)=sum_(j=0)^A q_jV^j`, the finite rational object
`U_A=direct_sum_(j=0)^A M(3)^(tensor j)` has rational row and column
selectors whose comparison-matrix coefficient is exactly `q(L)`.  Taking
their `H`-fold tensor power and multiplying by the rational collar factor
gives the literal complex Roy/Rees section

```text
det G_Rees (product j!) q(log 3)^H.
```

Ordinary translation jets and branch changes `L->L+n(2 pi i)` are rational
unipotent operations on the same finite owner.  Thus the complex value is
now a legitimate mixed-period matrix coefficient, rather than an illicit
specialization of a rational coefficient line.  This construction is not a
motivic morphism to a pure line and supplies no product formula by itself.

## 219. Every available pure-Tate projection kills the Roy orientation

For the non-split extension `0->Q(1)->K->Q(0)->0`, one has

```text
Hom_MT(Sym^n K,Q(k))=0  for k>0.
```

Full tensor powers do have positive Tate quotients: their multiplicity in
weight `k` is `max(binomial(n,k)-binomial(n,k-1),0)`.  Representation
theoretically every such quotient contains alternating determinant
contractions.  The residual Kummer factor of the Roy Wronskian repeats the
same Veronese direction in all slots, so every positive contraction contains
`v_L wedge v_L=0`.  It therefore annihilates `q(L)^H`.

The associated graded can select one homogeneous coefficient of `q(V)^H`,
but not its numerical mixed-period sum.  Matching the eta exponent
`m_h=3h(h+1)/2` would require `A>=3h/2` even for that graded component and
`A>=3h` for an ambient full-tensor Tate quotient; neither threshold changes
the orientation vanishing.  Consequently `RoyKummerEtaAdelicComparison`
cannot be a functorial pure-Tate projection of the present symmetric owner.

## 220. The p=3 semistable owner is explicit but determinant closure loses log 3

At `p=3`, the minimal Kummer module has basis `(u,v)` with

```text
phi(u)=u, phi(v)=3^-1v, N(u)=v, N(v)=0,
Fil^0=Q_3u.
```

Thus `log_3(3)=0` in the filtration and `ord_3(3)=1` in monodromy coexist,
with `N phi=3 phi N`; the extension is semistable and noncrystalline.  On
the divided lattice of `TSym^A`, `N^[r]e_i=binomial(i+r,r)e_(i+r)`, while
ordinary top monodromy has index `A!`.  The determinant is
`Q_3(A(A+1)/2)` and is independent of the extension entry, exactly as at
the complex place.

Tensoring a growing Kummer `TSym^A` with the growing eta `TSym^h` repeats
the `168` determinant cost `A+1` times.  If both `A` and `h` grow like
`N^(3/5)`, this has exponent `9/5>27/20`; only bounded Kummer symmetric
degree preserves the existing budget.  The formal commuting operators
`N_3` and `N_t` satisfy `N_3N_t^2(u tensor e_0)=147 v tensor a`, but an
integral two-direction log-syntomic realization at `(3,t=0)` is not yet
constructed and determinant functoriality still forgets the Roy logarithm.

## 221. Auxiliary duals and biextensions do not create a pure-Tate closure

For `P(L)=[[1,L],[0,tau]]`, the rank-two determinant is `tau`; the formal
expression `det((L,tau),e_1)=L` keeps an untransported vector from the other
realization and is therefore an open matrix coefficient, not a motivic
contraction.  The complete rank-four `K tensor K^vee` calculation has
logarithmic entries, but its branch-invariant contractions are generated by
evaluation and a pure Tate row and output only `1` and `tau`.  Cartier and
Poincare evaluation likewise return `tau` with unit integral index.

In general a natural map to a pure Tate line must be invariant under
`L->L+n tau`.  Inside `Q[tau,tau^-1,L]` the invariant ring is exactly
`Q[tau,tau^-1]`; hence no nonconstant `q(L)^H` can be its output.
Homogenization changes the value to `tau^d q(L/tau)^H` and remains
branch-dependent.  A biextension can retain `L` only after adding open
sections and a branch/splitting, which returns to the framed mixed object.

## 222. Existing mixed heights do not lower-bound the selected period entry

Kato's mixed-motive height is the polarized size of a canonical extension
or monodromy component.  In the Kummer example it is
`h_(0,2,v)(M(a))=|log|a|_v|`; for `a=3` the positive local sizes add rather
than form the signed product formula, and they are not `-log|log 3|`.
One-motive biextension heights are additive pairings on rational points and
duals.  Bost slopes control rational maps, operator norms, exterior powers
and determinant lines; a fixed matrix entry can vanish while determinant
and all singular values remain nondegenerate.

Thus none of these theories supplies a multiplicative adelic norm for the
open coefficient `q_N(log 3,3)^H`.  The minimum new statement would be a
`FramedKummerRoyCoefficientInequality`: a rational rank-one source/quotient
and map whose complex realization is the literal Roy coefficient, together
with all finite semistable lattices and a subcritical height bound.  For one
logarithm this is a quantitative transcendence-measure problem.  A uniform
two-log version strong enough for arbitrary polynomials already contains
the algebraic-independence core of the target Schanuel case.

## 223. One-direction Roy jets cannot extract a rational coefficient in budget

For the full box
`P(Z,W)=sum_(i<=A,j<=B)c_(ij)Z^iW^j`, the jets at `(L,3)` have, after the
shift `Z-L=t`, the confluent exponential matrix

```text
J_K[k;(r,j)]=3^j (k)_r j^(k-r).
```

Its rank is `min(K+1,(A+1)(B+1))`.  A specified top coefficient requires
the sharp depth `(A+1)(B+1)-1`; the earliest row functional rational for
every input has depth `A(B+1)` and may vanish on a nonzero input.  Both
follow from Hermite interpolation: the row polynomial must have prescribed
zeros, with multiplicities `A` or `A+1`, at every spectral integer
`0,...,B`.

At the active scales these depths and the logarithmic denominator/operator
height are `N^(9/5+o(1))`.  They exceed both the available jet halo
`T_0=N^(6/5+o(1))` and the negative exponent `u=27/20`.  Adaptive extraction
does not improve the worst case because every shorter jet matrix has a
nonzero kernel.  A polynomial known in advance to use only `O(1)` spectral
`W` modes would reduce the depth to `O(A)`, but the current Roy selection
does not provide such sparsity.

## 224. Complete branch-orbit closure exists only beyond the Roy halo

For a degree-`d` polynomial, `q^(d)(L)=d!a_d` and
`Delta_tau^d q(L)=d!a_d tau^d`; order `d` is sharp.  The complete confluent
and branch Vandermonde determinants therefore give genuine branch-invariant
leading-coefficient orientations.  However, shifted branches are not known
to be Roy-small, and ordinary `partial_V` jets are not the actual
`D=partial_V+W partial_W` jets.

For `B+1` exponential modes, the exact minimum actual-orbit operator has
order

```text
r_(d,B)=d(B+1)+deg T_(d,B) >= d(B+1),
```

where `T_(d,B)` is the Hermite interpolant
`T(b)=S_B'(b)^(-d)`.  At `d=N^(6/5)` and `B=N^(3/5)` this again has exponent
`9/5`, outside both the derivative halo and height budget.  Resultants and
discriminants need the same complete Taylor data and may vanish.  The
one-mode sector `B=0` is valid but is not forced by the current selection.

## 225. Known polynomial measures for log 3 are supercritical

The effective Nesterenko--Waldschmidt bound gives, for nonzero
`P in Z[X]` of degree `D` and coefficient height `B`,

```text
-log|P(log 3)|
 <= C_3 D^2(log((D+1)B)+D log D)/(1+log D).
```

For the actual Roy residual polynomial, `D=N^(6/5+o(1))` and
`log B=N^(1+o(1))`, so the proved lower-bound cost has exponent `18/5`, not
`27/20`.  Multiplication by the Wronskian rank changes these to `21/5` and
`39/20`, leaving the same `9/4` exponent gap.  Feldman's height-dominant
range fails, and fixed-number-field approximation measures have the wrong
quantifiers.  Existing one-log transcendence measures therefore establish
nonvanishing but cannot close the active determinant.

## 226. A two-direction theta packet would give a subcritical integer closure

Put `N=partial_Z`, `E=W partial_W` and `D=N+E`.  After the selected
polynomial is known, choose its top nonzero coefficient `c_(i0,j0)` and set

```text
R_(j0)(X)=product_(j!=j0)(X-j).
```

Then the exact integral identity is

```text
(D-j0)^i0 R_(j0)(E)P(log 3,3)
 =i0! (-1)^(B-j0)j0!(B-j0)! 3^j0 c_(i0,j0).
```

Its differential depth is additive `A+B`, and its logarithmic operator and
factorial height is `O(A log A+B log B)`, of exponent `6/5<27/20`.  Hence
simultaneous Roy smallness for `D^kE^bP`, `k<=T_0,b<=B`, would immediately
produce a nonzero integer of absolute value below one, without a Kummer
pure-Tate projection.

The ordinary vector-valued auxiliary construction cannot supply this
packet: independent Euler levels have exact rank cost, allowing only
`h_E<1+t0+t1-2u=1/10`, while the required Euler depth is `t1=3/5`.
The new exact target is `MultilevelThetaTransverseJetSupplier`: it must
produce all Euler levels on the same Roy object with levelwise arithmetic
gain and total cost at most exponent `6/5`, rather than repeat the full
archimedean constraints.  The inspected RH theta tower does not yet provide
such an operator.

## 227. The 2026 counting theorem reaches one log point but cannot expel it

The minimal trajectory `(z,log z,log(z+1))` has the required arithmetic
`D`-property, but a relation at `z=2` lies on a dimension-one variety and
fails `1<sqrt(3)-1`.  A genuine nonredundant lift

```text
(z,log z,log(z+1),log(z+4),log(z+6))
```

is `Q`-defined, Zariski dense, has the arithmetic `D`-property, and at
`z=2` satisfies `log6=log2+log3`, `log8=3log2`.  The hypothetical relation
then lies on a dimension-one subvariety of `C^5`, so
`1<sqrt(5)-1` and the Binyamini--Hirata-Kohno--Kawashima--Salant theorem
does apply.

Its conclusion only covers that single distinguished point by an
exceptional disc; successive covers may always remain centered there.  A
pointwise relation does not create further exact intersections along the
trajectory.  The actual Roy nodes instead lie on the `C^2` exponential
trajectory, where `k=1` fails the dimension gate, and they escape every
fixed compact piece.  Even granting a nonexistent uniform growing-compact
extension, the sharp-zero disc/lower-bound exponent is `12/5`, larger than
the full Roy node exponent `33/25` and the smallness exponent `27/20`.
Thus neither multi-node escape nor transport back to `z=2` is currently
supplied.

## 228. Existing grids and PD operators do not supply the Euler packet

Every Roy grid translation is

```text
T_sP(Z,W)=P(Z+s,exp(s)W)=exp(sD)P(Z,W).
```

Hence both grid generators and all finite differences are functions of the
single operator `D`; they do not create the transverse Euler operator `E`.
Full curve interpolation can recover the packet only through the rank
`(A+1)(B+1)` block-Hermite inverse, whose geometric-mean loss already has
exponent `9/5`.

On `span(1,W,...,W^B)`, the Euler matrix
`(j^bW_0^j)_(b,j)` has nonzero determinant
`W_0^(B(B+1)/2) product_(k=1)^B k!`.  Thus any universal factorization
requires at least `B+1` independent complex outputs.  Genuine transverse
root-of-unity nodes admit cheap Fourier inversion, but smallness at `W_0`
does not imply smallness at the rotated nodes.  Production Hasse grades have
a different owner; ambient PD contains `binom(E,b)` but does not inherit Roy
smallness; fixed-prime divisibility controls only an already existing
section.  The sharpened open interface is therefore a rank-`B+1`
`EulerThetaVectorSupplier` with one proved vector norm theorem, or a
certificate-specific observable quotient.

## 229. Sparse spectral blocks cannot be exteriorized for free

At the active tuple the full coefficient exponent is `9/5`, the
Waldschmidt loss exponent is `2u-1=17/10`, and the remaining slack is only
`1/10`.  A bounded-mode block has dimension exponent `t0=6/5<17/10`, so it
cannot carry the original `N^u` smallness.  An admissible block must have
width exponent `b>1/2`, leaving fewer than `N^(1/10)` independent block
labels.  Adding Euler depth obeys the same conservation law `c+h<1/10`, far
below the `3/5` spectrum.

Taking exterior products does not convert this into a sum-gain/max-cost
argument: determinant-line logarithmic smallness, coefficient heights,
denominators and finite indices all add across blocks.  Direct-sum operator
norms take a maximum only when the gain also takes a maximum.  Therefore the
current toolkit cannot replace one wide-spectrum polynomial by many
constant-spectrum polynomials.  A new shared-cost identity or block-image
incoherence theorem would be required.

## 230. Known multidifferential and theta theories do not remove the rank cost

The binomial spectral rows `binom(E,b)` are an integral unitriangular change
from monomial Euler rows, but the rectangular packet
`D^k binom(E,b)` still has exact rank `(K+1)(H+1)`.  Mahler--Pade matching
therefore returns the `N^(9/5)` interpolation cost; its subcritical
`N^(6/5)` factorial ledger is only an index bound, not a common complex
smallness theorem.  Philippon/Fischler results control exact vanishing and
interpolation, while Mahler--Amice differences have no universal gain.
Katz theta is a finite-place modular-form operator and has no same-object
map from the Roy polynomial or archimedean vector bound.  No inspected
multiderivation theorem constructs `EulerThetaVectorSupplier`.

## 231. A vector Euclidean ball still pays for every Euler component

Writing the `B+1` transverse conditions as one `l2` inequality does not
make them one scalar condition.  A complex rank-`r` ball of radius
`epsilon` has volume `pi^r epsilon^(2r)/r!`; hence the leading smallness
cost remains `2r log(1/epsilon)`.  Product discs, RMS normalization,
Parseval, a normalized Fourier transform and Bombieri weights change only
lower-order determinant terms.  For the full Euler packet `rho=3/5`, the
current Minkowski resource permits only `v<11/10`, below the required
`u=27/20` by `1/4`.  At `v=u`, the effective-rank exponent must be below
`1/10`.  A valid vector supplier therefore needs a genuine rank collapse or
an external arithmetic norm identity, not vector packaging.

## 232. Tensor Euclidean spectral prices do not detect complex smallness

The OpenAI Euclidean tensor-price theorem assigns a shared `q`-label the
organizational cost `W(S) log_2 q`.  Taking `q=B+1` therefore costs only
`O(log B)` times the mean width, but this diagonal label is not the list of
`B+1` independent Euler functionals.  More decisively, every spectral price
is invariant under nonzero local scalar multiplication:
`H(lambda T;x)=H(T;x)`.  It cannot distinguish `T` from
`exp(-N^u)T` and so cannot prove the required archimedean smallness.  The
Euler/Pascal map has rank exactly `B+1`; even the optimal unitary Fourier
model retains `B+1` singular values equal to one, while exterior powers and
Bombieri--Vaaler record the same row-rank product.  Tensor spectral geometry
can organize a future supplier but is not itself that supplier.

## 233. A fixed relation quotient helps only after certificate-specific rank collapse

There is a real positive toy case.  On a fixed reduced curve quotient with
coefficient-valued normal-form observations, Hasse sampling recovers the top
coefficient with unit Smith form; ordinary derivatives cost only `A!`, so
the logarithmic inverse cost has exponent `6/5<u`.  The actual Roy/Rees
target is different.  A relation among the logarithmic base variables does
not identify the `B+1` auxiliary `W` modes, and the section-valued map
`P -> ((D^kP)(Z,c))_(k<=B)` remains injective.  The relative-Rees repair
retains all `H=B+1` normal layers and has rank
`Theta_G(A(B+1))`, restoring exponent `9/5`.

This failure is exact: below the Hilbert-length cutoff, Noether-coordinate
Hermite products give kernels with nonzero top coefficient, and
`P_K=W-sum_(r<K)Z^r/r!` has its first `K` tangent `D` jets zero at `(0,1)`
while `E P_K=1`.  A surviving quotient must therefore be predeclared over
the rational/number-field lattice, preserve the Roy certificate, annihilate
these explicit kernels, make the needed Euler row observable, and have
inverse height `o(N^u)`.  No present reduced relation or Rees endpoint has
all of these properties.

## 234. Complex-time periodicity gives an exact Euler recovery formula

The complex `D` flow preserves `W exp(-Z)`, whereas pure `E` rotation changes
that invariant, so complexification alone is not a second direction.
Nevertheless integer Euler spectrum gives a useful exact identity.  For
`A+1` times `t_l=i(theta+2 pi l)`, Lagrange interpolation in the polynomial
`Z` coordinate cancels its displacement and yields

```text
sum_l w_l exp(i(theta+2 pi l)D)=exp(i theta E)
```

on the full bidegree box.  Its sample count and logarithmic coefficient cost
have exponent `6/5<u`.  The samples, however, reach imaginary height
`Theta(A)`, beyond the present disk radius exponent `33/50`.  The restricted
orbit is a confluent exponential polynomial of total order
`(A+1)(B+1)`, so Turan--Nazarov continuation to that height loses exponent
`9/5`.  Local `D` jets obey the matching lower bound
`deg q>=A(B+1)+1`.  The new positive interface is therefore a same-polynomial
long-imaginary-`D`-orbit estimate with loss `o(N^u)`; standard Cauchy,
three-lines, Fock, heat and theta periodization do not supply it.

## 235. The relation curve exposes Euler as the difference of two lifts

For a predeclared relation `G(U,V)=0`, the Jacobian tangent field
`T_G=G_V partial_U-G_U partial_V` is rational and legitimate.  Its two
natural lifts satisfy, on a Roy node,

```text
T_exp P=lambda D P,       T_alg P=lambda partial_Z P,
(T_exp-T_alg)P=lambda E P.
```

The exponential-compatible lift inherits Roy smallness but does not descend
through the fixed numerical relations for `2,3`; the algebraic lift descends
but has no smallness theorem.  A curve has generic tangent rank one, and
Gauss--Manin or curve `D`-modules add only fixed-rank zeroth-order mixing to
that one principal symbol.  Thus the desired transverse operator is exactly
the difference of two incompatible lifts.  Simultaneous smallness of both,
not another Jacobian syzygy, is the remaining theorem.

## 236. Random analysis cannot compress the unrestricted Euler spectrum

For a fixed vector, random projections can estimate a norm, but they do not
make the new observations small.  If projections are declared before the
Roy polynomial is selected, fewer than `B+1` rows leave an adaptive kernel.
The full Euler sphere has Gaussian width squared `Theta(B)`, so uniform
control retains rank exponent `3/5`, not the allowed `<1/10`.  No proper
subset of Fourier rows exactly selects even one coordinate on the full
spectrum.

Compressed sensing helps only after a pre-existing sparse class is proved.
For `k=N^kappa` modes, random recovery needs `kappa<1/10`, while the current
Roy selection dimension requires `kappa>1/2`; the chambers are disjoint.
Small-ball estimates, the large sieve, Dvoretzky sections, random signs and
random auxiliary coefficients do not reverse these quantifiers.  A random
route now requires a predeclared arithmetic class of Gaussian-width-squared
exponent below `1/10` that still contains the same Roy-small certificate and
admits an exact integral Euler decoder.

## 237. Periodic recovery has no hidden Roy parameter chamber

Let `r=s0-1`, `h=u-s0`, `w=1+t0+t1-2u` be the positive Roy slacks.
If the periodic samples are required to lie directly in the known disk,
add `a=u-s1-t1>0` and `q=s1-t0>=0`; then identically

```text
r+h+w+a+q=0.
```

If long continuation is allowed but its full confluent cost is required to
be subcritical, put `c=u-t0-t1>0`; then

```text
r+h+w+c=0.
```

These are exact Farkas contradictions.  In particular every admissible Roy
tuple has `s1<t0` and `u<t0+t1`.  Letting exponents depend on `N` and approach
the boundary is not part of the fixed-tuple theorem and, even formally,
does not turn the present continuation ledger into `o(N^u)`.  A successful
route must improve the analytic loss itself rather than retune the five
exponents.

## 238. Complex-time recovery obeys a radius--rank uncertainty principle

An exact formula with the minimal `A+1` point values is rigid: Vandermonde
uniqueness forces every time to satisfy `exp(t_l)=exp(i theta)`.  Hence the
node diameter is at least `2 pi A` and the containing radius at least
`pi A+O(1)`; centered consecutive periods attain it.  For arbitrary `m`
complex nodes carrying derivative depths `0,...,K-1`, dualization gives an
exponential polynomial whose derivative has multiplicity `A` at each
integer `0,...,B`.  Tijdeman's zero bound yields

```text
A(B+1) <= 3mK+4B rho.
```

Inside the current Roy radius this forces `mK` to have exponent `9/5`.
An exact small-radius `q`-Hermite construction attains the product-rank
alternative, but its confluent conditioning/denominator ledger is
supercritical.  Infinite Gaussian or theta weights cannot truncate to
sub-`A` effective periodic support with exponentially small uniform error.
Thus changing nodes or bases only trades radius for product rank.

## 239. Integer frequencies expose a period-cell observability candidate

For fixed phase `phi`, the integral Euler spectrum gives the exact identity

```text
f(i(phi+2 pi ell))=sum_(a=0)^A h_a(phi) ell^a.
```

So translation between complete period cells has degree `A`, not generic
dimension `AB`.  This is a genuine structural gain, but exact recovery
still needs `A+1` cells while the Roy disk contains only `O(N^s1)=o(A)`.
The coefficient-height estimate gives the unobserved cells only an unsigned
ceiling of exponent `6/5`; it cannot propagate the negative `N^u` exponent.

At a root-of-unity phase, each distant value is a polynomial in one chosen
branch of `log(3 zeta_M^a)` over the growing cyclotomic field
`Q(zeta_M)`.  It is still nonalgebraic, so the ordinary product formula does
not apply directly; treating it as an arbitrary two-period value is an
unnecessary overstatement.  This suggested
`ArithmeticPeriodCellObservability`, requiring the same selected Roy
polynomial to remain small at all `A+1` cells and all Fourier phases.  The
same-object escape audit below proves that this all-phase statement is
false.  Period cells remain useful only inside a signed/exterior consumer or
a phase-specific construction that does not demand scalar propagation of
the complete packet.

## 240. The common Kummer owner exists, but a short cell prefix has no inverse

The complete branch vector is a matrix-coefficient vector of
`U_(A,K)=direct_sum_(j=0)^A M(3)_K^(tensor j)` under one integral unipotent
monodromy orbit.  Orbit values and finite differences are related by a
Pascal matrix of determinant one.  The full evaluation determinant is

```text
tau^(A(A+1)/2) product_(k=1)^A k!,       tau=2 pi i.
```

It is pure Tate and forgets `log 3`.  The unique monodromy-equivariant
rank-one quotient is the leading-coefficient line
`Delta^A C_0=A! tau^A q_A`, which needs all `A+1` cells.  Therefore the
observed prefix of `o(A)` cells has no universal equivariant inverse.  The
unsigned full-vector norm costs exponent `6/5`, but a standard full-rank
exterior comparison costs exponent `12/5>27/20` and cannot be attached to
the single selected polynomial without additional small columns.

## 241. Integrality and coefficient height do not imply prefix observability

For degree at most `A`, height at most `Q`, and the first `r` branch cells,
a Dirichlet construction gives an allowed nonzero integer polynomial with

```text
log max_(0<=n<r)|q(L+n tau)|
 <=-((A+1)/(2r)-1)log Q+O(A log(r+2)+log A).
```

At the current scales its negative exponent is `77/50`, stronger than the
required `27/20`.  Yet finite differences force some later cell to exceed
`k! pi^k` for a `k>=r`.  Thus an integer vector can be extremely small on
the entire observed prefix and then escape.  Smith factors and coefficient
height alone cannot prove even a restricted period-cell estimate; any
surviving argument must use extra same-object structure and must avoid the
all-phase statement refuted below.

## 242. Classical logarithm measures remain quantitatively supercritical

Baker--Wustholz controls linear forms, while the relevant general
polynomial lower bound in two logarithms would already contain their
algebraic independence.  For rational angles, however, each individual
cell is more accurately a one-log value over `Q(zeta_M)`.  The fixed central
one-log measure costs exponent `18/5`.  With prime `M asymp B`, the most
optimistic cyclotomic-norm reduction has field-degree exponent `3/5`, norm
degree exponent `9/5`, and measure-cost exponent `27/5`; known constants are
not uniform in this growing family.  Classical measures therefore neither
fit the `27/20` budget nor propagate upper smallness to unobserved cells.

## 243. The actual Roy polynomial necessarily has a Fourier-phase branch escape

Let `k` be the largest additive degree with a nonzero coefficient row and
take any complete root-of-unity packet of length `M>B`.  Parseval gives a
phase `a` for which the leading coefficient of
`q_a(X)=P(X,3 zeta_M^a)` has modulus at least one.  Its branch sequence then
satisfies

```text
Delta^k q_a(L+i theta_a+n tau)|_(n=0)
 =k! tau^k sum_j c_(k,j)3^j zeta_M^(aj).
```

The Roy disk makes the first `N^s1` cells exponentially small, so necessarily
`k>=N^s1`; the finite-difference row forces some later cell through `n=k` to
have modulus at least `k!pi^k>1`.  This uses the actual Waldschmidt polynomial
with its complete real grid, D-jets and origin filtration.  Therefore the
all-phase `ArithmeticPeriodCellObservability` interface is
`FALSE_AS_STATED`, and any propagation operator on the actual short space
has logarithmic norm at least `N^u-o(N^u)`.

## 244. Cyclotomic vector and adelic normalization do not isolate one branch

Restriction of scalars turns the cyclotomic coefficient module into Q-rank
exponent `9/5`.  Requiring all conjugate branch coordinates to be small has
effective rank exponent `3/5`, for which the present vector-Minkowski ceiling
is only `11/10<27/20`.  Normalized Arakelov degree assigns one chosen complex
place weight `2/d`, so converting a normalized slope back to that place
multiplies the field degree back in.  A correct coherent one-log vector uses
different logarithm arguments at different embeddings and is not a field
trace.  Even with a free global lower bound, sibling isolation costs exponent
`8/5` at the central cell and `9/5` at distant cells.  Trace, adelic slope and
Bombieri--Vaaler therefore do not supply the missing phase-specific readout.

## 245. Phase-specific multiauxiliary selection meets an opposite-sign norm gate

One may repair the false all-phase quantifier by selecting different
auxiliary polynomials and adding `A+1` branch inequalities to each affine-box
problem.  With coefficient-height exponent `delta` and effective cyclotomic
readout-degree exponent `c`, those branch boxes have codimension exponent
`t0+u-delta`, whereas the exact readout has rank exponent `t0+c`.
Dimension can force a selected short direction to survive its kernel only if

```text
delta+c>u.
```

The ordinary cyclotomic norm isolates the chosen embedding at subcritical
cost only if `delta+c<u` (and in fact pays
`c+max(delta,b)` for W-width exponent `b`).  Exterior rank multiplies both
sides equally and does not change the contradiction.  Thus phase-specific
multiauxiliary selection is analytically feasible but cannot be completed by
the current scalar norm; it needs a primitive rational/unit minor or an
independent finite-place gain.

## 246. Joint phase-cell Hankel flattening retains full product rank

Flattening the phase and cell indices produces another sampling of the same
D-flow exponential-polynomial system.  Its generic recurrence/Hankel rank is
`(A+1)(B+1)`, not `A+B`.  With only `r=N^s1` observed cells, algebraic full
rank requires at least `M=N^(t0+t1-s1)=N^(57/50)` phases.  A fixed-Z DFT
would separate the W-spectrum, but Roy supplies sheared D-flow samples, and
the Z-shift leaks every additive jet into every Fourier frequency.

The minimal confluent inverse has logarithmic loss
`Omega(AB log(A/r))`, of exponent `9/5>27/20`.  An explicit
target-specific analytic near-kernel has one normalized fixed-Z Fourier
readout equal to one while its entire initial disk is smaller by the same
scale, so dense coefficient-blind oversampling cannot improve that power.
The witness is not an allowed integer height-`exp(N)` Roy vector; hence the
only unrefuted variant is an `ArithmeticRestrictedPhaseCellFrame` proved on
the actual integral short lattice.

## 247. Exact origin multiplicity enlarges the scalar return disk only to exponent three quarters

The integer-valued origin packet upgrades approximate Roy jets to an exact
zero of order `T=N^(u-o(1))=N^(27/20-o(1))` for
`F(t)=P(t,exp(t))`.  Taylor's formula, with coefficient and spectral height
charged explicitly, keeps the same scalar exponentially small for every
radius exponent `rho<u-t1=3/4`.  This improves `33/50` by `9/100`, but
remains below the additive degree exponent `t0=6/5` by `9/20`.

The limitation is algebraic.  In the capacity range
`T<=B(A+1)+1`, the exact origin-zero space maps onto precisely all
`q(Z)=P(Z,1)` of degree at most `A` satisfying `q(0)=0`.  Origin
multiplicity supplies no further return-coefficient equations and cannot be
iterated as scalar Hermite--Pade propagation through all `A+1` period cells.

## 248. Period specialization has an exact determinant-divisor formula

Let `Delta_(A,B,T)` be the gcd of the maximal minors of the first `T`
origin-jet rows.  For the saturated exact-zero lattice `K`, integral spectral
division proves

```text
[Z[Z]_(<=A):R_c(K)]
 =|c-1|^T Delta_(A,B-1,T)/Delta_(A,B,T),       c!=1.
```

At `c=1` the rank drops from `A+1` to `A` and

```text
[Z Z[Z]_(<=A-1):R_1(K)]
 =(T-1)! Delta_(A,B-1,T-1)/Delta_(A,B,T).
```

The lower-triangular Leibniz matrix for multiplication by `exp(t)-c` has
determinant `(1-c)^T`; after deleting the singular row at `c=1`, its diagonal
is `1,2,...,T-1`.  This explains the observed extra factors `4,3,27`.

Choosing `c=3^n` with logarithmic `n` makes the formal term
`T log|3^n-1|` reach the main `N^u` scale while `n log 3` remains a real Roy
node.  This is the closest current analogue of RH multilevel-theta
amplification, but it is initially an exterior lattice index, not a scalar
divisor of the selected polynomial.

## 249. The largest return Smith factor is not owned by an arbitrary Roy vector

For `R_1`, the exact image is
`Lambda={x in Z^A:Jx in L Z^((A+1)B)}`, with
`L[h,(i,j)]=(h)_i j^(h-i)` and `J[h,i]=i! delta_(h,i)`.  Its index and
coordinate contents are ratios of maximal determinantal divisors.  The Smith
profile is not a simple primorial law: at `(A,B,T)=(2,3,9)` the HNF is
`[[420,210],[0,24]]` and the Smith factors are `(6,1680)`.

More decisively, at `(2,2,5)` the quotient has Smith factors `(2,6)`, while

```text
P=2Z^2+(-16-4Z)(W-1)+(8-3Z)(W^2-1)
```

has all required origin zeros and returns only `2Z^2`.  It can miss the
highest cyclic direction.  Across `c=3^n` the Smith covectors also vary.
There is even one exact-zero polynomial

```text
W^2+16W-17-(8W+10)Z-2Z^2
```

whose returns at both `c=3` and `c=9` have coefficient content only `2`,
although the complete image Smith profiles are respectively `(2,2,8)` and
`(2,2,8192)`.  Thus increasing the level can enlarge the full index from
`2^5` to `8^5` while leaving the same vector in a low-content direction.
Its return has content exactly `2` for every odd `c`, hence for every level
`c=3^n`; the obstruction persists along the entire geometric tower.

Crediting several levels to one auxiliary polynomial therefore requires a
new `SimultaneousPeriodicSmithTransversality` theorem: the same selected
short vector is nonzero in every credited quotient, the quotients map to one
common unsaturated determinant line, and the comparison is charged once.

## 250. Growing top-Smith levels have neither automatic survival nor a literal tower

Division by `exp(z)-c` does give one exact scalar identity.  For every
origin-filtered `P`, an explicit last-jet row satisfies

```text
L_(c,T-1)(R_cP)=(c-1)^T S_P(c),
S_P in Z[c], deg S_P<=B-1.
```

This row is not the abstract highest Smith character.  At
`(A,B,T,c)=(3,4,14,3)` its primitive content is only `4`, whereas the largest
Smith factor is `1536`.  The finite divisor and the Eulerian row height both
have order `T log c`, so the explicit identity has no established strict
product-formula surplus.

For any predetermined `L` scalar highest-quotient reads, rank-nullity leaves
a common kernel in the exact origin lattice of rank at least

```text
(A+1)(B+1)-T-L.
```

With `L=B+1`, this still has active exponent `9/5`.  In the exact window
`(3,6,6)`, the seven characters at `c=3^n`, `1<=n<=7`, are independent, yet
their common kernel has rank `15`; one explicit polynomial has nonzero
returns at `c=3,9` while both highest-quotient reads vanish.

Nor do these return lattices form the RH-style growing carrier suggested by
`2|8|80`: the exact transitions contain
`(H_3^(-1)H_9)_(4,1)=67/2` and
`(H_9^(-1)H_81)_(2,1)=-115/8`.  A valid continuation must therefore either
prove a restricted affine/angle theorem on the actual Roy short lattice or
construct new comparison maps into one common high-rank period lattice,
with every rotation denominator and archimedean Gram cost retained.

## 251. Homogeneous shortness does not force escape from a finite Smith kernel

For each level the correctly typed source row is defined by
`ell_c R_c=D_c g_c`.  The target character `ell_c/D_c` pulls back to the
integer functional `g_c` and is trivial in `Q/Z`; a finite source kernel
requires a separately declared reduction `g_c mod m_c`.  Avoiding the
resulting common source kernel is weaker than hitting a prescribed
residue class, but current geometry of numbers still does not imply it.  For
honest rational rows, a short span of codimension at most `C` is forced to
escape a common kernel of row rank `r` only when `r>C`.  A chosen `B+1`
packet has exponent `3/5` versus `C=2u-1=17/10`, a deficit `11/10`.  Even
using every real Roy grid level gives row exponent at most `s1=33/50` and
still misses by `26/25`.

Finite quotient kernels are harder because they have full rational span.
There is an exact countermodel with

```text
Lambda=Z^d union ((1/2,...,1/2)+Z^d),
Gamma=Z^d,
K={x:||x||_1<=1}.
```

For `d>=3`, `K` contains the full independent set `e_1,...,e_d` and hence
has ordinary last successive minimum at most one, yet it contains no point
of the nonzero `Lambda/Gamma` class; the relative escape minimum is `d/2`.
Thus ordinary minima, large volume, or random combinations cannot establish
top-Smith survival without quotient-image rank or discrepancy input.

The weakest live interface is `TopSmithShortBodyEscape`: prove directly that
the actual Waldschmidt body contains a point with nonzero quotient read.
Useful sufficient inputs are a quotient-sensitive lattice-point count, a
relative escape-minimum bound, or a structured block-incoherence theorem.
Generic affine Siegel or random-angle heuristics do not supply them.

## 252. Natural multilevel return lattices do not yet form an RH-style period frame

All full-rank images `L_c=R_c(K)` lie in the common rational coefficient
space `P_0=Z[Z]_(<=A)`, but their natural inclusions have the wrong sign for
a free gain.  With `deg L=-log covol(L)`,

```text
deg L_c=deg P_0-log[P_0:L_c].
```

Smith/HNF normalization by `H_c^(-1)` makes the level map primitive, but
`det H_c^(-1)=[P_0:L_c]^(-1)` exactly pays back the full finite index.  It
cannot be retained as a second stage contribution.

Putting several levels in a direct sum does not repair this.  The same source
`K` maps diagonally, so the once-paid finite object is

```text
[Sat(Phi_C(K)):Phi_C(K)],
```

not the product of the coordinate indices.  Full comparison over `B+1`
geometric levels has Vandermonde height `Theta((A+1)B^3)`, a superlinear
tower cost that must be retained.

The canonical normalized Gram family is not automatically tight either.  In
the exact `(A,B,T)=(2,2,5)` window, the traceless parts for `c=3,9,81` are
independent, so no nonzero scalar weights make their sum a scalar matrix; the
equal-weight condition number exceeds `2500`.  This refutes the natural
frame, not every possible newly metrized frame.  A valid
`CommonRoyThetaTowerFrame` still needs new labelled correspondences, one
global diagonal-image slope inequality, a controlled near-tight metric, and
the same nonzero Roy exterior class.

## 253. Quotient Poisson summation identifies the exact Smith-escape datum

After explicitly declaring source characters `g_c mod m_c` and their common
kernel `Gamma subset Lambda`, Poisson summation gives an exact formula for the
weighted mass outside `Gamma`.  A nonnegative bump supported in the actual
Waldschmidt body forces escape if

```text
(q-1) fhat(0)>(q-1)E_0(f)+E_1(f),   q=[Lambda:Gamma],
```

and the Gaussian version has an equally exact theta-series criterion after
subtracting its outside-body tail.  The missing input is therefore no longer
generic equidistribution: it is anisotropic separation, in the metric dual to
the thin body, of the nontrivial cosets in `Gamma*/Lambda*`.

Neither the total Smith index nor ordinary successive minima provide this
separation.  A one-thin-axis box can have arbitrarily large volume while all
its lattice points lie in the quotient kernel.  There is also a sharp active
counting obstruction.  Even if every return level
`1<=n<=N^(s1+o(1))` contributes its whole index as an independent cyclic
quotient, the joint modulus has logarithmic exponent at most

```text
u+2s1=267/100 < 270/100=2u,
```

whereas the Waldschmidt analytic-cell count has exponent `2u`.  Thus the
largest-cell quotient argument fails by `u-2s1=3/100` under assumptions more
favourable than are actually proved.  In particular this already grants the
separate source reductions moduli as large as the complete target indices;
the target cokernel characters themselves pull back trivially.  The live positive interfaces are
`SmithFourierTransversality` and `SmithGaussianEscape`.

## 254. Ordinary dual transference can certify confinement rather than escape

The relative dual parameter is

```text
delta_quot=min{||y||_(K polar):y in Gamma*\Lambda*}.
```

Standard covering-radius transference only gives a short vector in `Gamma*`,
which may represent the trivial class.  Even granting the stronger relative
bound `lambda_esc delta_quot<=poly(dim)` does not close the proof.  The polar
of the Waldschmidt body is the absolute convex hull of coefficient vertices
`H_i^(-1)e_i` and analytic vertices `epsilon_r^(-1)a_r`; the latter carry
`epsilon_r^(-1)=exp(N^(u+o(1)))`, exactly the full Roy gain.

An exact integral strip model has every short primal lattice point in the
kernel while the nontrivial character has polar gauge `epsilon/q`; its
ordinary coefficient height can simultaneously be arbitrarily large.  A
short nontrivial dual character is therefore compatible with, and can
explain, primal confinement.  The strict replacement interface is
`QuotientConormalSubcriticality`: the same nontrivial Smith class must have
analytic-row ownership of total logarithmic cost `o(N^u)` and pair
nontrivially with an actual Roy-short point.

## 255. Positive weighting repairs the finite Gram example but not the uniform metric

The earlier equal-weight condition number above `2500` is not a no-go for all
positive weights.  At `(A,B,T)=(2,2,5)` and `c=3,9,81`, the exact rational
choice

```text
(lambda_3,lambda_9,lambda_81)=(1,1/100000,1/292)
```

satisfies `(1/2)I<sum lambda_c F_c<20I`, hence has condition number below
`40`.  This is a real finite-dimensional positive signal.  Conversely, the
common off-diagonal sign pattern `(-,+,-)` prevents any positive combination
from being exactly tight in a diagonal monomial metric.

Choosing `G=sum lambda_cF_c` after seeing the maps is tautological whitening
unless the comparison, determinant, denominator and dual-norm costs of `G`
are charged.  Generic Barthe/Brascamp--Lieb/operator-scaling bounds are
polynomial in the full source dimension; at rank exponent `9/5` they do not
prove an `o(N^(27/20))` certificate and may mix the integral labels.  The
remaining uniform target is `LabelCompatiblePeriodScaling`: one predeclared
labelled metric and positive rational weights with all ownership costs
`o(N^u)`.  `CommonRoyThetaTowerFrame` remains open.

## 256. Owned metric transport preserves Smith escape and Poisson mass

If an invertible map `S` honestly transports the body, ambient lattice,
Smith kernel and test function, then it transports the polar and dual
lattices by `S^(-T)`.  Consequently `lambda_esc`, `delta_quot`, and the exact
outside-kernel Poisson mass are invariant.  The Fourier Jacobian cancels the
covolume Jacobian term by term.

Thus a weighted period metric can expose structure but cannot manufacture
quotient escape.  An `exp(o(N^u))` metric comparison changes logarithmic
dual norms by only `o(N^u)` and cannot remove an analytic-conormal cost
`N^u-o(N^u)`.  A scaling strong enough to remove it pays the same critical
amount in the reverse comparison or endpoint ledger.  The combined live
interface is `LabelCompatibleQuotientConormalFrame`: prove
`LabelCompatiblePeriodScaling` and `QuotientConormalSubcriticality` on the
same predeclared owner and actual nonzero Roy class, without counting a
coordinate change as a second gain.

## 257. The enlarged imaginary period packet is not an enlarged Smith tower

The origin Taylor estimate supplies scalar smallness at
`z=2 pi i n` for every radius exponent `rho<3/4`, but all these points have
`exp(z)=1` and factor through the single return lattice `R_1(K)`.  The
multilevel Smith quotients instead come from real nodes `z=n log 3`, with
distinct parameters `c=3^n`, and remain limited by the real Roy cutoff
`s1=33/50`.

Therefore one may not replace `s1` by `3/4` in the optimistic joint-index
bound.  The imaginary cells add Archimedean evaluations of one polynomial;
they do not multiply finite quotient indices.  A positive interaction would
require a new `ImaginaryRealReturnCorrelation` theorem transferring the
small period values to nontrivial characters of `R_(3^m)(K)` at total cost
`o(N^u)`.  The `3/100` quotient-pigeonhole deficit remains.

## 258. Target Smith characters are not source escape characters

If `D_c` is a selected target Smith invariant and
`ell_c R_c=D_c g_c` with primitive integral `g_c`, then the target character
`ell_c/D_c in Hom(P_0/L_c,Q/Z)` evaluates as the integer `g_c(P)` on every
source vector.  Its pullback is therefore the zero character.  A finite
source quotient must be introduced separately as `g_c mod m_c`; taking
`m_c=D_c` is a second reduction and may not be counted as the pullback of the
target cokernel gain.

In the exact `(A,B,T)=(3,6,6)` packet, seven normalized rows at `c=3^n` have
rational rank seven and full rank modulo every tested prime at least five,
but the canonical rows for `27` and `81` have squared cosine above `0.99`.
Independence is not Fourier separation.  Gaussian kernels and compact
autocorrelation bumps have nonnegative Fourier transforms, so their joint
shifted-coset theta masses cannot cancel across levels.  An aligned body
built from the literal seven rows has a rank-15 exact kernel, arbitrarily
many lattice points, and no source escape.

The remaining signed route is `SignedActualBodySmithFourierCancellation`,
which must construct a nonnegative actual-body bump with a sign-changing
Fourier transform and prove stretched-exponential cancellation on the
correctly typed joint source characters.  Otherwise the route returns to
`QuotientConormalSubcriticality`.

## 259. Degree power weights give a finite positive frame pattern with an integral cost barrier

The predeclared rule

```text
lambda_(3^n)=3^(-2n(B-1))
```

is independent of the selected Roy vector and gives exact inequalities
`(1/100)I<sum lambda_c F_c<10I` in the three adjacent windows
`(A,T)=(2,5)`, `B=2,3,4`, `c=3,9,81`.  Its projective weight height through
`L` levels is `2(B-1)(L-1)log 3`, with active exponent
`63/50<27/20`.  This strengthens the finite positive signal into a natural
uniform candidate.

Literal labelled block scaling does not fit the budget.  After optimal
common power-of-three rescaling, its numerator-plus-denominator determinant
cost is exactly

```text
(A+1)(B-1)log 3 floor(L^2/4).
```

Even two levels have exponent `9/5>27/20`.  Hence the candidate requires
either a `ProjectivePowerWeightedFrame` theorem that never realizes the
weights as a rational block lattice map, or an
`OncePaidPowerWeightDeterminantLine` cancellation.  The exact identity
`F_c=H_c^(-1)E_c P_K E_c^t H_c^(-t)` reduces the analytic problem to the
structured origin-jet projector and HNF shears, but a uniform growing-window
Loewner bound remains open.

## 260. A truncated-log conormal captures an asymptotically full top Smith factor

Writing `X=W-1`, the origin-jet condition is exactly

```text
sum_(i=0)^A log(1+X)^i p_i(X)=0 mod X^T
```

in the truncated rational power-series ring.  Clearing denominators with
`L_T=lcm(1,...,T-1)` gives an explicit primitive conormal.  For `c=3` it
proves, throughout the active full-rank range `T<=B(A+1)`,

```text
D_max >= 2^(T-A floor(log_2(T-1)))=2^(T-o(T)).
```

Thus the earlier determinant warning remains logically necessary, but the
largest factor is now known to contain asymptotically all of the `2^T`
scale.  In the stable range `B>=T`, the full index is exactly `|c-1|^T` and
the product of all non-top factors at `c=3` is at most
`2^(A floor(log_2(T-1)))`, whose logarithm is `o(T)`.

This removes uncertainty about whether a large fixed-level cyclic quotient
exists.  It does not prove that the actual Roy short vector has a nonzero
integer conormal read.  A balanced representative still has only the
critical generic log-height `O(T)`, not `o(T)`.  The sharpened interface
`StableTopConormalCompression` asks for the same order `2^(T-o(T))`, an
`o(T)` labelled-height representative, and nonzero evaluation on the actual
short lattice.  The finite quotient character itself still pulls back
trivially; the useful quantity is the nonzero integer lift of its conormal.

## 261. A full-rank Roy-short family can remain inside the return-zero ideal

For a target conormal `a` of certified order `m`, the integer read
`tau(P)=a R_3(P)/m`, the associated primitive source read `g(P)`, and a
finite reduction `g(P) mod M` must be separated.  Exact nonzero of the first
two is weaker than nonzero residue, while the target cokernel character
itself pulls back trivially.

The family

```text
P(Z,W)=(W-3)Q(Z,W)
```

is an actual obstruction inside the Roy geometry, not an abstract lattice
model.  Applying the same affine-box construction to `Q` of W-degree
`B-1` produces a short span of rank
`N^(9/5+o(1))-O(N^(17/10+o(1)))`; multiplication by `W-3` changes height by
a constant and analytic logarithmic size by only `N^(33/50+o(1))=o(N^u)`.
Yet every vector has `R_3(P)=tau(P)=g(P)=0`.  Since the ideal codimension
`A+1` has exponent `6/5<17/10`, the current short-space theorem cannot force
escape from it.  Nonzero return also does not imply nonzero conormal read in
exact finite examples.

The remaining theorem is `StableTopConormalShortBodySurvival`: construct an
actual Roy-short vector with `tau(P)!=0`.  If a valuation or finite source
class is needed, the stronger `PrimitiveSourceResidueSurvival` must be
proved separately.  Conormal height compression alone does not imply either
survival statement.

## 262. Growing-level conormal compression is an adelic logarithm-approximation problem

For `c_n=3^n`, the truncated-log modulus satisfies the uniform theorem

```text
log m_n=T n log 3-o(Tn).
```

Indeed the complete denominator loss is at most
`A omega(3^n-1)log T=O(An log T)=o(Tn)`.  Thus a genuine principal-scale
cyclic quotient exists even at the moving level `n=Theta(log N)`.

Generic geometry of numbers does not compress its generator: after dropping
even the unit condition, Minkowski gives exponent `A/(A+1)->1`.  The actual
truncated-log character has stronger moment structure.  Every lift of the
same projective character has all Hankel minors divisible by `m_n`; if its
height `H` satisfies `log H=o(Tn)`, then `2H^2<m_n` and those minors vanish
over the integers.  The lift must be an exact rational geometric progression
`b_i=b_0(P/Q)^i`, with

```text
log H(P/Q)=o(Tn/A).
```

Primewise, `P/Q` must simultaneously approximate `log_p(3^n)` for every
`p|3^n-1` with total weighted precision `Tn log3-o(Tn)`.  The interface
`GrowingAdelicLogApproximation` is now proved in the obstructive direction.
The diagonal Pade pairs for `log(1+X)`, used simultaneously at every
`p|3^n-1`, give

```text
log H(P/Q)>=(1/2-o(1))Tn log3.
```

The proof uses one nonzero cross-integer from two consecutive Pade pairs;
the same integer is divisible by the complete moving modulus, while its
Archimedean size costs only `(T/2)log(3^n)+O(T)`.  Therefore every integral
same-character lift has log-height at least
`(1/2-o(1))Tn log3`, and no `o(Tn)` compression exists.  In the hypothetical
Hankel-rigid range the stronger direction `H(P/Q)^A<=H(b)` multiplies, rather
than divides, this lower bound by `A`.  This closes the old same-character
compression candidate negatively; it does not prove short-body survival.

## 263. The projective weighted frame reduces to two explicit uniform estimates

For `B>=2`, put

```text
V_c=c^(-(B-1))H_c^(-1)E_c,
G_L=sum_(n<=L)V_(3^n)P_KV_(3^n)^t.
```

Since every summand is positive semidefinite, a growing-window frame follows
from only two statements: `TwoLevelHNFProjectorCoercivity`, giving
`G_2>=exp(-o(N^u))I`, and `UniformPowerWeightedUpper`, bounding each summand
by `exp(o(N^u))I`.  Positivity supplies the lower bound for every `L>=2`,
while summation costs only `log L=o(N^u)`.  This is a projective analytic
reduction and never realizes the supercritical rational block scaling.

Exact rational certificates support the first statement in the growing-shape
windows `(A,B,T)=(4,2,5),(9,3,12),(16,4,23)`, with lower constants
`1/100,1/100,1/10000` and bounded upper constants.  They are finite evidence,
not a uniform proof.  For an all-`B` statement the exponent must be corrected
to `beta_B=max(1,B-1)`: at `(2,1,2)` the original exponent zero leaves an
exact `1+c^2` direction unnormalized.  The lower estimate, and therefore
`ProjectivePowerWeightedFrame`, remains
open; the upper estimate is proved in Section 265 below.

## 264. Affine conormal selection is an inhomogeneous covering problem

Appending `tau(P)=1` to the Roy box is not legitimate in general: on the
saturated origin lattice `tau=c_tau g`, and an exact audited window has
`c_tau=4`, so that affine slice is empty.  The primitive slice `g(P)=1` is
abstractly nonempty, but applying the homogeneous box lemma inside it only
produces differences with `g=0`; a quantitative inhomogeneous covering
radius is still missing.

Deleting the return-zero ideal does not follow from existing entropy either.
For `(W-3)` the optimistic exclusion condition is
`(A+1)Delta>log B_box`, but the active exponents are `11/5<27/10`, a deficit
of `1/2`.  The exact polar alternative is

```text
1<=||y||_1 epsilon+H||r||_1,   g=A_an^t y+r.
```

No current estimate separates `g` from the analytic row span at this scale.
The live input is `AffineConormalRoySelection(N)`.  Thus
`StableTopConormalShortBodySurvival` and Schanuel remain open even though the
same-character growing-level compression route is now closed.

## 265. The HNF path bound proves the uniform upper frame estimate

The lower column HNF has the exact factorization `H_c=D_cU_c`, where `D_c`
is positive diagonal and `U_c` is unit lower triangular with strict-lower
entries in `[0,1)`.  Expanding `U_c^(-1)` over increasing paths gives
`||H_c^(-1)||_2<=2^A`, without paying `det H_c`.  Since
`||E_c||_2^2<= (B+1)c^(2B)`, the predeclared degree weight proves

```text
c^(-2(B-1))H_c^(-1)E_cP_KE_c^tH_c^(-t)
 <=4^A(B+1)c^2 I.
```

For `c=3^n`, `n<=L`, its logarithm is
`O(A+log B+L)=o(N^(27/20))`.  Hence `UniformPowerWeightedUpper` is proved,
including `B=1` after the already required correction
`beta_B=max(1,B-1)`.

The only analytic frame clause still open is the lower one.  If `mathcal A`
is the vertical stack of the two projected, HNF-normalized maps at `c=3,9`,
then `G_2=mathcal A^t mathcal A` and

```text
Delta_q(mathcal A)/Delta_(q-1)(mathcal A)
 =1/trace(G_2^(-1)).
```

This ratio lies between `lambda_min(G_2)/q` and `lambda_min(G_2)`.
Therefore `TwoLevelHNFProjectorCoercivity` is exactly reduced, up to the
subcritical factor `q`, to the explicit
`TwoNodeConfluentChristoffelRatio`.  Schur complementation removes the
projector and writes the ratio as one full two-node confluent Gram
determinant divided by the sum of its `q` codimension-one row-deletion Gram
determinants.  Positivity, nonzero determinant, distinct top conormals, or a
large Smith factor do not bound this adjacent-exterior ratio.  The lower
ratio and hence `ProjectivePowerWeightedFrame` remain open.

Changing the two fixed levels to `(3,4)` or `(4,5)` makes the principal
return bases coprime and retains good finite numerical Grams, but does not
by itself prove the ratio.  Every identity `2^T x+3^T y=1` has
`|x|>=(3/2)^T-2^(-T)`, so a direct top-factor Bezout extension of deleted-row
minors costs `Theta(T)`, not `o(T)`.  Coprime levels remain viable only if a
fraction-free recurrence cancels the complete top factors before Bezout, or
if the entire cofactor-vector norm injects into the full-minor square sum.

## 267. Canonical Hermite-residue kernel basis

Put `q=A+1`, `D=q(B+1)` and
`Q(X)=product_(j=0)^B (X-j)^q`.  Partial fractions of `X^s/Q(X)`,
`0<=s<D-T`, give `D-T` rational coefficient rows `k_s`.  Their exponential
polynomials have first Taylor terms

```text
R_s(z)=z^(D-1-s)/(D-1-s)!+O(z^(D-s)).
```

They therefore form a complete basis of the origin-jet kernel.  If `v_r`
is the `r`-th origin row and `h_m` is the complete homogeneous function of
the repeated nodes, the stronger exact pairing is

```text
<k_s,v_r>=h_(r+s-D+1).
```

The terminal pairing is anti-triangular with unit anti-diagonal.  This
turns the open lower-frame problem into an explicit Christoffel problem,
but the factorial and node-difference denominators are not free lattice
coordinates and may not be cleared row by row.

## 268. Fraction-free Christoffel recurrence

Writing `delta_T=det(O_TO_T^t)`, `Ptilde_T=delta_TP_T`, and
`R_T=delta_TP_Tv_T^t`, the projection update is the integral identity

```text
delta_T Ptilde_(T+1)=delta_(T+1)Ptilde_T-R_TR_T^t.
```

It remains an integer Riccati recurrence after the actual lower-column-HNF
congruence.  For levels `3,9`, the unresolved lower estimate is exactly

```text
log[delta_T b_3^2 b_9^2 e_(q-1)(N_T)/det(N_T)]=o(T).
```

Literal finite-shape divisibility is false: at `(A,B,T)=(1,2,3)` the
cleared ratio is `83*193*311/[2^2*3^5*5*13*2081]`.  Thus integrality and
positivity do not prove cancellation; the residual valuation must be
controlled asymptotically along the active scaling.

## 269. Complete-return multiplicity versus scalar survival

For `K` distinct levels, the complete-return stack on the origin kernel has
rank at least `qK-T`, and its image on the actual Roy-short span has
dimension at least `qK-T-C_short`.  Taking
`K=N^(kappa+o(1))`, `1/2<kappa<=3/5`, unconditionally forces a nonzero
complete return on an actual short vector.

This does not imply scalar top-conormal survival.  The `K` scalar reads
have rank at most `K`; when `(q-1)K>T`, their common kernel still contains
vectors visible to the complete return.  This is an exact rank separation,
not a missing anti-concentration estimate.

## 270. Derivative top-conormals preserve the large Smith order

Let `D=partial_Z+W partial_W` and
`gamma_(c,h)(P)=a_(c,T) dot R_c(D^hP)`.  On the origin kernel,

```text
|c-1|^(T-h)/gcd(|c-1|^(T-h),L_T^A) divides gamma_(c,h)(P).
```

At `c=3` and `h<=A`, each derivative row retains order `2^(T-o(T))`.
These are genuine Krylov/confluent derivatives of the same polynomial, not
copies of one character.  Every audited exact or modular rectangle has
maximal possible rank.  The square `K=B+1`, `H=A+1` stack has potential
rank `N^(9/5+o(1))`, enough to beat the `17/10` short-space loss.

The truncation defect in the first field is now exact rather than
uncontrolled.  If `u_i=log(1+X)^i mod X^T`, then

```text
(1+X)u_i'-i u_(i-1)=delta_(i,T)X^(T-1),
delta_(i,T)=-i!s(T,i)/(T-1)! !=0.
```

Moreover, in the universal square determinant with independent conormal
coordinates `y_(n,i)`, the coefficient of
`product_n y_(n,0)^(A+1)` is, up to sign,

```text
product_(h=0)^A(h!)^(B+1)
product_(r<s)(c_s-c_r)^(A+1).
```

The actual truncated-log determinant is itself a nonzero polynomial.  At
`c_B=0`, expansion along the last node block gives the exact descent

```text
det M_(A,B)=+/-product_(i=0)^A i!
             product_(n<B)c_n^(A+1) det M_(A,B-1).
```

Its individual level degree is at most `(A+1)(T+B-1)`.  Grid nonvanishing
over `c=p+1`, `N^3<p<2N^3`, selects `B+1` distinct levels with an invertible
square stack; `log c=O(log N)=o(R)` and `p>T`, so every selected derivative
read has exact modulus `p^(T-h)`.  Thus `DerivativeConormalKrylovRank` and
`DerivativeTopConormalShortBodySurvival` are proved for selected levels.
The fixed tuple `(3,9,...)` and fixed-`c=3` survival remain open.

This does not yet supply a product-formula endpoint.  The exact Stirling
coefficient formula replaces the crude `L_T^A` clearing by `(T-1)!`, but the
primitive ratio `a_1/a_0=ell_T(p)` still forces height
`(T-1)log p-O(log T)`, the full finite main scale.  Balancing modulo
`p^(T-h)` can destroy ownership by the Roy-small analytic combination.

For any fixed row-labelled minor the exact quotient polynomial
`Q_(P,h,T)=H_(P,h,T)/X^(T-h)` gives

```text
det Gamma_I=product_((p,h) in I)p^(T-h) det Beta_I.
```

This factorization is proved.  It does not descend to the Smith content of
the whole rectangular packet: an exact `6 x 3` example has Smith factors
`[1,2,4]`, coprime to all selected primes, although every nonzero labelled
minor has its own row factors.  The remaining interfaces are
`PrimeDerivativeConormalAnalyticBridge` for one scalar and
`LabelCompatibleQuotientMinorBound` for an exterior minor.

## 272. Selected-prime survival still lacks an analytic owner

At `p=N^(3+o(1))`, both the finite divisor and the unavoidable primitive
conormal height have leading constant `3` after normalization by
`T log N`.  Roy smallness contributes only `T`, smaller by a factor
`log N`.  A centered residue row preserves the finite character but not the
real moment row `(1,log(p+1),...,log(p+1)^A)`.  Forcing an exact rational
moment row is worse: the Pade lower bound for its ratio is half the finite
scale and symmetric-power ownership multiplies it by `A`.

Thus factorial cancellation alone cannot close the scalar product formula.
A valid bridge must make the same nonzero integer simultaneously inherit
the selected prime-power divisibility and the Roy Archimedean upper bound;
separate representatives or unlabelled gcd content are insufficient.

## 271. Relative HNF transitions remove the obvious top-volume drift

For nested lower-column-HNF bases `H'=HJ`, the factorization `H=DU` gives

```text
||J||_2<=q 2^(q-1)|det J|,     ||J^(-1)||_2<=q 2^(q-1).
```

The exact period-return index formula has a common content ratio

```text
gamma_T=R_(T+1)/R_T,
|det J_(3,T)|=2 gamma_T,       |det J_(9,T)|=8 gamma_T.
```

Consequently `det(J_3J_9^(-1))=1/4` and
`log kappa(J_3J_9^(-1))=O(q+log gamma_T)`.  The unequal top return factors
do not themselves impose a `Theta(T)` relative one-step loss.  The new
finite-node interface is

```text
OriginContentIncrementSubcritical: log gamma_T=o(T).
```

Here `gamma_T` is the ratio of consecutive characteristic increments for
ordinary-derivative integer-valued polynomials on the finite node sets.
Global divided-difference or all-integer derivative bases cannot be
substituted: the latter already costs `log lcm(1,...,T)=Theta(T)`.  Even the
one-step estimate would not close the two-level ratio, because iterating
the crude norm bound costs `O(qT)`; `MixedLevelHNFTransitionChristoffel`
remains open.

## 273. Large-prime origin-content growth is subcritical

For every prime `p>B`,
`v_p(gamma_T)=v_p(floor(T/B)!/floor(T/(B+1))!)`.  Therefore the complete
large-prime logarithmic contribution is at most
`(T/(B(B+1))+1)log T=o(T)`.  Only
`sum_(p<=B)v_p(gamma_T)log p=o(T)` remains in
`OriginContentIncrementSubcritical`; the stronger scanned divisibility
pattern is still conjectural.

## 274. The derivative packet has an inhomogeneous theta recurrence

Writing `Q_h=H_h/X^(T-h)` and
`C_h=sum_i delta_(i,T)q_(h,i)(1+X)` gives exactly

```text
Q_(h+1)=(1+X)((T-h)Q_h+XQ_h')-X^hC_h.
```

This transports `(A_h,E_h,C_h)`, but does not remove its boundary.  All
clean pieces together have rank at most `A`; retaining boundary rank `s`
gives total rank at most `A+s`.  Thus a target rank
`r=(A+1)(B+1)-T` must retain at least `r-A` boundary directions.  Pure
triangular, finite-difference or Vandermonde cancellation cannot close the
product formula.

## 275. RH theta transfer requires one adelic family

The audited Alpoge--Claude mechanism puts finite gauge accumulation and all
archimedean conjugate norm bounds on the same global `B_mu` family, then
compares the same covolume after explicit index, denominator and rank losses.
The faithful Schanuel target is `PrimeDerivativeAdelicPairingBridge`, followed
by `AdelicPairingToPrimeDerivative`: one global pairing/minor must own the
selected finite gain, infinite-place bounds and nonvanishing.  The current
scalar and labelled-minor theorems do not construct that common owner.

## 276. The homogeneous covolume lift is exactly neutral

For the canonical normalized packet `Gamma=M Beta`, every labelled minor
and the full Euclidean Gram satisfy

```text
Delta_I(Gamma)=m_I Delta_I(Beta),
det(Gamma^T Gamma)=sum_I m_I^2 Delta_I(Beta)^2.
```

Thus the finite factor `m_I` reappears with exactly the same homogeneity in
the archimedean covolume.  Dividing it out leaves the nonzero integer
`Delta_I(Beta)`, never an absolute value below one.  Source unimodular
changes preserve this ledger; target concentration either loses row labels
or pays its determinant as a covolume index.  Therefore a pure integral
lattice plus homogeneous Euclidean/Gram pairing cannot instantiate the RH
bridge.  The remaining object must be a genuinely anisotropic Roy analytic
pairing controlling at least `r-A` boundary directions.

## 277. Scalar Pade is not a low-loss theta chain under symmetric power

The diagonal Pade pair is a same-object bridge for `1,log(1+p)`: Taylor
contact supplies the finite congruence and its analytic remainder controls
the same row.  But the functorial lift to `1,log,...,log^A` has moment height
`H(x)^A`, and

```text
det Sym^A(G)=det(G)^(A(A+1)/2).
```

Since `log H(x)>=(1/2-o(1))Tlog p`, this lift is supercritical by a growing
factor `A`.  The remaining Pade target is a nonfunctorial simultaneous
boundary frame of rank at least `r-A`, with one common index/denominator
budget and a Roy anisotropic estimate on the same frame.

## 278. The essential boundary quotient is the typed metric target

For an invertible labelled restriction `Beta_I=L_I+R_I`, define

```text
Y_I^bd=Q^r/im(L_I).
```

Then `dim Y_I^bd>=r-A` and `pi_I Beta_I=pi_I R_I`; the quotient readout is
entirely boundary-owned.  This is the smallest intrinsic target on which an
anisotropic Roy norm can repair the homogeneous-covolume no-go.

The current weighted T2 package is not typed on this quotient.  Its first
missing arrow is a based map from `B_E` or `Y_I^bd` to the assembled T2
source that intertwines boundary evaluation with T2 readout.  Without it,
the pullback Gram is undefined.  A single 45-dimensional local T2 fibre also
cannot cover the growing `r-A` quotient.  The exact open interface is
`BoundaryRoyT2Realization`, as a provider for `QhEhRoyBoundaryBridge`.

Defining the missing metric through `Beta_I^(-1)` is also neutral:
`G_tgt=Beta_I^(-T)G_srcBeta_I^(-1)` makes the operator isometric but changes
the metric determinant by `det(Beta_I)^(-2)`.  The covolume ledger pays the
entire apparent gain.  The Roy metric must therefore be independently
constructed before coercivity on `Y_I^bd` is proved.

## 279. Small-prime half-rank stability is false

After a unit lower-triangular finite-difference transform, adding the node
`B` adds only the blocks

```text
z^i(exp(z)-1)^B,
```

whose row entries are `(n)_i B! S(n-i,B)`.  For `p<=B`, a `p`-power node
shift followed by integral Taylor column elimination moves each new column
to an explicit top-derivative boundary remainder.  These two reductions are
proved.

The scanned candidate was

```text
p<=B and k<=floor((A+1)B/2)+1
 ==> v_p Delta_(A,B,k)=v_p Delta_(A,B-1,k).
```

It is false.  At `(A,B,T,p)=(11,8,47,3)`, an explicit degree-47 product
polynomial is integral with all ordinary derivatives through order 11 on
the old nodes but fails at the new endpoint.  Exact Smith reduction gives
`gamma_47=3`, although `A+1=2 ceil(T/B)` and the proposed factorial
quotient is one.

The proved finite-difference and `p`-adic Taylor boundary reductions remain
valid.  The corrected target is

```text
sum_(p<=B)(delta_p(T+1)-delta_p(T))log p=o(T),
delta_p(k)=v_p Delta_(A,B-1,k)-v_p Delta_(A,B,k).
```

The counterexample does not disprove this asymptotic target.

## 280. The intrinsic boundary adelic bundle is constructed

For a selected invertible minor, choose a full-row-rank quotient matrix
`Z_I` with `ker Z_I=im L_I`.  The section

```text
theta_I=Z_I Beta_I=Z_I R_I
```

has rank `d=dim Y_I^bd>=r-A`.  At a labelled prime `p`, its canonical unit
lattice is

```text
Z_I M_(I,p)^(-1) Z_p^r.
```

If `Delta_J(Z_I)` is a maximal Pluecker coordinate and `a_(p,J)` is the
sum of the labelled exponents on `J`, the exact local index is

```text
e_(I,p)=min_J v_p(Delta_J(Z_I))
       -min_J(v_p(Delta_J(Z_I))-a_(p,J)).
```

This formula is quotient-basis invariant.  Together with the Euclidean
quotient metric induced by `Z_I`, it puts finite divisibility, infinite
norm and rank nonvanishing on the same rational section.  Thus the earlier
typing failure is repaired.

The remaining theorem is now specifically `BoundaryRoyAnalyticEstimate`:
prove a strict full-rank exterior bound for the actual sections
`theta_I(P_j)` in this fixed quotient metric.  Merely rescaling the metric
cannot help, because a weight `t` on all `d` directions changes its Gram
determinant by exactly `t^(2d)`.

An Eisenstein--Pisot restriction-of-scalars variant does not supply this
estimate by itself.  Its local `alpha^n` Smith spectrum is balanced, the
large embedding is not a rational direct summand, and the normalized
`h=0` boundary generally has a nonzero constant term at the small
conjugates.

## 281. Eisenstein--Pisot restriction of scalars is not automatic

For `d=B+1`, the polynomial

```text
X^d-p C^(d-1)X^(d-1)+(-1)^d p
```

is Eisenstein, has one large real conjugate and `d-1` uniformly small
conjugates.  Multiplication by `alpha^k` has the exact balanced local Smith
spectrum.  On the actual block object `K^(A+1)`, the block spectra do
accumulate; the rank-`r` exterior valuation is the sum of the `r` smallest
exponents in their multiset union.

This does not yield an automatic adelic surplus.  A small-embedding
Pluecker coordinate is algebraic, and its full Galois orbit sends every
selected embedding through all conjugates.  The orbit product depends only
on `Norm(alpha)=p`; all `C`-dependent contraction is repaid by orbit members
containing the large root.  Dividing by the common Smith factor leaves a
neutral or positive orbit product.

Therefore the proposed Fitting-plus-small-Taylor bridge is a no-go as
stated.  A Pisot layer remains usable only with a new
`LargePlacePisotCanceller` controlling the complete Galois orbit on the
same exterior object.

## 282. Random exterior selection is conditional, not an analytic estimate

For each selected minor, the fixed Euclidean quotient defines the
basis-invariant exterior variable

```text
Q_I(S)=det((Z_I Z_I^T)^(-1))
       det((Z_I Beta_I S)(Z_I Beta_I S)^T).
```

If one probability measure on the actual labelled minors simultaneously
gives a high-probability lower bound for the exact finite score and a first
moment upper bound for `Q_I`, a one-line averaging argument selects the same
minor with both properties.  This conditional same-minor lemma is proved.

No unconditional provider is available.  Scaling the actual boundary map
leaves every finite score fixed and multiplies `Q_I` by `lambda^(2d_I)`.
An exact rational example also separates Lorentzian volume sampling from
boundary smallness.  The missing input is therefore
`AdaptiveBoundaryJointMomentProvider`, not another matroid selection rule.

## 283. Ordinary multiple orthogonality does not own the boundary section

Rivoal's small logarithmic object is the Cauchy remainder

```text
E(p)log(1-1/p)-Q_E(p)=-integral_0^1 E(t)/(p-t) dt,
```

whereas the exact finite local exponents belong to the actual section
`theta_I=Z_I R_I` with coordinates `p^h E_h(p)`.  Applying the same `Z_I`
does not identify these objects: a formal logarithm coefficient remains,
and changing to the Pade remainder changes the rational section and its
finite lattices.  Perfectness supplies only one denominator line at a fixed
multi-index, not the required rank `d>=r-A` exterior frame.  Thus direct
Rivoal/Nikishin transfer is closed as stated, while
`BoundaryRoyAnalyticEstimate` remains open.

## 284. Small-prime loss reduces to a Hasse residue

Let `alpha_E^O(T)` and `alpha_E^H(T)` be the ordinary- and Hasse-jet
characteristic exponents.  The lattice sandwich

```text
A! L_E^O(T) subset L_E^H(T) subset L_E^O(T)
```

proves

```text
0 <= alpha_E^O(T)-alpha_E^H(T) <= v_p(A!).
```

After summing over primes, the full ordinary-to-Hasse loss is at most
`log(A!)=o(T)`.  Removing the known factorial-quotient baseline reduces the
unproved part exactly to

```text
sum_(p<=B) eta_p log p=o(T).
```

The residue vanishes for `p>B`.  More sharply, if the old Hasse
characteristic depth is at most `floor(log_p B)`, translation by the old
node `B-p^e` proves that adding `B` does not change the depth-`e` local
null ideal.  Hence nonzero endpoint gain must occur beyond the shallow
residue tree already covered by the interval.

The residue is nevertheless real: exact examples have `eta_3=1` and
`eta_3=2`.  The tempting initial-derivative-load formula is false even for
Hasse jets, so arbitrary derivative orders and Schur/Pluecker improvements
must be retained.  Either `eta_p=O(log_p T)` or `eta_p<=v_p(A!)` would close
the weighted target, but neither bound is currently proved.

## 285. The exact Hasse owner is a saturated row-lattice layer

For the Hasse evaluation rows `v_n(E)`, let `L_E(k)` be their integral row
lattice and let `Lambda_E(k)` be its saturation inside their rational span.
If `D_E(k)` is the valuation of the rank-`k` determinantal divisor, then

```text
D_E(k)=length(Lambda_E(k)/L_E(k)),
alpha_E(T)=D_E(T+1)-D_E(T)
          =v_p[Lambda_E(T+1):Lambda_E(T)+Z_p v_T(E)].
```

Thus `alpha_E(T)` is exactly the depth of the newest row in the free
rank-one quotient `Lambda_E(T+1)/Lambda_E(T)`, and the endpoint gain is an
exact lost-layer count.  This formulation retains all arbitrary
derivative-order minors.

The simpler integral zero-polynomial model is false: its correction vector
is restricted to `L_E(T)`, while the true correction can lie in
`Lambda_E(T)`.  The remaining finite theorem is the saturated exchange bound

```text
alpha_(E_-)(T)-alpha_(E_+)(T)
 <= v_p(floor(T/B)!/floor(T/(B+1))!)+ceil(log_p T).
```

This bound is compatible with the certified examples but remains open.

## 286. The logarithmic Hasse loss has an exact LCM operator source

On polynomials of degree at most `T`, translation and differentiation obey

```text
D=log(1+Delta)=sum_(k=1)^T (-1)^(k-1) Delta^k/k.
```

Therefore `lcm(1,...,T)` clears one derivative/difference conversion and its
`p`-depth is exactly `floor(log_p T)`.  This is precisely the residual size
required by the saturated-layer exchange target; a simultaneous clearing for
all derivative orders is much larger and cannot be used.

This operator identity is not yet the exchange theorem.  The old finite window
is not stable under `Delta`: terms crossing the endpoint are not owned by the
old Hasse lattice.  The remaining statement is now the sharply typed
`FiniteWindowSaturatedLogBridge`: after the factorial baseline, the cokernel
between the old and augmented primitive rank-one saturated quotients must be
killed by `lcm(1,...,T)`.  Proving that descent would close the small-prime
weighted residue; it remains open.

## 287. Boundary randomization collapses to one covariance determinant

For the actual fixed quotient owner, put

```text
G_I=(Z_I Z_I^T)^(-1),
theta_I=Z_I R_I,
kappa_I(C)=det(G_I)det(theta_I C theta_I^T).
```

If `X_1,...,X_m` are independent source vectors with raw second moment `C`,
then exactly

```text
E ||wedge^(d_I) theta_I(X_1,...,X_m)||_quot^2
 =m!/(m-d_I)! kappa_I(C).
```

No centering or Gaussian hypothesis is needed.  Christoffel kernels,
Cauchy--Binet, the top exterior operator ideal and random resampling from one
fixed Roy frame are therefore the same functional, not independent gains.
Ambient compression proves

```text
kappa_I(C)<=min(e_(d_I)(R_I C R_I^T),
                   (trace(R_I C R_I^T)/d_I)^d_I).
```

The surviving provider must be joint: the same labelled minor must be
finite-good and have nonzero sampled exterior with positive mass.  Separate
finite-good and survival marginals can be disjoint, and adding zero mass
shrinks the moment and survival probability by the same factor.  Thus the
open analytic input is `BoundaryChristoffelJointKernelProvider`, equivalently
a same-owner boundary energy and anti-concentration theorem.

## 288. A transverse Roy axis returns one conormal line at every order

For a prime relation ideal `p` and a derivation `delta`, there is a canonical
associated-graded readout

```text
rho_h:p^h/p^(h+1) -> S/p,
rho_h([g])=delta^h(g)/h! mod p.
```

It is well defined and `S/p`-linear, and on decomposable classes it is the
`h`-th symmetric power of the first conormal functional
`[f] |-> delta(f) mod p`.  Differential simplicity of the full exponential
axis packet guarantees that some axis and some `f in p` have
`u=delta(f) mod p != 0`.  Consequently

```text
rho_h([a f^h])=(a mod p)u^h.
```

After a fixed generic-LCI localization and inversion of `u`, this returns
the principal line generated by `f^h` isomorphically in every grade.  It does
not return the whole conormal grade: the symmetric power of one scalar
functional has a large kernel in codimension greater than one.

On the generic-LCI associated graded, this readout is integral: extend the
first conormal functional through the symmetric algebra.  The identity
`delta^h(g)=h!rho_h(g) mod p` makes `h!` exact numerator divisibility, not a
new denominator.  The restricted principal flag has the exact lattice
factorization `A_H=B_H diag(0!,..., (H-1)!)`; for a unit transverse scalar,
`B_H` is unimodular.

This still does not identify the restricted conormal columns with the
ambient finite Roy/Hasse row lattice.  Moreover a nonunit transverse scalar
`u` contributes the cumulative inverse cost `u^(-H(H-1)/2)`.  The remaining
`IntegralTransverseHasseOwnerBridge` is therefore a based finite-window
factorization plus ownership of this transverse determinant and the same
Roy-small labelled minor.

## 289. The small-prime endpoint gain is one cyclic truncation kernel

Let `C_-(k)` and `C_+(k)` be the old and endpoint-augmented Hasse column
lattices.  Coordinate truncation gives an exact sequence

```text
0 -> K_k -> C_+(k+1)/C_-(k+1) -> C_+(k)/C_-(k) -> 0,
```

where `K_k` embeds in the last-coordinate line and is therefore cyclic.  Its
length is exactly

```text
alpha_(E_-)(k)-alpha_(E_+)(k).
```

Thus the desired exchange loss is no longer an opaque difference of four
determinantal valuations.  It is the length of one cyclic extension class,
bounded by the exponent needed to extend all old-window integral Hasse jets
to the new endpoint.

The stronger claim that the entire endpoint quotient is killed by the
`p`-part of `lcm(1,...,T)` is false.  At
`(A,B,T,p)=(16,7,51,2)` its exact exponent is `6`, while
`floor(log_2 51)=5`; the target endpoint gain itself is only `1` and still
satisfies the desired inequality.

Even the full-quotient ceiling-log bound is false.  At
`(A,B,T,p)=(25,6,78,2)`, satisfying the half-rank condition with equality,
the order-`25` new endpoint column has exact old-lattice order `2^8`, whereas
`ceil(log_2 78)=7`.  The actual cyclic truncation-kernel gain is only `2`,
equal to the factorial baseline `v_2(13!/11!)`.  Therefore the remaining
finite theorem must address that cyclic kernel directly, or quotient out a
proved baseline owner before applying a logarithmic residual estimate.

## 290. The Schanuel defect forces a multiaxis conormal rank

At the generic smooth point, the `ell` exponential axis fields are linearly
independent in the ambient tangent space, while the relation tangent space
has dimension `d<ell`.  Their projection to the normal space consequently
has rank

```text
r>=ell-d.
```

Dualizing gives the same lower bound for the combined conormal Jacobian
`[f] |-> (delta_1 f,...,delta_ell f)`.  After a generic-LCI localization and
inversion of one nonzero `r` by `r` minor, its degree-`h` symmetric Hasse
return has rank `binom(h+r-1,r-1)`.  Thus the defect supplies at least
`ell-d` independent transverse axes and all symmetric conormal monomials,
not merely one principal line.

This is still a localized rank provider.  `IntegralMultiaxisConormalOwnerBridge`
must own the Jacobian-minor powers on the actual saturated finite window and
retain the same Roy-small labelled boundary exterior.

## 291. The scalar Roy packet collapses the multiaxis symmetric block

For the existing scalar auxiliary polynomial,

```text
delta^alpha q_(m,k)=m^alpha q_(m,k+|alpha|).
```

At one fixed node and total order `h`, all multi-index derivatives are
multiples of one scalar value, so their analytic rank is at most one.  At an
axis node `e_j`, every genuinely mixed derivative vanishes.  Consequently
the generic conormal rank `binom(h+r-1,r-1)` cannot be counted as independent
Roy-small rows in the current construction.

Using that full rank requires `MultiaxisRoySymmetricProvider`: a tensorized
or genuinely multivariable *linear* auxiliary lattice with new small-value,
height, integrality and same-owner exterior estimates.  Until then, the
one-axis principal return is the only compatible rank shape, and even it
still needs the based finite-window same-owner factorization.

## 292. Nearby integer-valued-polynomial theorems have different owners

The literature boundary is now explicit.  Bhargava--Johnson removed
orderings control all mixed cross-node divided differences; nodewise Hasse
integrality is strictly weaker.  Klingler--Villanueva prove finite-set
ordinary-derivative Hermite gluing and ideal-generator bounds, not truncated
Smith depths.  Farhi's `lcm(1,...,T)` theorem acts on polynomials
integer-valued on every integer, where translation has no endpoint boundary.

None of the audited theorems controls the cyclic truncation kernel or the
quotient remaining after the factorial baseline is removed.  They motivate
`FiniteWindowSaturatedLogBridge` but do not prove it.

## 293. Split principal Roy jets identify the graded flag, not ambient rows

On a split principal chart with a chosen section, the truncated Taylor lift

```text
Theta_H(P)=sum_(h<H) f^h sigma(delta^h P mod p)
```

identifies the ordinary Roy jet coordinates with the principal associated-
graded flag by the identity matrix, on the same columns and prefixes.  The
conormal readout then contributes only `diag(1,u,...,u^(H-1))`, where
`u=delta(f) mod p`.

This does not identify ambient ordinary derivative rows with graded
extraction.  For `p=(x)`, `delta=partial_x+partial_z`, `P=z`, and `H=2`, the
graded coordinates are `(0,1)` while the ambient derivative of the Taylor
lift `z+x` is `2`.  Hence the constant principal-flag factorial matrix and
the Roy row factorial have equal determinant costs but different owners.
Arbitrary-relation totalization preserving the actual labelled finite window
remains open.

## 294. The cyclic endpoint gain has an exact residual ideal owner

For a node set `E`, define

```text
J_E(T)={z in Z_p : z e_T belongs to C_E(T+1)}.
```

Then `J_E(T)=p^alpha_E(T) Z_p`, and for the old and endpoint-augmented node
sets the cyclic truncation kernel is exactly

```text
K_T=J_+(T)/J_-(T),
length(K_T)=alpha_-(T)-alpha_+(T).
```

Dually, `alpha_E(T)` is the denominator depth of the leading-coefficient
functional on the bounded-degree nodewise Hasse-integer-valued polynomial
lattice.  This removes all unrelated torsion in the full endpoint quotient
from the target.

The proposed replacement `length(K_T)<=v_p(A!)` is nevertheless false even
at exact half rank.  At `(A,B,T,p)=(3,15,30,5)`, the four exact Smith lengths
give `(alpha_-,alpha_+,length K_T)=(5,4,1)`, while `v_5(3!)=0`.  Thus neither
the full endpoint quotient nor its cyclic kernel is controlled by `A!`.
The surviving obligation is the original factorial-baseline-plus-logarithmic
saturated-layer bound on this residual-ideal ratio; the failed statement is
the stronger `A!` annihilator shortcut.

## 295. Finite differences expose a log-Toeplitz endpoint module

Integral falling-factorial row operations and integral node finite
differences transform the consecutive-node Hasse matrix into

```text
diag(0!,1!,..., (k-1)!) C_B(k),
C_B[n;(m,i)]=[z^n] z^m log(1+z)^i/i!.
```

Both changes are unimodular.  Adding the endpoint is therefore exactly the
addition of the block with shift `m=B`.  The common row factorial contributes
to each individual determinantal divisor, but its adjacent contribution
`v_p(T!)` cancels exactly between the old and augmented endpoint systems.

The identity `z=exp(log(1+z))-1` also gives an exact zero range:
if `B+q>T+1`, every new endpoint block is an integral combination of the old
`m=B-1` block modulo `z^(T+1)`, so the endpoint gain is zero.  Outside this
range, the general determinantal divisors of the truncated log-Toeplitz
module remain unknown.  This is now the narrow algebraic form of the
saturated-layer logarithmic problem.  In this normal form the exact
`(3,15,30,5)` certificate also disproves the half-rank `(q-1)!` endpoint
annihilator; it does not disprove the target with its additional logarithmic
term.

At the first boundary row `T=B+q-1`, the tail is also explicit.  If
`alpha_B(T)` is the old last-coordinate residual depth, then

```text
alpha_(B+1)(T)=min(alpha_B(T),v_p(T!/q!)),
gain=max(0,alpha_B(T)-v_p(T!/q!)).
```

Thus the first nonzero log-Toeplitz tail has no hidden ambient torsion: the
remaining unknown there is only the old residual depth `alpha_B(T)`.

## 296. Arbitrary-relation totalization is exact but provider-conditional

On a localized generic-LCI chart, choose `r` conormal generators and `r`
axes with transverse Jacobian `J` and `Delta=det J`.  If a multivariate Roy
packet supplies the matching symmetric labels, degree `h` placement is the
identity and return is `Sym^h J`.  Hence

```text
det(Sym^h J)=Delta^binom(h+r-1,r),
prefix owner=Delta^binom(H+r-1,r+1).
```

The same labelled finite window merely raises this one owner to the window
multiplicity.  At `r=1` it is exactly `u^(H(H-1)/2)`, so it cannot be charged
again as a separate transverse factor.

The current scalar Roy packet cannot supply the hypothesis for `r>1`: fixed
node and total order have analytic rank at most one, and even two pure-axis
nodes miss the mixed degree-two coordinate.  Koszul or four-face totalization
copies labels but creates no analytic rank.  Thus the relation-side based
factorization is proved, while the full bridge is conditional on a genuinely
multivariate or tensorized *linear* Roy provider with new smallness and height
estimates.

## 297. The critical old residual is one missing-corner integrality lemma

At `T=B+q-1`, the desired inequality
`alpha_B(T)<=v_p(T!/q!)` is equivalent, on the dual Hasse-integral polynomial
lattice, to

```text
Delta^(B-1) f^[q](0) in Z_p.
```

Indeed `f^[q]` has degree at most `B-1` and its top difference equals
`(T!/q!)[X^T]f`.  On the primal side this is exactly
`z^T/q! in M_B(T+1)`.  This identifies the missing corner without changing
owners.

The general statement is now closed.  Put `g=Delta f`; its jets below `q`
remain integral on the first `B-1` nodes and
`deg(g)<=(B-1)+q-1`.  Induction therefore preserves the exact statement and
stops at `B=2`, where the order-zero and order-one jets at node one give a
determinant-one identity.  Expanding that identity for
`Delta^(B-2)f` supplies an integer Bezout certificate in the original Hasse
columns.  Consequently the critical endpoint gain is zero for all
`B,q>=2` and all primes.  The 684 DVR instances are now independent
consistency checks, not evidence standing in for a proof.

## 298. A genuinely linear rank-two Roy provider exists at finite level

For `r=2`, `H=3`, use one integer coefficient lattice in
`Z[X_1,X_2,Y_1,Y_2]` and commuting integral derivations
`D_j=partial_(X_j)+Y_j partial_(Y_j)`.  The six ordinary multijets
`D^beta P`, `|beta|<3`, are linear functionals of the same coefficient
vector.  On the six columns `X^gamma` with matching labels their determinant
is `prod beta!=4`, independently of the node.  Composing with the conormal
return gives the same labelled exterior owner `4 Delta^4`.

Thus there is no finite analytic-rank obstruction in this low-degree model,
and no nonlinear product of scalar values is needed.  A rank-16 minimal box
does give a one-node Dirichlet exponent `Q^(-1/3)`, but two nodes already
exceed that crude dimension budget.  The mult-node Waldschmidt--Roy halo,
its required exponential smallness, relation descent, nonvanishing and
boundary exterior estimates remain open.

## 299. Complete Pascal tail windows are free; only the boundary state can cost

Writing `gamma_i=log(1+z)^i/i!`, the exact integral recurrence is

```text
z^r gamma_i
 =sum_(h>=r) r! S(h,r) binom(i+h,i) gamma_(i+h).
```

Every consecutive `q` by `q` tail window
`(binom(lq+a,i))_(a,i)` has determinant one and integral inverse.  Hence a
complete high-log window creates no local prime loss; only the truncated
boundary state can contribute.

Equivalently, with `theta=(1+z)d/dz`, the integral cascade
`prod_(a<B)(theta-a)^q` kills all old blocks and acts triangularly on the
endpoint block with diagonal `(B!)^q`.  A factor-by-factor "one layer per
scale" argument is false: at `(n,B,q,p)=(4,3,2,2)` the same 2-adic scale is
charged by four copies.  A valid proof must first cancel the complete
unimodular Pascal windows and bound the single residual boundary Smith state.

## 300. Rank-two Taylor-polydisc correlation supplies the linear halo

For the full rank-two coefficient lattice of Section 298, direct independent
binning of all `K^2 M_H` node jets reaches exponent only `18/25`, not the
required `27/20`.  A two-complex-variable Taylor-box argument instead makes
the whole containing polydisc small.  Its sufficient conditions are

```text
2a+2b+d>3u,
u>max(d,a,b+k,h).
```

At `(a,b,h,k,d,u)=(6/5,3/5,32/25,33/50,1,27/20)` the two strict margins are
`11/20` and `7/100`.  The common bin fibre has asymptotically full affine
dimension, so it supplies many independent genuinely bivariate integer
polynomials, all with halo `exp(-N^(27/20+o(1)))`; no products of scalar Roy
values occur.

This closes the analytic smallness budget but not the complete provider.
The coefficient endpoint has a controlled adaptive six-coordinate wedge,
and injective analytic sampling gives some nonzero six-row small-value minor,
but no based determinant-line intertwiner identifies those two output maps.
In particular survival on the prescribed six low multijet labels is still
open.  The remaining Roy statement is therefore a fixed-frame arithmetic
interpolation theorem, not another dimension or smallness estimate.

## 301. Discrete antidifference compresses the Smith tail to a boundary state

For the Hasse-integral polynomial lattice `P_B^q(T)`, forward difference maps
to `P_(B-1)^q(T-1)`.  The unique antiderivative with value zero at the origin
lifts back exactly when its Hasse jets of orders `1,...,q-1` at zero are
integral.  Hence the entire quotient after one node reduction embeds in
`(Q_p/Z_p)^(q-1)`, independently of `B,T`.

Writing

```text
epsilon_B(T)=v_p(T)+alpha_(B-1)(T-1)-alpha_B(T),
```

the adjacent endpoint gain satisfies the exact recurrence

```text
g_B(T)=g_(B-1)(T-1)+epsilon_(B+1)(T)-epsilon_B(T).
```

Thus all repeated `v_p(T)` charges cancel before iteration.  At fixed tail
offset the descent ends in a saturated kernel of dimension between `1` and
`q-1`.  What remains is to show, under the actual half-rank hypothesis, that
these terminal cyclic images share one lcm owner after the factorial
baseline.  The unrestricted version is false: explicit maximal-Pade and
complete-window examples outside half rank exceed the one-lcm or zero-state
claims.  The half-rank constraint is therefore essential, not cosmetic.

## 302. Post-hoc complex interpolation cannot identify the determinant lines

If six independent integer columns have all analytic samples bounded by
`exp(-U)`, their analytic exterior is at most `S^3 exp(-6U)`, while their
integer coefficient exterior has norm at least one.  Any complex inverse
returning the analytic samples to that coefficient exterior therefore has
operator log-norm at least `U-o(U)` and determinant-line cost at least
`6U-o(U)`.  This is critical, not `o(U)`, even when the six analytic rows
are chosen adaptively.  A nonzero complex minor is consequently not an
arithmetic lower bound.  The two ends must be defined as one adelic or
integral-chain determinant class before evaluation.

## 303. A large Taylor-short space need not survive the fixed B3 projection

At an actual integer exponential node `Y_1=c`, the integral triple ideal
`(Y_1-c)^3` is annihilated by all six multijets of total order below three.
Its rank is still asymptotically full and it retains the strict polydisc
volume margin.  Hence the homogeneous Taylor-box fibre may contain many
independent short columns while its fixed B3 wedge is identically zero.
The full B3 map itself has determinant four on the low monomials, so this is
a position obstruction, not label degeneration.

## 304. Quotient-aware homogeneous counting misses by one twentieth

The quotient by that triple ideal has rank
`3(A+1)^2(B+1)`.  Its coefficient entropy has exponent
`2a+b+d=4`, whereas the analytic Taylor boxes have exponent
`3u=81/20`.  Thus the partition can separate all quotient classes before
forming collisions; the fixed-quotient entropy margin is `-1/20` despite
the total volume margin `+11/20`.  Six prescribed B3 classes require an
inhomogeneous covering-radius or transference theorem, not another
homogeneous pigeonhole argument.

## 305. The finite chain template exists; evaluation compatibility is open

For `r=2,H=3`, a split based complex has full owner `4a Delta^4`, adjacent
owner `a`, and a primitive kernel generator.  Forward analytic determinant
metrics use no inverse; the adjacent line correctly keeps one small factor
and weight one.  A genuine contradiction would follow from a normalized
target augmentation satisfying

```text
ev_S=epsilon_T o M,   epsilon_T(E)=1,
```

because `Mz=aE` would force `ev_S(z)=a`, incompatible with a nonzero integer
`a` and `|ev_S(z)|<1`.  Generic small analytic matrices have no integral
split kernel, so polydisc smallness alone does not supply this square.  The
new exact target is `NormalizedEvaluationCompatibleSKI`: actual Roy
evaluation must descend through the relation totalization on the same based
chain, with no post-evaluation complex change of basis.

## 306. Exact reoptimization makes quotient entropy positive

The active exponent system remains feasible after adding the necessary
quotient condition `2a+b+d>3u`.  With `d=1`, exact rational maximin gives

```text
(a,b,h,k,d,u)=(1,7/15,16/15,8/15,1,17/15).
```

Its minimum active margin is `1/15`; the quotient, total-volume, sampling,
and half-rank margins are respectively `1/15`, `8/15`, `2/15`, and `1/3`.
A six-inequality positive linear combination gives the dual certificate
`epsilon<=1/15`, so this common slack is optimal for the declared active LP.
This removes the previous counting deficit but does not prove prescribed
class covering or fixed B3 survival.

## 307. Raw positive Roy jets do not descend through arbitrary relations

In the finite `r=2,H=3` model with relations
`V_i-U_i^2` and non-tangent Roy directions, the common left annihilator of
the two prolonged six-jet relation matrices is exactly the lowest-jet row.
Thus order-zero evaluation descends and is normalized, while every positive
raw ambient jet fails to descend.  A primitive evaluation-preserving
comparison also forces denominator `3`; the integral version scales the
evaluation by three.

The missing positive object is therefore a conormal-corrected dual cocycle,
not another raw Roy row.  It must cancel the prolonged relation images,
expand into the same Roy-small packet with subcritical norm, and assign the
single factor three to the controlled finite isogeny.  Primal square-zero
does not construct this dual cocycle.

## 308. The half-rank Smith defect is a moving cyclic functional

The half-rank window is exactly `T<=B floor(q/2)`.  Discrete antidifference
identifies the dual boundary state as

```text
C_B(T)^dual=Z_p^(q-1)/R_B(T),
R_B(T)=U_q intersect z M_(B-1).
```

The node transition is literal nesting `R_B subset R_(B+1)`, and the
vertical quotient `R_B(T-1)/R_B(T)` is cyclic.  The endpoint gain is the
mixed Smith edge defect of this nested square.  A balanced Pade anchor exists
throughout half rank, but the stronger claim that one lcm kills the entire
`q-1` dimensional boundary state is false even there.  The target must
follow the moving cyclic functional.  All 6363 scanned half-rank instances
satisfy the desired bound, and even the floor-log version, but this remains
finite evidence.

## 309. Positive quotient entropy gives an adaptive integral six-minor

For the reoptimized tuple, the largest Taylor fibre has quotient affine
dimension at least
`R-ceil(log M/log(X+1))`, which tends to infinity because the quotient
margin is `1/15`.  Six fibre differences therefore have independent images
modulo the triple ideal.  In monic quotient coordinates, some adaptive
six-row minor is a nonzero integer with height exponent `d=1<u=17/15`.

This is a genuine arithmetic owner for six sampled-Taylor-small directions.
It still need not survive the fixed B3 projection: a binary integral model
has positive quotient entropy and a unit adaptive minor while every fibre
difference is killed by a globally full-rank fixed six-row projection.  The
remaining interface is restricted invertibility for the actual translated
B3 family, not general dimension counting.

## 310. Graph-conormal completion constructs the dual cocycle algebraically

For relation prolongation blocks `J_i`, adjoining identity return blocks
gives `d_graph=[J;I]`.  Every ambient row `h` then has the unique integral
dual correction

```text
H_h=(h,-hJ),   H_h d_graph=0.
```

For the finite six-term SKI row, the ambient, correction and total `l1`
norms are `10`, `35`, and `45`; clearing the single comparison denominator
three gives norm `135`.  The same block identity works for arbitrary fixed
rank and height, with cost controlled by the relation-derivative matrices.

What remains open is realization inside the actual endpoint.  Formally
adjoining `Cone(id)` changes the based complex until an acyclic stabilized
comparison preserves the determinant consumer and metric, and the corrected
row still needs a same-object expansion into the actual Roy-small rows.

## 311. Contractible stabilization cannot create the missing dual cocycle

The graph-only differential `[J;I]` admits `(h,-hJ)` but changes homology:
in the finite model `(H1,H0)` changes from `(7,1)` to `(0,6)`.  An honest
owner-neutral `Cone(id)` stabilization restores the partner source.  Its
dual equation forces the correction row to vanish, then again requires
`hJ=0`.  Thus a contractible pair preserves the original scalar cohomology
and cannot turn the positive Roy row into a cocycle.

Replacing `I` by `3I` is not a remedy: its torsion is `3^n_ret`, whose
growth is supercritical when the return rank grows.  The literal split
four-face complex also has no hidden rational correction.  Any viable repair
must be a genuinely non-split returned-conormal extension satisfying the two
simultaneous dual equations, plus a separate same-object Roy left-row
identification.

## 312. An adaptive quotient minor need not become B3-transverse at any node

Take one quotient-nonzero polydisc-small integer polynomial `H` and the six
columns `H,X_1H,...,X_1^5H`.  They have a nonzero integral Toeplitz
coefficient minor and remain independent modulo the triple ideal.  Yet at
every translated node their six B3 rows factor through only the three rows
`(X_1^j)`, their first derivatives, and their second derivatives.  Hence the
B3 determinant vanishes identically over the entire node grid.

This refutes transfer of an arbitrary adaptive six-space to some translated
B3 frame.  It does not refute selecting a different six-space from the whole
near-full collision fibre.  Naive zero counting also cannot choose a node:
the exponential-polynomial recurrence order has exponent `a+b=22/15`, while
the grid side has only `k=8/15`.  The remaining theorem must use the whole
collision space and the combined translated B3 sampling map.

## 313. Large-fibre dimension cannot force a full-rank B3 node

For `K^2` six-row node blocks and a collision space of codimension `C`, even
joint full row rank forces one node of rank six only when `C<K^2`; the
threshold is sharp.  At the reoptimized tuple, `C` has exponent `36/15`
while `K^2` has exponent `16/15`.  One can therefore place an abstract space
of the allowed codimension in the common low-B3 kernel, even while the full
higher-jet sampling map remains injective.  Pure dimension, row count, and
abstract injectivity are exhausted; a positive theorem must use the actual
arithmetic/differential position of the Taylor fibre.

## 314. A non-split elementary extension preserves the owner

Let `delta=hJ`, `d=content(delta)`, choose an integral Bezout column `a`
with `(delta/d)a=-1`, and set

```text
C=-delta/d,   X=dE+Ja,   D=[[J,X],[C,0]],
epsilon=(h,d).
```

Then `epsilon D=0`, `epsilon(E)=1`.  If the old endpoint also has an integral
normalized augmentation `lambda J=0`, `lambda(E)=1`, explicit integral
elementary operations fixing `E` reduce `D` to `diag(J,1)`.  Without that
primitive owner split the exact normal form is `diag((I-Eh)J,1)` and the
Smith owner can change; the retained minimal counterexample changes
`(1,1)` to `(1,2)`.  In the checked `r=2,H=3` model the integral augmentation
exists and the Bezout norm is two, so its packetwise result remains valid.

This is a viable replacement for the failed graph-cone stabilization only
after the primitive owner split is supplied.  For growing windows the
interfaces include an all-window saturation certificate, a uniform
subcritical short Bezout theorem for the structured defect row, and
realization of `C,X` in the actual labelled forward closure with the same Roy
analytic left row.

## 315. The non-split Bezout height is subcritical without a rank factor

Every primitive integer row `b` with `M=max|b_i|` has an integer Bezout
column `a` satisfying `ba=1` and `||a||_1<=2M`.  A shortest path in the
Cayley graph of `Z/MZ` gives the nonpivot coefficients, and the maximal
pivot corrects the residue.  The bound depends on entry height, not row
length.

Applied to `b=(hJ)/content(hJ)`, all elementary maps and their inverses have
logarithmic height controlled by `log||h||+log||J||`, which is subcritical
under the active relation-derivative ledger.  In the parabola model the same
two-entry Bezout column has norm two for every checked prefix.  Thus the
growth-height and denominator estimates are subcritical.  The remaining
gates are categorical: prove the primitive owner split, realize the new
rank-one pair and its incidences in the allowed labelled forward closure,
and prove the weighted
metric comparison uses the actual Roy left row.

## 316. Layered Taylor/B3 coloring still requires inhomogeneous covering

Removing six low Taylor coordinates changes only a lower-order entropy term;
the high-tail codimension exponent remains `3u-d=36/15`.  A triangular
finite model has a full-rank combined low/high Taylor map, arbitrarily small
coordinates, and arbitrarily large homogeneous fibres, while the seven
prescribed B3 residue colors occupy disjoint high-tail cells.  Thus neither
positive entropy nor full Taylor rank forces the required multicolor overlap.

The exact remaining analytic statement is a covering-radius theorem for six
specified cosets of the actual Taylor kernel lattice.  A sufficient form
would show each color hits almost every high-tail cell; no such
near-surjectivity, cross-color energy, or transference bound is currently
proved.  Even after covering, the fixed complex B3 determinant still needs
the arithmetic same-owner bridge.

## 317. The non-split pair is legal only after changing the ambient marking

The required stabilizing source is not an integral combination of existing
labels: the old constant image has gcd three, while the new column has
constant coordinate one.  The returned target label is absent as well.
Hence the pair is new, not a relabelling of the split four-face endpoint.

As an absolute based-chain elementary expansion it is valid, torsion-free,
and owner-preserving.  Its collapse on the old ambient jet lattice is not the
identity: it replaces the lowest-jet row by the Roy row through a rank-one
change.  The standard Euclidean or current weighted metric is therefore not
automatically preserved, although exact transport by the unimodular change
is available.  The remaining categorical gate is
`RoyAdaptedMetrizedElementaryStabilization`: prove the actual T2 consumer and
Roy estimates are invariant under this transported metric, with the factor
three charged only once.

## 318. Taylor-kernel covering requires a new dual nonresonance theorem

The augmented lattice for coefficient radius `X=exp(Delta)` and target
radius `epsilon=exp(-V)` has dual vectors

```text
(X(p+A^T q), -epsilon q).
```

Banaszczyk transference therefore requires, for all relevant nonzero
frequencies up to `exp(N^(17/15+o(1)))`, separation of `A^Tq` from the
integer lattice at scale at least `exp(-N^(1+o(1)))`.  Fourier/Poisson,
large-sieve spacing, and inhomogeneous Minkowski return to the same dual
condition.  Standard Liouville/Baker scales are too weak even under an
algebraic surrogate, and the actual Taylor matrix contains transcendental
data.

Thus current transference tools do not prove the multicolor covering.  If a
future theorem supplies it, that settles only existence of six B3-small
columns: transferring their complex determinant to a nonzero integer owner
by inversion still costs `6V-o(V)`.  The chain-level same-owner interface
remains independently necessary.

## 319. Moving cyclic layers require filtered carry, not event counting

For a finite quotient `U/R`, the `p^s` Smith layer has dimension
`#{i:a_i>=s}`.  The vertical quotient in the half-rank relation-lattice
square is cyclic, so its layer is exactly the binary indicator
`1_(s<=epsilon_B(T))`.  This gives an exact scale sum for endpoint gain minus
the factorial baseline.

The naive conclusion is false.  A half-rank square at `(q,p,B,T,s)=(8,2,2,7,1)`
has local scale multiplicity two, and one half-rank diagonal has the pattern
`+1,-1,+1` at the same scale.  Hence positive events cannot simply be counted.
The numerical carry is nevertheless explicit:

```text
tau_s=min(s,g_prev)+min(s,epsilon_new)
      -min(s,g)-min(s,epsilon_old).
```

It has finite support and gives the exact layerwise recurrence.  The remaining
theorem is categorical: realize this carry through the Bockstein connecting
maps of the actual nested lattice square and bound the uncancelled positive
mass by one state per available `p`-power scale.  A 6205-square scan supports
the purely vertical once-paid pattern but is not a proof.

## 320. Roy-adapted rank-one metric distortion is exactly controlled

For the ambient shear `P=I+e_0 v^T`, `v_0=0`, and a positive Gram matrix `G`,
the pullback `P^TGP` relative to `G` has `n-2` unit generalized eigenvalues
and one reciprocal pair.  With

```text
tau^2=(e_0^T G e_0)(v^T G^(-1)v),
lambda_+=((sqrt(tau^2+4)+tau)/2)^2,
```

the exact distortion is `log lambda_+=2 asinh(tau/2)`.  The finite six-term
model has `tau^2=21` in the Euclidean metric.  The Roy functional, determinant
owner, `E`, and `3E` transport exactly, so the factor three is charged only
once.

Literal invariance `P^TGP=G` is impossible for a nontrivial unipotent shear
and a positive form.  Transported invariance is exact, and quantitative
comparison is subcritical if the global T2 Gram has subcritical logarithmic
condition number.  The open input is now the actual stabilized global T2 Gram
and assembly map, not the rank-one shear calculation.

## 321. Primary literature supplies interfaces but neither active theorem

A targeted primary-source audit checked Bhargava's `p`-orderings,
Noferini--Williams Smith forms, Bismut--Gillet--Soule determinant metrics,
Matveev logarithmic forms, Kleinbock--Margulis metric extremality, and
Banaszczyk transference.  No theorem in this set directly supplies either
active missing input.

Ordinary `p`-ordering recovers the factorial valuation for value interpolation
but does not compute the determinantal ideals or Bockstein carry of the
confluent Hasse matrix.  A determinant valuation cannot substitute for the
Smith distribution: `diag(1,p^2)` and `diag(p,p)` have equal determinant
valuation and different layers.

Bismut--Gillet--Soule gives the correct determinant-line anomaly accounting,
but not a subcritical condition-number estimate for the production Gram.
Even an acyclic scalar complex with differential `a` has metric torsion of
size `log|a|`, so acyclicity alone gives no bound.  The literature therefore
sharpens the new theorem statements but does not close them.

## 322. Filtered carry is a Pascal-tail deletion--contraction problem

The actual nested lattice square has a canonical deletion exact sequence;
its moving gain is the length of a cyclic kernel.  Neither a common
`p`-minimizing minor, total positivity, a valuated-matroid exchange axiom, nor
tropical Plucker relations control that kernel: explicit half-rank examples
defeat each proposed shortcut.  Consecutive complete and truncated Pascal
windows themselves are unimodular, so the residual torsion is not the Smith
form of a naked Pascal window.  It comes from the non-transverse intersection
of a Pascal tail with the old saturated lattice.

The surviving algebraic target is therefore the actual Pascal-tail
deletion--contraction map in a Newton basis.  Complete Newton steps pay the
exact factorial valuation; the residual connecting homology must be bounded
as an invariant-factor module, not by counting local signed carry events.

## 323. The residual has several Bocksteins but only one maximal exponent

The proposed unique incomplete Hermite block is false.  At
`(q,B,p)=(9,7,2)`, degrees 23 and 27 give two distinct positive residual
connecting pieces in the same half-rank filtration.  Degreewise the residual
is cyclic of length `eta_t=max(0,g_B(t)-beta_t)`, and the total presentation
is diagonal with entries `p^eta_t`.  Its annihilator exponent is therefore
`max_t eta_t`, not `sum_t eta_t`; the counterexample has nontrivial
presentation `diag(2,2)` but exponent two.

The corrected theorem is the half-rank Newton multi-Bockstein exponent lemma:
identify the Newton-paid subgroup by an actual strict filtered comparison and
prove `eta_t<=ceil(log_p T)` for every degree.  A 6363-instance scan satisfies
the stronger `eta_t<=floor(log_p T)`, equivalently annihilation by
`lcm(1,...,T)`, but this remains finite evidence rather than a proof.

## 324. The global exterior Gram remains untyped, but is not a scalar gate

Local seven-layer Gram bounds do not assemble into an actual global T2 Gram
without a displayed linear assembly and kernel complement.  A scalar transfer
of size two at each window already creates exponential conditioning.  Tensor,
`Sym^2`, and divided-power lifts linearize a quadratic polynomial law, but the
raw additive source lift is nonlinear; pulling its quadratic energy back gives
a quartic form, not a source Gram, and it squares the owner three to nine.

These are genuine obstructions for the exterior/energy route.  They do not,
however, enter a correctly typed rank-one DROC contradiction, which evaluates
one literal scalar before the target shear and uses only its coefficient-body
polar norm.

## 325. DROC cocycle closure is exact, but owner preservation needs saturation

For the checked six-term finite endpoint, the non-split rank-one return is
integrally equivalent to `diag(J,1)`, restricts literally to the Roy row, and
transports source and target metrics exactly.  The cocycle and normalization
identities hold in general, but their former unconditional Smith conclusion
does not.  After eliminating the unit bottom row, the old column `Ja` is
replaced by `Ja+dE`; these two saturated column-lattice extensions need not
have the same Smith data.  A rank-one example changes `(1,1)` into `(1,2)`.

Thus absolute elementary invariance is proved only after a separate
owner-saturation/common-lattice hypothesis, or on the explicitly checked
finite endpoint.  It is not an automatic consequence of the Bezout formula.
The exact necessary and sufficient marked condition is an integral row
`lambda` with `lambda J=0` and `lambda(E)=1`; equivalently `[E]` is primitive
in `B/sat(im J)`, or
`Delta_(r+1)([J E])=Delta_r(J)` with the expected rank increase.  Under this
condition the owner-fixing shear `I-E(h-lambda)` is unimodular and the old
absolute reduction is valid.

The current production grammar cannot compile this pair: its constant-column
image is `3Z`, whereas the required returned column has constant coordinate
one, and no returned target label exists.  One new source and one new target
label suffice for cocycle closure.  Uniform actual-labelled realization, the
Smith owner comparison, and its same-object evaluation incidence remain open.

## 326. A valid scalar owner would bypass both global Gram and full Smith carry

If one actual source vector satisfies

```text
Mz=(a/D)E,  epsilon(E)=1,  ev_Roy=epsilon M,
```

and its Roy expansion has coefficient cost `C`, then
`1/D<=|a/D|<=C exp(-V)`.  Thus the terminal contradiction needs only
`log D+log C=o(V)`.  The active finite model has `a=3`, `D=1`, and `C=10`.
No seven-layer Gram, exterior determinant, B3 inverse, or full filtered Smith
theorem occurs in this scalar inequality.  This is a dependency
simplification, not a proof that the needed same-object vector and commuting
square exist.

## 327. The fixed owner coset is separated from the Roy-short body

The suggested `DirectAffineRoyOwner` covering theorem cannot be supplied after
DROC.  If `L=ker M`, `Mz_0=3E`, and `hY=epsilon M`, then every real point of
`z_0+L_R` obeys `hYz=3`, hence
`||Yz||_infty>=3/||h||_1=3/10`.  It therefore misses the exponentially
shrinking Roy body before integrality or covering radii are considered.  The
positive entropy margin `8/15` only produces homogeneous kernel differences
and cannot force the prescribed owner coset into the zero Taylor cell.

Primitive reduction and unimodular completion do not evade the separator.
Same-object change of basis transports `M`, `Y`, the Gram, and the body
together, leaving owner and analytic values invariant.  A height-one coordinate
swap already shows that changing only the endpoint while keeping the old
evaluation row silently changes the object.

## 328. Adaptive owner compilation is equivalent to the missing nonvanishing

For any proposed adaptive package,

```text
M_z z=aE,  epsilon(E)=1,  ev=epsilon M_z
```

implies `a=ev(z)`.  A nonzero integral adaptive owner therefore exists only
after the selected Roy-short vector is already known to escape the kernel of
the actual evaluation.  Defining a rank-one endpoint from `ev` merely
repackages that nonvanishing and is not an independent compiler.

Moreover, if `ev=hY` and `||Yz||_infty<=exp(-V)`, a nonzero integral owner
forces `log||h||_1>=V`; with denominator `D`, it forces
`log D+log||h||_1>=V`.  Hence no subcritical row can be manufactured after
selection.  The next coherent gate is fixed-row short-body escape: construct
the actual labelled evaluation independently, then prove that the Roy-short
primitive family is not contained in its kernel.

## 329. Adaptive factorial extraction gives a nonzero scalar owner in the finite packet

The square operator--Vandermonde packet has a stronger coordinatewise return.
For every source coordinate `(j,i)` there is a primitive integral row with
`y_(j,i)J=c_(H,j)e_(j,i)^T`, where
`c_(H,j)=3^j j!(H-1-j)!`, and this multiplier is minimal.  Hence every
nonzero integral packet vector has some adaptive coordinate producing the
nonzero integer `c_(H,j)p_(j,i)`.  The complementary coordinate hyperplane is
killed exactly, so the induced rank-one quotient map is multiplication by
`c_(H,j)`.  Its finite valuations and Archimedean extraction-row height belong
to this one integer and can be charged once; `log||y||=O(H log H)=o(N^u)` at
the active tuple.

This closes algebraic nonvanishing and kernel invisibility in the finite
packet, but not the analytic comparison.  The proved Roy halo has not yet
been identified with a uniform small norm on the same based coefficient
packet `JP`, and the adaptive integer is not the fixed owner three.  The next
test is a same-object analytic-to-coefficient Cauchy map of subcritical norm,
declared before the nonzero coordinate is selected.

## 330. A predeclared high-rank packet can force short-body escape

If `S` is the rational span of the Roy-short lattice points with
`codim S<=C`, and a predeclared evaluation packet `E` has rank `R`, then
`dim E(S)>=R-C`.  This bound is sharp.  Thus dimension alone can never force
survival of one fixed row unless `C<1`, but it does force some packet row to
survive when `R>C`; primitive reduction preserves both shortness and the
nonzero read.

For the active R2 exponents the short-space exceptional codimension is
`36/15`.  The fixed DROC row remains unprotected, while the formal
triple-ideal packet rank is `37/15`, leaving a strict `1/15` margin.  A
noncircular scalar route is therefore possible in principle if that packet
is actual-labelled on the same source, every row has a uniform subcritical
halo, and its surviving coordinate feeds the adaptive factorial return.  None
of those same-object identifications is yet proved.

## 331. The one-lcm denominator is formal; saturated staircase descent is open

On degree at most `T`, the finite difference logarithm satisfies
`D=log(1+Delta)=sum_(k=1)^T(-1)^(k-1)Delta^k/k`, so
`lcm(1,...,T)D` is integral and its `p`-valuation cost is exactly
`floor(log_p T)`.  On finite Hasse integer-valued lattices, however,
`Delta^k` lands in the distinct shortened window `I_(B-k)^q(T-k)`.
Therefore clearing operator denominators does not by itself make the sum
descend to one saturated terminal residual.

The precise remaining lemma is finite-window log-staircase descent: after the
Newton baseline is removed, all shortened-window recovery maps must factor
through the same terminal cyclic group and `lcm(1,...,T)D` must act trivially
there.  This would prove the stronger floor-log annihilator.  A balanced
confluent-minor estimate gives an unconditional but much larger bound and
does not close the logarithmic target.

## 332. The adaptive coefficient packet is not the Roy orbit-jet packet

The factorial return reads transverse coefficients of `J_(A,H)P` after the
specialization `Y=3`, whereas the Roy polydisc controls orbit jets of
`P(z,e^z)`.  These are different based outputs.  Already
`P(X,Y)=Y-1-X` has vanishing order-zero and order-one orbit jets at `(0,1)`,
while `P(V,3)=2-V` and `(DP)(V,3)=2` are nonzero.

More generally, if a post-selection linear row recovers any nonzero integral
adaptive coefficient from halo values of size `exp(-U)`, then its norm obeys
`log||b||>=U-o(U)`.  Choosing the nonzero coordinate adaptively does not
reduce this critical inverse loss.  Thus the factorial finite owner and the
packet-rank escape theorem cannot be joined by Cauchy or interpolation alone.
The remaining coherent possibility is a relation-dependent same-object chain
augmentation which identifies the scalar with a Roy orbit row before
selection; this is again an arithmetic incidence theorem, not a norm estimate.

## 333. Relation graph completion preserves rows but cannot supply adaptive owners

For any predeclared row packet `H` and relation boundary `J`, the graph pair
`(J,I)` has the exact cocycle packet `(H,-HJ)`.  This simultaneously closes
all candidate rows with subcritical relation-height cost and no inverse.
However, its restriction to the old object remains exactly `H`: coefficient
rows do not become Roy orbit rows through totalization.

A same-endpoint completion of `K` independent normalized coordinates requires
`K` primitive owner directions modulo `im J`.  The actual endpoint has one
primitive constant owner.  Predeclaring a growing adaptive packet therefore
requires a genuinely new high-rank owner; selecting one coordinate after the
Roy vector is known is not a predeclared chain object.  For rank one the
construction reduces exactly to DROC and its existing normalized-SKI and
label-grammar gaps.

## 334. Raw polynomial restoration cannot prove staircase descent

The shortened-window escape module is
`E_k(T)=I_(B-k)^q(T-k)/I_B^q(T-k)`.  A common projection would need maps
`E_k(T)->C_T` compatible with the endpoint and the cleared logarithmic sum.
Translation retains only `B-k` controlled nodes, while any universal
multiplier restoring `k` missing `q`-jet nodes has degree at least `kq`;
after `Delta^k` it raises the generic degree to `T+k(q-1)>T` for `q>1`.

Thus any proof must construct the projections directly on saturated
Smith/Hermite escape quotients, not on raw polynomials.  A further 6525 exact
instances for `13<=q<=17`, `B<=10` found no one-lcm counterexample, but this
is evidence only.

## 335. The apparent rank-37/15 packet is arithmetic, not analytic

The triple-ideal packet of formal rank exponent `37/15` is the saturated
integer coefficient quotient `Lambda/(Y_1-c)^3 Lambda`.  Its remainder
coordinates do cross the short-space codimension `36/15` and force a nonzero
integer coordinate on some Taylor-small difference, with subcritical change
of basis.  They have no Roy halo.

Conversely, the full grid multijet packet has a uniform Roy halo and many
rows, but no integer return; fixed B3 has only rank exponent `16/15`, below
the exceptional codimension; and finite SKI owns the integer three without a
halo identification.  Thus no current predeclared packet simultaneously has
actual labels, uniform smallness, and a nonzero integer owner.  A
`TripleIdealRoyArithmeticIntertwiner` would have to provide all three on the
same endpoint.  Recovering the arithmetic remainder from halo rows after
selection again costs the full exponent `U`.

## 336. Normalized local staircase projections do not exist in general

The escape modules admit exact Smith presentations, and maps to the terminal
cyclic residual reduce to finite congruence systems.  Those systems are often
incompatible even when the Hom groups are large.  The smallest scanned failure
of an all-window normalized projection is `(q,B,T,p,k)=(8,7,27,2,2)`; failure
can already occur at `k=1`.  An explicit divisible endpoint class explains the
obstruction.

There is a second structural failure.  For `(q,B,T,p)=(9,7,23,2)`, the only
coefficient of `lcm(1,...,T) log(1+Delta)` that is nonzero modulo two occurs at
`k=16>=B`.  Every local shortened-window term `k<B` is therefore vacuous and
cannot carry the terminal class.  The local saturated common-projection
mechanism is refuted.  A possible one-lcm proof must instead retain the
high-difference `k>=B` terms in a global antidifference or zero-window state.

## 337. Triple-ideal descent preserves only the low normal packet

For a split principal LCI with transverse derivative `u`, all orbit jets of
total order below three annihilate `p^3` and descend to the triple quotient;
their B3 normal-symbol owner is exactly `4 Delta^4`.  This cutoff is sharp:
the third derivative of `f^3` is `3!u^3`, so the high-order halo packet does
not descend to the fixed triple quotient.

Consequently even one low packet per grid node has row exponent only
`2k=16/15`, far below the short-space codimension `36/15`.  The apparent
`37/15` quotient rank comes from tangential coefficient multiplicity, not
from normal LCI orbit rows.  Those tangential coefficient reads are integral
but have no halo; orbit evaluations have the halo but lie in a transcendental
residue field rather than `Q` or `Z`.  Generic LCI/Jacobian descent therefore
cannot provide the required high-rank arithmetic-analytic packet.  The new
target is an `ArithmeticTangentialRoyFrame` with more than `36/15` actual
rows, uniform halo bounds, and normalized finite returns on the same endpoint.

## 338. Primitive owner splitting is relative, not a full-endpoint augmentation

The lowest-jet row gives an integral primitive owner split on the bare
relation-Hasse block, its graph-conormal enlargement, and the checked
split-four-face relation boundary, uniformly over Hasse cutoffs.  After
tensoring with production it becomes a vector-valued chain map rather than a
scalar augmentation.  On the complete actual endpoint, `M_q z_q=3E_q`
immediately forbids any row with `lambda M_q=0` and `lambda(E_q)=1`.

Therefore the DROC Smith condition is closed only on the relation subblock.
The actual theorem must be a relative DROC: stabilize that subblock while
extending unimodularly across the production/SKI columns and retaining the
same marked `E_q` and owner three.  A full-endpoint primitive split is not the
right statement.

## 339. Assemble-first antidifference recovers the first difficult terminal class

For `(q,B,T,p)=(9,7,23,2)`, every individual high-difference image quotient is
`Z/2`, yet no compatible termwise projection exists.  Summing all old and new
difference images first produces a global quotient `(Z/2)^8`, exactly of
dimension `q-1`.  An explicit character recovers the terminal class from
`Delta f` and kills `lcm(1,...,23) Df`; it uses the assembled state rather
than the individually primitive `k=16` term.

This is a genuine positive finite model for a global zero-window
antidifference chain.  It does not prove the general one-lcm bound.  The new
target is to construct the `q-1`-dimensional global boundary quotient and its
moving cyclic character uniformly in the half-rank range.

## 340. Ordinary trace and conjugate amplification cannot supply the tangential frame

A fixed Noether normalization has relative degree `O_p(1)`.  Relative trace
can remove that finite algebraic layer at constant cost, but lands in
`Q(T_1,...,T_d)`, not in `Q` or `Z`, and does not enlarge B3 beyond exponent
`16/15`.  To fill the missing `20/15` rank exponent by conjugates requires a
growing extension of exponent greater than `20/15`; under the ordinary
per-conjugate cost model this already exceeds the Roy gain `17/15`.

Trace also has a kernel, norm is nonlinear, and the halo controls one chosen
complex embedding rather than all conjugates.  Specializing the transcendence
basis while preserving `exp(-N^u)` smallness requires the missing anchored
transcendence measure and has critical height.  These are conditional cost
no-go results for standard trace/conjugate constructions, not an unconditional
degree lower bound against a future shared-owner theorem.

## 341. A genuine shared-owner determinant frame has positive formal margin

If one could predeclare a same-object determinant line of rank exponent
`37/15`, with both a primitive arithmetic coordinate and the Roy halo metric,
then its analytic gain would have exponent `37/15+17/15=54/15`, while the
ordinary coefficient-height cost has exponent `37/15+15/15=52/15`.  The
formal strict margin is `2/15`; the determinant route is not ruled out merely
by its rank.

No current object supplies that line.  The arithmetic B3 descent has rank
only `16/15`; the high-rank analytic determinant has no integer owner; and the
formal coefficient determinant has no halo.  A post-hoc interpolation between
the latter two costs the full `54/15` normalization exponent.  Fixed trace
remains function-field valued and growing trace has the preceding conjugate
loss.  The exact positive target is therefore `SharedOwnerDeterminantFrame`,
defined before evaluation with both structures, not an identification of two
independently selected determinant lines.

## 342. Global antidifference characters survive across all tested residual families

The assemble-first construction was extended from one model to all 15 scanned
positive-residual families, including residual exponents one, two, and three.
In each case an explicit character on the global zero-window quotient recovers
the terminal class and kills the cleared logarithm; the extremal
`(q,B,T,p,eta)=(12,10,55,3,3)` works modulo 27.

The quotient itself is not a `q-1`-generator state.  The first counterexample
has eight nontrivial Smith factors for `q-1=7`, and the extremal family has
twenty for `q-1=11`.  It may also be much larger than the terminal cyclic
group.  The correct invariant is the existence of one moving cyclic character,
not a small presentation of the whole global state.  General existence and
the one-lcm theorem remain open.

## 343. Relative DROC has an exact divisibility criterion and stable finite models

Suppose the actual SKI split is `Mz=aE`, and a target shear is
`P=I+Eq` with `qE=0`.  There is an integral unimodular source shear fixing
`z` and satisfying `PM=MS_rel` if and only if

```text
qM is divisible by a in Hom(S,Z).
```

When this holds, `t=qM/a` and `S_rel=I+zt` give the explicit extension.  The
condition is sharp.  For the natural six-row candidate, every actual window
`q=0,...,4` satisfies the required divisibility by three, and the correction
pattern stabilizes for `q>=1` with subcritical finite height.

This closes the finite algebra of relative DROC on the checked windows.  It
does not identify the first six total-target rows with the R2 Roy-halo/B3
orbit rows, nor prove arbitrary-relation all-window compatibility.  That
label-level same-object identification is now the earliest DROC gap.

## 344. Relation-conditioned jet determinant line exists before evaluation

For the rank-two, `H=3` principal-parts complex, the arithmetic normal-symbol
coordinate and analytic B3 wedge can be placed on one determinant line over
the relation function field before evaluation.  The factorial coordinate is
four, and a tangent change `J` acts with character `(det J)^4`, exactly matching
the finite owner `4 Delta^4`.  Thus the earliest shared-line failure is not
the representation character.

The line is over `F=Q(T_1,...,T_d)`, not an integer line, and its primitive
model section is not a nonzero integer scalar.  Standard determinant-of-
cohomology or Deligne metrics average model places and do not control the
specified Roy embedding.  Declaring the Roy wedge to be the norm of a `Z`-basis
is a freely chosen metric; its anomaly contains the full six-column Roy gain.
A naive length-six Chow norm has the wrong tangent character, while the
principal-parts twist repairs the character but not this metric descent.  The
new exact interface is `AnchoredJetDeterminantDescent`.

## 345. The global bridge is an intrinsic maximal-cyclic-image problem

Let `A=W^-`, `D=Delta P_-`, and
`N=W^+ + L_T D_der(P_-)`.  A moving character modulo `p^eta` exists exactly
when the terminal functional on `D` lies in the restriction of the
annihilator of `N` in `A`.  Equivalently,

```text
rho_D in res_D(A^* intersect p^eta N^*) + p^eta D^*.
```

Writing `G=A/N` and `H=(D+N)/N` separates the kernel and extension
conditions.  In all 15 positive-residual families, `H` is cyclic, has the
same exponent as `G`, and the terminal functional kills `D intersect N`.
Thus `H` splits and the moving character extends.  The half-rank assumptions
have not yet been proved to force these properties; the exact remaining
finite-place target is `HalfRankMaximalCyclicImage`.

## 346. The literal first-six DROC row is not the Roy B3 packet

The actual first six total-target labels are production triples `(t,j,r)`
with ordinary-order profile `(3,3,0)`.  The rank-two Roy `B3` rows are
orbit-derivation pairs with total-order profile `(1,2,3)`.  They are not the
same labelled packet.

Below cubic degree there is a comparison matrix of determinant four, but it
cannot extend to the growing object.  The polynomial `(X_1-3)^3` has all six
`B3` jets zero at the selected node, while the candidate coefficient row
reads it as 27.  This is a kernel/type obstruction, not a height loss.  The
finite relative-DROC divisibility calculation remains valid and prefix-
stable, but its candidate target row is not Roy-small.  A repair must emit
genuine orbit rows or use a growing separating packet with a same-object
arithmetic owner.

## 347. Anchored determinant descent is exactly a Green-defect bound

For the primitive relation-conditioned determinant section `delta_N`, the
formal Roy gain has exponent `54/15` and the model-height cost has exponent
`52/15`.  The point-to-model identity gives a contradiction if the Green
potential of `div(delta_N)` at the distinguished Roy embedding is
`o(N^(54/15))`.  This is the exact conditional `AnchoredGreenDefectLemma`.

No standard Arakelov/Deligne, Wronskian, Chow/resultant, or primitive model-
lattice construction supplies that pointwise bound.  A fixed transcendental
point can admit primitive bounded-Mahler polynomials with values smaller than
the exponential of every polynomial in their complexity, so ordinary model
height alone cannot work uniformly.  Equivalently, an adelic atom at the Roy
place must lose exponent strictly less than `2/15`.  The remaining target is
the relation-specific `ActualRoyJetDivisorSeparation` theorem.

## 348. The half-rank operator quotient must first be Delta-saturated

The raw relation lattice `N=W^+ + L_T D_der(P_-)` is not always stable under
`Delta`; the smallest declared scan failure is `(q,B,T,p)=(11,9,45,3)`.
Therefore `A/N` cannot generally be treated as a `Z_p[Delta]`-module.

Replacing `N` by its finite nilpotent closure
`Nbar=sum_j Delta^j N` repairs the type.  In all 16 positive-residual
families, `A/Nbar` is cyclic over the local truncated operator ring, while
the first-difference image remains cyclic of maximal exponent and the
terminal functional descends.  Cyclicity of the operator module alone does
not force this distinguished additive image to be cyclic: already
`F_p[delta]/delta^2` is cyclic as a module but noncyclic additively.  The
correct general target is thus the
`DeltaSaturatedHalfRankMaximalCyclicImage` lemma, including the terminal
kernel condition.

## 349. Genuine folded B3 rows admit a minimal relative-DROC repair

Replacing the first six coefficient rows by genuine scalar-fold orbit rows
`B3` makes mod-three divisibility pass for every checked window `q=0,...,4`.
The original row nevertheless fails owner normalization: its transported
owner value and source-shear determinant are both `-55`, so it is not
unimodular already at `q=0`.

The coefficient-minimal repair is
`h_*=h-e_(0,2)=(1,2,-3,0,-2,1)`.  It gives integral, unimodular,
prefix-compatible source and target shears in all five windows.  This closes
the finite relative-DROC algebra for the currently typed multiaxis
attachment.  That attachment remains a scalar fold `Theta_i=mu_i Theta` of
rank three rather than six.  A full-rank bivariate Roy provider on the actual
source and an arbitrary-window theorem remain open.

## 350. Classical Iwasawa invariants do not control the terminal Smith line

For fixed `(q,B)`, half rank gives only the finite range
`T<=B floor(q/2)`, so the current cutoff system is not an infinite Iwasawa
tower.  Even with an artificial perfect tower, the cyclic torsion module
`Lambda/(p)` specializes to `F_p[Delta]/Delta^n`, whose additive group is
`(Z/p)^n`.  Thus cyclicity over `Lambda`, the characteristic ideal, and the
`mu/lambda` invariants do not force an additive maximal cyclic terminal image.

The terminal finite line is pseudo-null over `Z_p[[Delta]]` and invisible to
height-one characteristic ideals.  Zeroth Fitting ideals are also
insufficient: `(Z/p)^n` and `Z/p^n` have the same `Fitt_0=(p^n)`.  A valid
Iwasawa route must retain a marked finite-error rank-one line and control the
full higher-Fitting/Smith filtration under specialization.

## 351. Two-variable Iwasawa jets give rank six algebraically, not analytically

The local algebra `Z_p[[T_1,T_2]]/(T_1,T_2)^3` has the six expected `B3`
monomials.  Its Hasse owner is one, its ordinary factorial owner is four, and
the two augmentation operators commute, are unimodular, and are compatible
with finite-layer truncation.  The square bivariate coefficient box retains
positive volume margins `11/20` and `8/15` in the two active budgets.

The current actual source has only one orbit operator.  Any two declared
directions factor through `<1,Theta,Theta^2>`, so `B3` rank is at most three.
Recovering an independent infinitesimal direction from translations requires
bandwidth `A`, while the proved halo has `K<A`; continuation to `A` exceeds
the Roy gain by `9/20` or `1/3`.  A genuine bivariate actual source must be
built from the outset.

## 352. Unframed Iwasawa towers cannot see a prescribed complex Roy point

Let `K=Q(T)` and `delta=1-T`, and attach any cyclotomic or Kummer Iwasawa
tower before choosing a complex embedding.  All tower, norm, divisor,
Fitting, characteristic, Coleman, and p-adic regulator data are independent
of `sigma_tau:T->tau`, while `|sigma_tau(delta)|=|1-tau|` can be arbitrarily
small for transcendental `tau`.  This proves an embedding-invisibility no-go
for every unframed tower invariant.

The exact missing cross-place interface is
`FramedIwasawaGreenReciprocity`, also called
`ArchimedeanAnchoredIwasawaControl`: its input must include the actual complex
embedding and logarithm branch, and its output must bound the relation-
conditioned Green defect below the `54/15` Roy scale.  Classical,
multivariable, noncommutative, Coleman, and Ax--Schanuel packages do not
provide that fixed-point metric bound.

## 353. Marked bi-place Iwasawa--Smith tower

The resulting new-tool specification is `MarkedBiPlaceIwasawaSmithTower`.
It combines: actual transition maps commuting with Delta-saturation; a
marked pseudo-null terminal line; full higher-Fitting/Smith control; an
independent two-variable augmentation jet; one primitive finite/complex
determinant section; and anchored Green reciprocity at the Roy embedding.

The marked finite-error control lemma proves that a controlled line
`Lambda/(p^e,T-a)` with complement exponent at most `p^e` gives the required
maximal cyclic direct summand and moving character.  The rank-six
augmentation lemma and the `2/15` determinant margin are also exact.  The
actual marked control tower, bivariate Roy attachment, and bi-place
reciprocity theorem remain open; the framework is a precise reduction, not a
proof of Schanuel.

## 354. Marked maximum-Smith specialization is now exact

For a finite specialization `N=M tensor_Lambda S` over a PID (or primewise
over DVRs), with marked class `x`, put `D_k=Fitt_k(N)` and
`H=Ann_S(x)`.  The marked class generates the largest Smith direct summand
if and only if

`H = D_0 : D_1`.

Equivalently, for `Q=N/Sx`, the entire higher-Fitting staircase shifts:
`Fitt_k(Q)=Fitt_(k+1)(N)` for every `k`.  This is strictly stronger than a
determinant or `Fitt_0` calculation and identifies the distinguished line,
not merely the total module length.

Specialization has an exact control error.  If `L=Lambda m` and `C=M/L`,
then the kernel of `L tensor S -> M tensor S` is the cokernel of
`Tor_1(M,S) -> Tor_1(C,S)`, equivalently `H/J_S` for
`J=Ann_Lambda(m)`.  Thus the finite-level Smith criterion is proved, while
uniform verification of its five matrix/Tor conditions along an actual
MBIST tower remains open.

## 355. The natural fixed-B q-direction is not an Iwasawa tower

For fixed degree cutoff `T`, increasing the jet order gives canonical maps
`Gbar_(q+1) -> Gbar_q` compatible with Delta-saturated relations.  Their
kernel and cokernel have exact intersection/coverage formulas, but the maps
are not uniformly surjective.  At `(q,B,T,p)=(7,7,23,2)`, the source has
trivial 2-primary part while the target is `(Z/2)^8`; the terminal residual
also drops from one to zero.  This failure already occurs when the raw
relation lattices are Delta-stable.

Fixed `T` stabilizes once `q>T`, so it supplies no unbounded variable.  If
instead `T_q=B floor(q/2)` moves with half rank, coefficient truncation does
not preserve the Hasse-integral lattice, already for `q=3 -> 4, B=4`.
Therefore neither q-direction currently gives the control tower required by
MBIST; only finite adjacent-layer comparison survives.

## 356. Natural node deletion is zero on the repaired quotient

For fixed `(q,T,p)`, adjoining a consecutive node gives
`P_(B+1) subset P_B` and the reverse inclusion on Hasse column lattices.
However the repaired relation lattice at level `B` already contains the
whole next-node owner `W_(B+1)` and is Delta-stable.  Therefore right
deletion, left deletion followed by translation `1+Delta`, Pascal transfer,
and every `Z_p[Delta]`-linear combination induce the zero map
`W_(B+1)/Nbar_(B+1) -> W_B/Nbar_B`.

This is incompatible with terminal surjectivity in the exact half-rank
layer `(q,B,T,p)=(8,7,27,2)`, where the target terminal image is `Z/2`.
It does not rule out a genuinely new correspondence not generated by node
deletion and Delta, but it proves that the obvious fixed-q node tower cannot
supply MBIST control.

## 357. p-power and scaling variables do not preserve all required data

For a fixed finite quotient, the canonical layers `Gbar/p^n Gbar` commute
with Delta and preserve reductions of the marked line, but become constant
once `n` reaches the exponent of `Gbar`.  Uniformly scaling every lattice is
canonically the same marked quotient.  The one-sided system
`A/p^n Nbar` is genuinely infinite and has surjective transitions, yet it
activates every unit Smith direction and can turn a cyclic marked image into
`Z/p^n direct_sum Z/p^(n+h)`.

The residual exponent is likewise an invariant, not a layer parameter;
beyond the source exponent a compatible surjective character lift may not
exist.  A viable invented tower therefore needs a canonical rank-one
terminal sublattice `L subset D`, not merely a rescaling, together with a
uniform proof that its image survives relations as the maximal Smith line.

## 358. The marked pro-Smith envelope is canonical but not generative

Given an already strict marked tower, the levelwise images
`L_n=S_n x_n` form the unique smallest sub-pro-system containing the marks.
If every level satisfies the marked higher-Fitting criterion, this is a
pro-Smith envelope; surjective ring transitions make it Mittag--Leffler,
with nonzero inverse limit when all strict marks are nonzero.

This image construction is tautological and supplies no missing arithmetic
mark.  There is no retraction natural under all marked isomorphisms, and a
determinant/characteristic section alone cannot select a line: already the
`SL_2` symmetry of a two-dimensional volume form forbids it.  The analytic
construction must provide an actual compatible module section, its Tor
control, the full Fitting shift, and tower compatibility (AN-M1--AN-M4).

## 359. Every integral prequotient node transfer is obstructed

Let `R_(B+1)` present the next repaired relation lattice.  For any integral
matrix correspondence respecting relations, composition with the current
terminal character is a row `w` satisfying
`w R_(B+1)^t=0 mod p^eta`.  A marked surjection requires `w mod p` nonzero.
At `(q,B,T,p)=(8,7,27,2)`, `R_8 mod 2` is full rank, so the only solution is
zero although the current marked line is `Z/2`.

Thus allowing arbitrary dense, relation-dependent integral transfers does
not repair the node tower; the same next-layer p-primary owner vanishing
occurs in all fifteen audited positive-residual families.  Remaining options
must change the category: a p-denominator with explicit height cost, a
pre-saturation edge complex retaining the boundary class, or an enlarged
owner with nonzero next-layer p-primary content.

## 360. Two-edge memory preserves the first terminal character

Before discarding the intermediate boundary, the edge quotients fit into
`0 -> S_(b+1) -> E_b -> S_b -> 0`, where
`S_b=W_b/W_(b+1)` and `E_b=W_b/W_(b+2)`.  In the first residual family,
`S_7[2]=(Z/2)^8`, `S_8[2]=0`, and `E_7[2]=(Z/2)^8`.  The existing terminal
row therefore lifts uniquely to `E_7` and continues to annihilate the
cleared logarithmic relation.

This is genuine one-step persistence but not transport to the new edge:
every literal chain map into `S_8` kills the class.  The resulting positive
candidate is a fixed-anchor memory filtration `W_7/W_k`, whose long-range
growth and eventual stabilization still require analysis.

## 361. A fixed p-denominator does not consume the exponent margin

The first integral-transfer obstruction forces any rational bypass to have
at least one 2-adic denominator, but at one fixed tuple this costs only
`log 2=N^(0+o(1))`.  If the primitive denominator of the final same-object
consumer has logarithmic exponent `d`, the new height exponent is
`max(52/15,d)` and the remaining Roy margin is
`54/15-max(52/15,d)`.  Thus `d<=52/15` preserves the full `2/15` margin.

Local denominators accumulate only under an explicit sequential composition
with no cancellation; parallel uses or one shared owner may pay once.  This
keeps a rational transfer viable, but its uniform construction and final
denominator owner remain open.

## 362. Mapping cones recover swallowed edge homology but not a tower

For the raw complexes `C_B=[N_B -> W_B]`, the relative cone satisfies
`H_1(C_B/C_(B+1)) = W_(B+1)/N_(B+1)`, with connecting map the identity.
Likewise `Nbar_B/N_B` is exactly the kernel swallowed by saturation.  This
identifies the missing edge information canonically.

However the natural map between successive relative cones is zero in both
chain degrees, so it fails strict mark compatibility.  The cone supplies a
group and connecting morphism, not a canonical element.  A successful edge
tower needs a new correspondence satisfying integrality, saturation,
strict-mark, higher-Fitting, and height conditions EDGE-C1--C5.

## 363. Fixed-anchor memory persists but stabilizes

For fixed `(q,T,p)`, the Hasse lattice `P_k` stabilizes for `k>=T+1` by its
Newton expansion: integral values at enough consecutive nodes make every
finite-difference coefficient integral.  Hence `W_k` also stabilizes, so
`W_b/W_k` cannot be an unbounded Iwasawa direction.

In the first residual family stabilization already occurs at `k=8`:
`W_7/W_k=(Z/2)^8` for every `k>=8`.  The terminal row lifts strictly and
uniquely through the entire constant memory system.  This is a useful
persistence device for an old edge class, but it produces neither growth
nor fresh endpoint classes.

## 364. Rational Edge-Memory Bi-Place Tower

The refined invented tool is `REMBT`: a varying-`(q,T)` tower of relative
edge complexes with rational chain correspondences, strict analytic marks,
Tor and full higher-Fitting control, a final same-object denominator owner,
an actual bivariate Roy attachment, and framed Green reciprocity at the
chosen complex embedding.

Its conditional closure is exact: if the final denominator remains on the
`52/15` height scale and the framed Green defect is `o(N^(54/15))`, the
existing `2/15` gap closes the determinant contradiction.  The finite marked
Smith theorem is proved, but the rational edge correspondence, actual
bivariate attachment, and framed reciprocity remain open construction
problems.  REMBT is therefore a precise research target, not a Schanuel
proof.

## 365. REMBT denominator schedule is feasible

The balanced schedule `B=N^(3/5+o(1))`, `T=N^(27/20+o(1))`, and
`q=2 ceil(T/B)=N^(3/4+o(1))` saturates half rank.  A rank-one Newton
factorial has exponent `27/20`; even the conservative full Mahler or
confluent interpolation determinant has exponent `27/10<52/15`.

Thus factorial and lcm growth do not block REMBT.  The safe full-
interpolation region is `tau<=alpha+beta<=26/15`.  The unresolved
denominator term is the weighted small-prime saturation owner, not the
standard interpolation basis.

## 366. Differentiation supplies a genuine diagonal edge chain map

In divided-power coordinates, ordinary differentiation is the integral
lowering shift and gives
`D:R(q+1,T+1)->R(q,T)`.  It preserves Hasse lattices, endpoint subcomplexes,
the cleared derivative relation, and Delta-saturation.  On the free degree
edge its induced map is an isomorphism, so the earlier zero-map theorem for
filtration inclusions does not apply to every natural operator.

This proves the chain-level part of `RE-1`, not strict marked control.  No
pair with positive terminal residual at both ends was found in the audited
half-rank box, and Tor, higher-Fitting, strict-cycle, and final denominator
conditions remain open.

## 367. A finite marked rational edge correspondence exists

For the presentation-dependent pair
`(q,T,B,p)=(9,22,6,2)->(8,27,7,2)`, the HNF-coordinate rank-one map
`A=e_9 e_11^t` has an integral chain lift `C=X_8^(-1) A X_9`.  It transports
the terminal mark strictly, induces the required rank-one map on the mod-2
Tor kernels, and shifts the full marked Fitting staircase because the two
edge groups are `(Z/2)^7` and `(Z/2)^8`.  In monomial or Mahler coordinates
the common primitive denominator is exactly `192`.

This proves a finite `RE-1`--`RE-5` proxy and shows that the obstruction is
not finite algebraic existence.  It does not give a canonical formula,
compatible maps along an unbounded sequence, uniform specialization
control, or a composition denominator bound.  The uniform REMBT tower and
the analytic `RE-6`--`RE-8` attachment remain open.

## 368. Rank-one chain lifting reduces to relation-content absorption

For full-rank presentations, a rank-one map `A=a b^t` has the unique rational
chain lift `C=(X_t^(-1)a)(b^tX_s)`.  If `X_t^(-1)a=z/d` with `z` primitive,
then `C` is integral exactly when `d` divides `content(b^tX_s)`.  This turns
the first REMBT correspondence condition into a scalar prime-by-prime
divisibility test, while leaving strict marking, Tor, Fitting, and final
height ownership as separate gates.

In the finite positive pair the target denominator and source relation
content are both exactly `2`.  A uniform sequence satisfying this absorption
criterion is not yet proved.

## 369. Natural differentiation has one exact marked positive edge

Positive endpoint residuals alone do not imply strict transport.  For
`(7,9,29,2)->(11,9,33,2)`, both actual edge groups are `Z/2`, but `D^4` is
zero on the groups and on `Tor_1(-,F_2)`; its terminal-character pullback is
also zero.

In contrast, the adjacent active-balance pair
`(14,7,46,2)->(15,7,47,2)` has actual edge groups `Z/16` at both ends.
Ordinary differentiation induces an isomorphism, pulls the common mod-2
terminal character back with unit multiplier `1`, and transports Tor and the
cyclic marked Fitting staircase.  This is a genuine finite natural
`RE-1`--`RE-4` edge.  No compatible unbounded sequence or even a second
consecutive successful edge is proved yet.

## 370. Removed orderings bound but do not identify the Hasse endpoint gain

For `S_B={0,...,B-1}` and `r=q-1`, the relevant lattices satisfy the strict
sandwich
`Int^{\{r\}}(S_B) <= H_B^q <= Int^(r)(S_B)`.  Consequently the
Bhargava--Chabert removed-ordering exponent is a lower bound for the Hasse
exponent, while the ordinary-derivative exponent is an upper bound; the
upper gap is at most `v_p((q-1)!)`.  These bounds cannot be subtracted at two
endpoints to obtain the exact exchange gain.

The exact Hasse exponent is the first difference of a confluent
determinantal divisor, and `eta` is the corresponding four-term difference
minus the factorial baseline.  The half-rank adjacent pair
`(20,6,57,2)->(21,6,58,2)` has positive `eta=1->2`, but differentiation is
zero on the terminal quotient because its multiplier `58` supplies exactly
the fatal 2-adic factor.  Thus positive residual availability and strict
transport are logically distinct.

## 371. Exact cyclic derivative strict-mark/Tor criterion

For cyclic primary edge groups of lengths `h_s,h_t`, let
`s=v_p(T+1)+alpha_t^- - alpha_s^-` be the derivative scalar order in the
canonical terminal generators.  Strict mod-`p` marking holds exactly when
`s=0`.  The induced `Tor_1(-,F_p)` chain scalar has order
`s+h_s-h_t`; consequently strict marking and nonzero Tor transport hold
simultaneously exactly when `s=0` and `h_s=h_t`.

This reduces the natural cyclic tower search to equal actual Smith lengths
plus a unit scalar at every consecutive edge.  The finite `Z/16` edge passes;
the `(20,21)` half-rank residual pair fails.  Infinite concatenation remains
open.

## 372. Confluent scale-translation spectral bridge for RE-6

On bidegree `(A,B)` Roy coefficients, the actual orbit step
`S_U:P(Z,W)->P(Z+U,2W)` has minimal polynomial
`product_(j=0)^B (X-2^j)^(A+1)`.  Its generalized `2^j` eigenspace is exactly
the `W^j` block.  Hermite--CRT projectors therefore recover every `W`-degree
block from the one orbit operator, and a terminating block logarithm recovers
`partial_Z`; together with the block label `j`, this recovers the two
directions in the Roy operator on one selected coefficient object.

A one-projector orbit-polynomial denominator has safe logarithmic scale
`O(A B^2)`, exponent `12/5` at the full Roy scales
`A=N^(6/5+o(1)), B=N^(3/5+o(1))`, below the final `52/15` allowance.  The missing
analytic supplier is now explicit: theta lifting must provide the order
`0,...,A` generalized-eigen jets at the `B+1` scale nodes without multiplying
the orbit range by `A`, and Roy smallness must survive the resulting
confluent functionals.  This is a conditional RE-6 bridge, not its closure.

## 373. Existing finite Roy quotients cannot own the natural order-16 edge

The successful derivative edge has marked group `Z/16` at both ends.
Existing concrete post-quotient Roy candidates have 2-primary exponent at
most four: the CommonRoy endpoint is `(Z/4 x Z/2)^5`, the CRC/WMTT cokernel
is `Z/2 x Z/2 x Z/4`, and the coordinate-prime production cokernel is
`Z/4`.  None can strictly receive the order-16 mark; the free CommonRoy
active quotient receives any finite group only by zero.

The HNF rank-one order-two edge has no exponent obstruction, but its Hasse
HNF labels have no emitted based maps to the Roy multiplier/orbit-jet source
or common saturated target.  Hence RE-6 must be attached before taking the
current finite Roy quotients, through explicit source and target commuting
maps.  Abstract Smith isomorphisms are insufficient.

## 374. Marked orbit homotopy pullback replaces impossible quotient injection

Define `MOHP=Cone(C_Hasse direct-sum C_Roy -> C_orbit)[-1]`, using literal
maps to the same confluent scale-translation orbit-jet complex.  A Hasse mark
and Roy analytic class lift to `MOHP` exactly when their orbit images agree.
Its determinant line is
`det C_Hasse tensor det C_Roy tensor (det C_orbit)^(-1)`, so the common orbit
cost is owned once.

The finite pullback `(Z/16) x_(Z/2) (Z/4)` has order 32 and retains a coupled
element of order 16, proving that the endpoint exponent mismatch is not a
categorical obstruction to prequotient gluing.  Actual nonzero maps from the
Hasse and selected Roy complexes to the orbit complex remain open; zero-map
or post-hoc direct-sum versions are explicitly inadmissible.

## 375. Spectral bridge literature and sampling boundary

Hermite primary projectors, the terminating unipotent logarithm, and finite
translation calculus are classical and consistent with Mahler--Amice finite
operator calculus.  The new content is only the proposed same-object
Schanuel interface.  On the explicit `W`-graded coefficient module the
projector denominator is one; `O(A B^2)` is the cost of reconstructing one
projector from orbit powers.  Rational or symbolic translation steps require
a height/localization owner.

Generic scalar orbit data form a confluent Prony system and require
`(A+1)(B+1)` moments.  Reduction to `B+1` base nodes is valid only after
`A+1` independent normalized jet observations per node are constructed.
Neither Howe multiplicity one, theta-divisor multiplicity, difference
Galois theory, nor the cited interpolation literature supplies these jets or
preservation of Roy smallness.

## 376. The first natural derivative success is isolated in the audited band

In the active-balance range `q=11..16`, five adjacent edges have positive
residuals at both ends, but only `(14,7,46,2)->(15,7,47,2)` passes the actual
group map, unit terminal character, strict Tor, and cyclic Fitting tests.
Its neighboring residual sequence is `-1,1,2,0,0`, so it belongs to no
length-two complete chain.  A second candidate is a unit-character
surjection with Smith length `3->2`, but its `Tor_1` map is zero.

The condition `p` not dividing `T+1` is necessary only on the unnormalized
free top line and is not sufficient after saturation.  No infinite natural
derivative family is established.

## 377. The first finite actual MOHP prototype exposes a type obstruction

For the selected coordinate-prime polynomial `P_*`, production `U` is a
polynomial target coordinate, whereas the spectral orbit step requires a
fixed integer `u`.  Natural evaluation at any integer `u` yields a surjective
row containing entries `7` and `5`; its cokernel is zero, so the finite mark
has no nonzero fixed-step image.

Independently, the actual bidegree `(2,1)` orbit has minimal polynomial
`(X-1)^3(X-2)^3` and needs jet labels `k=0,1,2`.  The emitted Roy packet has
only `k<=1`: rank four instead of six.  Adding the two missing columns gives
determinant `216`, but they have no emitted Roy evaluation or metric owner.
The HNF order-two edge also lacks a labelled orbit chain map.  Thus the first
actual nonzero MOHP remains unconstructed.

## 378. Relative unit-step orbit calculus repairs the U-type mismatch

Over `Z[U,V]`, retain the formal orbit step
`S_U P(Z,W)=P(Z+U,2W)` and relative lowering `delta_U=U partial_Z`.
The literal Roy nodes satisfy `ev_(m+1)=ev_m S_U`, and the Roy lowering
`partial_Z+W partial_W` commutes with `S_U`.  The finite logarithm identity
`delta_U=log(1+Delta_U)` gives relative Hasse jets without dividing by the
polynomial coordinate `U`.

At every DVR specialization where `U` is a unit, the affine coordinate
`Z=V+UX` identifies the relative Hasse lattice, saturation, Smith/Fitting
data, and Tor with the ordinary consecutive-node objects.  This emits a
genuine pre-evaluation Roy source dictionary.  The naive formal evaluation
complex is nevertheless surjective and has zero cokernel; a nonzero MOHP
requires a relative orbit-edge complex for adjoining a node.

## 379. Relative node adjunction constructs a nonzero finite MOHP target

For `P_*=1+2Z+3Z^2+(2-Z+Z^2)W`, enlarge the relative node set from `{0}` to
`{0,1}` and retain jets `k=0,1,2`.  After saturating each raw lattice in its
own rational span, the quotient edge at `U=1` has Smith form `(1,2,108)`.
Its homology is `Z/2 direct-sum Z/108`, with 2-primary part
`Z/2 direct-sum Z/4`.

The coefficient-of-`Z` parity character detects the exact order-two class
`9[Z]`; a second labelled character detects the exact order-four class
`[ZW]`.  Explicit based chain maps from the six-column production complex
and from an intrinsic cyclic order-two Hasse complex satisfy their chain
equations.  This closes the finite algebraic target and comparison-map part
of the first actual MOHP prototype.  It does not identify the old HNF mark
with `9[Z]`, and the two `k=2` Roy labels still lack analytic smallness and
metric owners.  The admissible analytic MOHP and Schanuel remain open.

## 380. Raw Roy observations are full only under nonresonance

The mixed observation matrix `ev_m(L^hP)` can reach the full dimension
`(A+1)(B+1)` with forward row-height exponent `6/5`, below the Roy smallness
exponent `27/20`.  This is unconditional for the flow-compatible step
`U=log 2`, and more generally conditional on the explicit confluent
determinant `D_(A,B)(U)` being nonzero.  It is false for every nonzero `U`:
at `(A,B,K,U)=(1,2,1,3/4)` the `6 x 6` matrix has rank five and
`D_(1,2)(U)=4(4U-3)(12U^2-4U-3)`.

Thus raw rank is available on the actual nonresonant chart, but labelled
spectral extraction is still open.  The identity
`det(H_i(Z^j q))=q^r` does not create `r^2` independent data: the whole
Wronskian table is a linear function of the original `r` jets and has
linear-data rank `r`.  Selected graph-conormal levels likewise give rational
full rank without a proved Roy-small analytic owner.  A valid RE-6 tool must
control nonresonance and perform spectral separation with a once-owned
exterior cost, rather than charge the `AB^2` reconstruction to every row.

## 381. The global exterior spectral discriminant closes qualitative nonresonance

The square mixed-observation determinant `D_(A,B)(U)` lies in `Z[U]` and has
the exact nonzero constant term
`product_(h=0)^A(h!)^(B+1) product_(j<k)(2^k-2^j)^(A+1)`.  Therefore every
transcendental step is nonresonant; Lindemann's theorem gives, uniformly for
all finite `A,B`, `D_(A,B)(log 2)!=0`.  Nonzero algebraic steps are not
uniformly safe, as the explicit roots at `U=1/sqrt(2)` and `U=3/4` show.

The top exterior identity defines the Global Exterior Spectral Discriminant
tool.  Its formal polynomial-height exponent is `3`, strictly below the final
`52/15` allowance, so a genuine determinant-line consumer could own the
spectral cost once.  It does not extract labelled blocks or bound an inverse.
At `U=log 2`, the exact double-confluent `e^(xy)` HCIZ/Schur expansion is
positive and gives a no-cancellation quantitative lower bound, but its
reciprocal exponent is `18/5=54/15`, still above `52/15`.  Using the full Roy
node window improves only the leading constant, not this power exponent.

The later trace-cap audit rules out a stronger saddle of this same HCIZ
object.  The surviving repair targets are a new same-object rank-`n`
arithmetic owner for the `F_n` factorial ideal, a node theorem with node count
comparable to the jet multiplicity, or a different observation determinant
line.  None is presently attached.

## 382. A second natural unit edge exists, but no chain yet

On the fixed diagonal `B=7,p=2,T-q=32`, the complete legal range
`6<=q<=25` has three double-positive adjacent candidates.  Exact saturated
maps reject `6->7`, confirm the known `14->15` isomorphism on `Z/16`, and
produce a second complete unit edge `18->19` on `Z/8`.  The new edge also
transports the mod-two character, Tor, and cyclic marked Fitting staircase.

Both successful edges are isolated; the audited range contains no length-two
success chain.  Eliminating the node-zero unit pivots leaves a fixed 33-row
Pascal tail, so Lucas theory gives a finite-state description modulo two.
It does not control arbitrarily high 2-adic determinantal divisors, the
minimum over changing minors, or the actual Delta/log relation lattice.
Accordingly no 2-regular, 2-automatic, quasipolynomial, or infinite-family
claim is justified.

## 383. The full positive HCIZ sum cannot repair the factorial deficit

With Haar probability normalization, the complete positive Schur series is
the HCIZ expectation `I_n(X,Y)`.  Von Neumann's trace inequality gives the
uniform cap `1<=I_n<=exp(sum x_i^downarrow y_i^downarrow)`.  Its logarithmic
power is `3` on the original window and at most `153/50` on the largest
available Roy node window.

The surviving Barnes-factorial deficit has the rigorous lower power `18/5`
in both cases: its leading coefficients are respectively `3/10` and
`27/100` times `N^(18/5)log N`.  Since `18/5>52/15`, no sharper saddle or
larger collection of positive Schur terms inside this same HCIZ object can
close the final budget.  The remaining options are a same-object factorial
owner split, a new node theorem with node count comparable to the additive
jet multiplicity, or a different observation determinant line.

## 384. The old HNF mark attaches finitely, while the actual object key remains open

Let `r=e_11^t` be the old HNF relation row, `v=9Qe_Z`, and
`y=(2,3,-1)^t`.  The identities `rX_9=2r` and `B(1)y=2v` give the based
rank-one chain map `f_0=vr`, `f_1=yr`.  It sends the named HNF mark strictly
to the exact order-two class `9[Z]`.  Thus the finite HNF-to-orbit comparison
map is constructed without a post-Smith abstract isomorphism.

This map is presentation-adapted, not a natural Roy coefficient dictionary.
The monomial representative of `e_11` starts in degree 11, so its natural
projection to the six-dimensional toy coefficient lattice is zero.  The
general Roy-selected `P_N` already owns the fixed `k=2` rows in its full
`L`-jet halo; only the prescribed toy `P_*` lacks that smallness.  The
remaining object-key obstruction is to construct the nonzero relative edge
for the actual selected `P_N` and compare its analytic `U=log 2` fiber with
the integral finite fiber.

## 385. Existing Hasse determinant ideals do not own the global HCIZ factorial

For `n=rs`, one finite Hasse evaluation side has determinant ideal
`(F_s^(r^2))`; the ordinary/Hasse comparison contributes `(F_r^s)`.  The
two-sided product is exactly the numerator already present in the HCIZ
lambda-zero term, so it cannot be counted again as a finite-place gain.  The
denominator `F_n` belongs to the global rank-`n` exponential-kernel
normalization, while the current Delta-saturated marked edge has no rank-`n`
same-object chain map.

The smallest case already separates the owners: at `r=s=2` both finite
Hasse sides are unimodular, but `F_4=12`.  The proposed confluent shuffle
quotient is also not generally integral; at `(r,s;R,H)=(9,3;3,9)` its
2-adic valuation is `-9`.  Its signed local valuations define a fractional
determinant-line divisor, not a cokernel index.  The existing owner split
remains open and the residual inverse exponent stays `18/5`.

## 386. A global factorial endpoint exists only on the lowest Schur layer

Let `Gamma_n` be the divided-power lattice with basis `gamma_k`, and let
`M_n` be generated by `m_k=k! gamma_k`.  The two-term based complex

```text
C_F(n)=[M_n --diag(0!,1!,...,(n-1)!)--> Gamma_n]
```

has Smith factors `(0!,1!,...,(n-1)!)` and cokernel order
`F_n=product_(k=0)^(n-1) k!`.  It is a genuine rank-`n` arithmetic owner,
independent of the finite Hasse collision numerators.  For the exponential
kernel its based square satisfies `X_dp iota_n=X_ord`, and the least
Cauchy--Binet cell is exactly `Delta(x)Delta(y)/F_n`.  The inverse
determinant section therefore occurs once on the middle sequence lattice.

This construction maps canonically only to the lambda-zero associated
graded line of the Schur--Rees filtration.  It does not give an integral
map to the full GESD.  Already `D_(1,1)(U)=1-2U^2` has coefficient content
one while `F_4=12`.  Also `U=log 2` is a real transcendental specialization,
not an algebraic number with compatible `p`-adic valuations for a product
formula.  The new target is a filtered tail-defect complex with separately
costed nonzero Schur layers, not direct `F_n` divisibility.

## 387. Multilevel theta gives multiplicity, not free new node spectrum

Theta operators commuting with the Roy scale-translation step preserve its
primary summands.  They can expose additional generalized-eigen jets and the
coordinate-multiple Wronskian proves their local independence, but they do
not increase the semisimple node support.  Interpreting `L=N^(27/50+o(1))`
levels per orbit cell as genuinely separated virtual nodes incurs the exact
compressed Vandermonde factor `L^(-s^2 r(r-1)/2)`, whose negative logarithm
is `(27/100+o(1))N^(18/5)log N`.  This exactly reproduces the maximal-window
HCIZ deficit.

For the finite `P_*` model, the six-column packet has rank six and index
216 but maps trivially to the relative node quotient.  The two coefficient
directions `9Z` and `ZW` do generate its complete `Z/2 direct-sum Z/4`
part.  Hence a future theta-small lattice only needs to surject onto these
two classes; selecting an affine class then has negligible logarithmic
cost.  This quotient has exponent four and cannot own the order-16 Hasse
mark, which must remain on the Hasse side of the homotopy pullback.

## 388. The Schur--Rees tail defect is exact at finite cutoff and infinite globally

For a partition `lambda` of length at most `n`, define

```text
q_lambda=product_i (lambda_i+n-i)!/F_n.
```

This integer is the exact denominator owner of the normalized Schur cell.
Together with `C_F(n)`, the finite direct sum of rank-one complexes
`[Z --q_lambda--> Z]` over `1<=|lambda|<=K` constructs a based perfect
Schur--Rees defect complex through every finite weight `K`.  Evaluation at
the collision nodes may reduce each local length, and cells of equal weight
may reduce it further after summation; these three lengths must be tracked
separately.

The full tail is not a finite perfect complex over `Z`.  For `(A,B)=(1,1)`,
the one-row cells satisfy `s_(d)=d+1` and `q_(d)=(d+3)!/3!`.  Along even
`d`, the cumulative 2-adic length through `K` is `Theta(K^2)`.  Thus a
cutoff `K>=N^(27/40+epsilon)` already exceeds the `N^(27/20)` allowance,
even before the remaining partitions are charged.  A viable continuation
requires a subcritical analytic cutoff plus tail control, a genuinely
grouped scalar consumer, or a nuclear weighted completion.  The formal
GESD is still not identified with this Rees family.

## 389. Rubinstein v2 supplies a six-part methodology, not a standalone proof

The identified source is Michael O. Rubinstein's 265-page v2 working guide
to the Alpoge--Claude Lean development.  It is distinct from the 940-page
Masullo manuscript and from Adriazola's separate reconstruction.  The guide
explicitly does not prove `(M)` and proves none of `(H0)`--`(H12)` outright;
it is therefore used here as a dependency map and source of constructions,
not as an independently complete RH proof.

Three transferable tools are now explicit.  First, a height-two formal
logarithm can make the inverse series Hurwitz-integral after a controlled
rescaling, converting derivative order into finite-place valuation while
retaining the factorial lattice.  Second, many maps plus a trace-formula
second moment can control mean slope even when no single map has enough
rank.  Third, uniform supply on every scale in long windows is isolated as
its own hypothesis `(H12)`.  For Schanuel these become three typed targets:
a same-object formal-group coordinate for the Roy observation, a
theta-small family slope theorem surjecting onto `9Z` and `ZW`, and a
uniform marked-edge window-supply theorem.  None is yet proved.

## 390. A filtered marked seed replaces the incompatible P-star cylinder

Rank-six relative edges form a nonempty Zariski-open set, and the congruence
class `P=P_* mod 16` preserves the toy two-primary Smith mark.  That class is
nevertheless impossible for an actual Roy-selected polynomial: the origin
filter forces `P_N(0,1)=0`, whereas `P_*(0,1)=3 mod 16`.  Zariski escape and
ordinary short-body dimension cannot hit this missing `2`-adic cylinder.

An explicit replacement `P_dagger` now has its first six origin jets zero
and still carries a labelled relative order-two class.  The later uniform
Smith theorem proves that every `Z^rP_dagger`, `r>=0`, has full Smith form
`(1,1,1,1,1,2)`, with one fixed terminal mod-two character and a stable
mod-16 cylinder.  Thus marked templates exist at every origin-filter depth.
The theorem that the actual Roy-short lattice meets one of these cylinders
remains open.  Nonzero determinant at `U=1` proves rank at `U=log 2`, but
transports no integral Smith data and gives no uniform inverse bound.

## 391. Finite theta-family slope is an exact overlap theorem

For images `H_w` in `Q_2=Z/2 direct-sum Z/4`, let `V_w` be their images in
`Q_2/2Q_2=F_2^2` and define

```text
O_2=sum_(u,w) 1/|V_u+V_w|.
```

The Fourier collision identity proves
`O_2<t^2/2 => sum_w H_w=Q_2`.  Hence a theta-small family satisfying this
strict overlap bound hits both `9Z` and `ZW` and every affine class; using
`s` common small generators costs at most `log(2s)`.  Equality examples with
all images concentrated in one proper subgroup prove that total or average
rank alone is insufficient.  The theorem uses no trace formula.

The remaining input is an overlap estimate for the actual selected-P_N
filtered quotient, on the same maps carrying integrality and metric bounds.
Surjectivity onto `Q_2` alone does not lift to the good mod-16 cylinder, and
the order-16 mark remains on the Hasse side.

## 392. Height-two divisibility does not attach integrally to the Roy orbit

The genuine local multiplicative factor of the Roy object is
`G_m-hat`, of formal height one.  The Honda height-two logarithm gives a
rational conjugacy over `Q_p`, but its inverse coordinate has coefficient
`-c^(p^2)/p` in degree `p^2` for unit tangent `c`, so it is not integral.
At `p=2` the obstruction is already visible after reduction:
`h(2W)=0 mod 2`, whereas a height-two `[2]` map begins with the nonzero term
`h(W)^4`.

The height-two ordinary-derivative gain is exactly the factorial valuation
minus the Honda denominator.  Passing to divided derivatives removes that
factorial gain, so it cannot also be credited to the global factorial
endpoint.  Displays, prisms and PD envelopes can record the denominator
filtration but do not erase it.  Finally, the real `log 2` in the analytic
flow is not any `p`-adic logarithm of 2.  This route supplies finite-quotient
filtering language, not a same-object height-two gain or a repair of the
`18/5` deficit.

## 393. Targeted character moments are the exact selected-PN congruence gate

Let `F_N=ker J_T` in the actual coefficient lattice and
`A_N=image(F_N -> Lambda_N/16Lambda_N)`.  For the literal same-owner
theta-small image groups `H_(N,w)<=A_N` and a filtered marked seed `g_N`,
define `c_chi` as the number of labels whose image is annihilated by `chi`.
The targeted moment

```text
TLS_(N,k)=sum_(chi(g_N)!=1) (c_chi/t)^(2k)
```

satisfies the exact implication `TLS_(N,k)<1 => g_N in sum_w H_(N,w)`.
This is strictly weaker and more relevant than surjectivity onto all of
`A_N`.  A repeated codimension-one hyperplane missing `g_N` gives equality
one, proving that high average rank cannot replace the strict moment bound.

The tool is conditional because no current theta/Roy theorem bounds this
finite character moment.  A `2k`-word trace expansion costs
`2k*r_N*h_Theta`, `2k log t`, and the mod-16 projector cost; it cannot be
reused as determinant gain.  The final supply theorem must provide, in every
late window `[Z,Z^(3/2)]`, a seed, the same-owner family, a uniform strict
TLS margin and a subcritical total cost.

## 394. Affine Roy selection is governed by a target-specific minimum

For the good filtered residue set `G_N`, define

```text
rho_G(K_N)=min_(a in G_N,z in Lambda_N) ||a+16z||_(K_N).
```

The required affine hit is equivalent to `rho_G<=1`.  Ordinary successive
minima do not imply it: for the `l1` unit ball in `Z^d`, all minima equal
one while the residue `(8,...,8)` has affine minimum `8d`.  Jarnik's bound
gives the sharp all-coset sufficient condition `8 sum_i lambda_i<=1`, which
the current Roy body does not satisfy or control.

A constructive same-object alternative is exact.  If labelled columns
`R_i in epsilon_i K_N` represent the target modulo 16 with centered
coefficients `t_i` and `sum |t_i|epsilon_i<=1`, then their literal
combination lies in both the target class and `K_N`.  Without shrinkage one
only gets `8s K_N`; for polynomial `s` this preserves the leading analytic
smallness exponent but not the literal body.  The mod-16 determinant entropy
`d_N log16` is subcritical as volume bookkeeping, yet a pointwise factor
`16^d` is supercritical.  The missing input is therefore a shrunk-packet
target hit or a direct based witness for `rho_G<=1`, uniformly on windows.

## 395. Filtered marked templates now exist at every depth

For `Q_r=Z^rP_dagger`, the old three-column block is primitive for every
`r>=0`, the translated block has Smith form `(1,1,2)`, and the complete
six-column relative packet has Smith form `(1,1,1,1,1,2)`.  For `r>=8`
this follows from the comaximal node ideals `Z^(r-2)` and `(Z+1)^(r-2)`;
the eight bounded cases are exact Smith base cases.  The half-column is
detected for every `r` by the coefficient of `Z^0W` modulo two.

Since `Q_r(z,exp z)` vanishes to order at least `r+6`, every origin-filter
depth has a marked mod-16 residue cylinder.  This closes template existence,
not affine selection: no current theorem puts a literal Roy-small vector in
the required residue class on every H12 window.

## 396. The existing theta orbit has no uniform targeted spectral gap

On the `W`-degree-`j` graded block, the scale-translation operator satisfies
`S^m=2^(mj)tau_m`.  Positive `W` blocks therefore vanish modulo two after
one positive scale and modulo 16 after four.  The explicit character reading
the `WZ^2` coefficient of `P_dagger` is nonzero on the target and annihilates
every sufficiently late scale image.  In a balanced scale window its
annihilator proportion tends to one, so raising the TLS moment cannot create
a uniform gap.

The correct replacement is the targeted dual block distance: every character
conflicting with the seed must be detected by at least `epsilon t` literal
theta-small image blocks.  The current scale/lowering/`Z`-multiple orbit has
relative distance `O(1/t)`.  A genuine `W`-block mixer is necessary, while
isolated coordinate shifts alone still do not give an expander.

## 397. A Lee-weighted target lift score couples congruence and smallness

For actual columns `R_i in epsilon_i K`, define the target lift score as the
least weighted centered Lee norm of coefficients whose mod-16 image reaches
the good set.  Balanced convexity proves `rho_G(K)<=TLS_G`; hence `TLS_G<=1`
gives a literal target hit inside the original Roy body without paying a
pointwise factor `16^d`.

The deterministic baseline asks for `d` mod-two independent columns already
inside `K/(8d)`.  Its volume shrink cost `d log(8d)` is subcritical at the
active rank, but the existence of those same-owner columns is not known.
Fourier Lee enumerators and dual distance give an exact certificate for any
explicit packet; random codes and Construction A do not by themselves supply
the required Roy vectors.

## 398. Dense block coding amplifies incidence but cannot create it

The origin filter `F_T` is an ideal: multiplication by any integral
polynomial, including a `W`-Toeplitz convolution, preserves all required
origin jets.  However, if the marked seed is not already in the mod-16 span
of the actual Roy-small module, finite-group duality supplies a character
annihilating every mixed block but not the seed.  No linear code or
multiplier can manufacture the missing affine incidence.

After incidence is proved, a binary code is a rigorous gap amplifier.  A
binary generator matrix of relative distance `delta` turns any spanning
packet into blocks with targeted dual distance at least `delta t`, even for
all exponent-16 characters.  Systematic rate-one-quarter, distance-one-tenth
matrices exist by a strict union bound.  Direct mixing has subcritical
shrink cost `d log(8ts)`.  Dense polynomial multiplication is less useful:
its high-jet halo cost contains `H log(1+B)`.  The precise remaining supplier
is therefore a mod-16 spanning packet inside the shrunken actual Roy body.

## 399. Direct target span removes the unnecessary moment layer

If `s` literal same-owner vectors in `(8s)^(-1)K_N` already span the marked
class modulo 16, centered coefficients in `[-8,7]` produce the target vector
inside `K_N` directly.  No block code, targeted high moment, trace word, or
Fourier projector is then needed.  The shrink-volume charge is
`d log(8s)=N^(9/5+o(1))log N` for polynomial `s`, below the coefficient
volume scale, and the final norm loss is only `log(8s)`.

Consequently the minimal remaining H12 affine supplier is a single statement:
every late window contains one scale where the marked template lies in the
mod-16 span of a same-owner packet inside `(8s)^(-1)K_N`.  Block coding is a
valid gap amplifier only for a separate downstream need; inserting it into
the direct selection path would worsen the shrink to `1/(8ts)` without
proving new incidence.

## 400. Volume alone cannot supply the shrunken residue packet

For a polynomial shrink `C`, all mod-two classes are hit if
`2C mu(K,Lambda)<=1`; Jarnik gives the sufficient condition
`C sum lambda_i<=1`.  Merely spanning modulo two follows from the weaker
`lambda_d<=2/(Cd)`.  An index-two cyclic crosspolytope shows that the
dimension factor `d/2` in this last statement is essentially sharp.

Arbitrarily large volume does not imply any of these conclusions: one thin
direction can trap every point of `K/C` in a parity hyperplane while all
other widths make the volume arbitrarily large.  Even full mod-two span does
not imply a prescribed mod-16 target lies in the literal body.  Polynomial
shrinkage is affordable in the volume ledger, but the missing theorem must
control worst dual directions or the target affine radius, not total volume.

## 401. The filtered lattice has a target-adapted fixed-rank block

For bidegree `(d,2)` and origin depth `d+3`, the filtered lattice `K_d`
fits an exact recursion `0 -> ZK_(d-1) -> K_d -> L_d -> 0` and has rank
`2d`.  The six-vector basis of `K_3` can be chosen with `P_dagger` first,
coefficient height at most 21, and support at most 12.  Multiplication by
`Z^r` embeds it primitively in `K_(r+3)`, so `Q_r` is literally the first
generator of a fixed-rank integral block, also modulo 16.

This removes any pure HNF or residue-parameterization obstruction for the
target.  It does not provide a Roy-small witness: away from the origin,
the derivative halo of `Z^rP` can grow like `R^r(1+r/R)^H`.  Moreover, the
two new quotient directions at each level have a primorial index, forcing
exponential height in any level-local full basis.  The live question is
metric ownership of the target-adapted block, not existence of an integer
basis.

## 402. The fixed-rank template does not fit the active Roy box

The abstract family `Q_r=Z^rP_dagger` needs `r>=T_N-6`.  At the active
schedule, `T_N=N^(27/20-o(1))` while the allowed `Z` degree is only
`A_N=N^(6/5+o(1))`, so `deg_Z Q_r>A_N` eventually.  The fixed-rank block is
therefore a valid local algebraic model but not a production template.

More generally, a nonzero exponential polynomial of `Z` degree at most `A`
and `W` degree at most `b` has origin order at most
`(A+1)(b+1)-1`.  Hence active depth requires
`b>=N^(3/20+o(1))`; bounded `W` degree is impossible.  This remains below
the allowance `B_N=N^(3/5+o(1))`.  The next admissible target is a
growing-`W` Hermite--Pade template with a stable relative Smith mark and
controlled integral/halo owner.

## 403. The literal filtered seed is not an actual Roy-small owner

For the production body, `Z^r K_3` would require simultaneously
`T_N-6 <= r <= A_N-3`.  This interval is eventually empty because the two
powers are `27/20` and `6/5`.  Enlarging the box would not repair analytic
ownership: already at `z=log 3` the literal seed is not small, and at the
largest real node its logarithmic size is `+Theta(N^(27/20))`, opposite in
sign to the Roy halo.  Polynomial dilation cannot change this.  The block
remains an algebraic residue template only.

## 404. The actual observation matrix has exact polar and Poisson gates

For `K={x: ||Ux||_infinity<=1}`, the exact dual width is
`h_K(y)=min{||c||_1: U^T c=y}`.  Comparing this width with the target
congruence distance gives a literal nonincidence certificate.  Conversely,
an invertible row block `B` gives an inner parallelotope controlled by
`L_B=max_i ||u_i B^(-1)||_1`; Poisson summation on a compact convolution
kernel gives a target-specific positivity criterion for mod-16 incidence.
The actual filtered matrix still lacks a uniform `L_B` bound and a positive
target sum, or a subunit absolute dual tail.

## 405. Hurwitz-null masks expose the exact congruence-lift obstruction

The mask `H_16=(W^8-1)^2` has all exponential origin jets zero modulo 16
and satisfies `H_16(2W)=1 mod 16`.  Thus `P_dagger H_16` preserves the
relative Smith form `(1,1,1,1,1,2)` and its marked half-column.  Exact
lifting is equivalent to vanishing of
`beta_16(g)=[J_T g/16] in coker(J_T)`; finite models show both vanishing
and nonvanishing, so dimension alone does not decide it.

The multiplicative family `Z^r P_dagger H_16^m` has order at most
`A+B/8+O(1)=N^(6/5+o(1))`, still below active depth.  The live target is a
residue-adapted congruence-constrained Hermite--Pade basis with controlled
2-primary Smith data and nonorigin Roy halo.

## 406. Theta simulated multiplicity is a same-map valuation chain

Rubinstein v2 makes the multiplicity mechanism precise: each theta level
allocates derivative capacity among Frobenius-linked local sites, and the
resulting valuations add under composition.  This is not geometric zero
multiplicity.  Its validity requires divisibility, archimedean height,
pairing, rank spreading and lattice slope to belong to the same map family.

The prose audit also leaves a semantic bridge in III.9 unresolved: the
record field `etaJ` has not been shown, on the final dependency path, to be
the actual lattice-quotient length charged as a denominator.  For Schanuel,
the first construction target is therefore one genuine level with the Roy
owner, mod-16 mark, integral local gain and a strictly positive net ledger.
Only after that bridge exists is an `m`-level theta chain meaningful.

## 407. Single-level mod-16 incidence is an exact affine minimum

After the Bockstein class vanishes, a saturated basis `V` of the exact
Hermite--Pade kernel parameterizes every lift of the marked cylinder as
`V(t_g+16 Z^d)`.  For the actual normalized observation matrix `U`, define
`kappa_16=min_z ||UV(t_g+16z)||_infinity`.  Then the shrunken Roy body
`K/C` meets the marked cylinder if and only if `kappa_16<=1/C`; the required
production threshold is `1/(8s)`.  Origin rows vanish after restriction to
the exact kernel, so their Smith conditioning cannot prove this metric bound.
The transpose of `UV` gives a rigorous dual lower certificate.

## 408. A marked Hermite--Pade template makes the halo automatic

The exact kernel contains the residue-adapted affine template
`p_1(0)=p_1'(0)=0 mod 2`, `p_1(1)=1 mod 2`.  Every member preserves the
labelled relative order-two class under `P(Z,W)->P(Z+1,2W)`, stably modulo
16.  More importantly, exact origin order `T` together with `log H<=N`
already forces the complete nonorigin Roy halo: the Taylor margin is
`27/20-(3/5+33/50)=9/100`.  Homogeneous Siegel lemma has height exponent
`9/10<1`; the remaining arithmetic gate is the affine minimum
`mu_mark(A,B,T)`, namely a short vector in the specified parity coset.

## 409. Exponential jets have an integral Stirling--Bockstein recurrence

Unimodular forward differences in the exponential node variable transform
the origin-jet matrix to
`K_(h;(i,k))=(h)_i k! S(h-i,k)`.  This yields an exact integer-valued
derivative dual criterion and a jet-by-jet necessary-and-sufficient lift
recurrence.  The mod-16 Bockstein is 16-torsion, hence purely 2-primary, so
only four binary layers are required.  At a square confluent endpoint the
2-adic determinant valuation has main term `D^2/2`; this explains the severe
2-singularity but does not prove uniform vanishing of the active Hurwitz
class.  The next proof target is therefore parity transversality plus an
affine/adelic Siegel bound, not another archimedean halo estimate.

## 410. Arithmetic geometry identifies the needed all-quotient theorem

Adelic Siegel lemmas and Arakelov slopes apply naturally to the homogeneous
metrized kernel, but no surveyed theorem forces a vector into a prescribed
nonzero mod-2 affine coset.  If the same-map Bockstein obstruction vanishes
and the last successive minimum satisfies
`lambda_d(K,F)<=1/(Cd)`, then Jarnik's covering bound gives a representative
of every mod-2 class in `K/C`; for mod 16 the sufficient threshold is
`lambda_d<=1/(8Cd)`.  Thus the callable arithmetic-geometric target is a
uniform lower bound on every quotient slope of the literal Roy kernel.
Langlands, p-adic Hodge and Iwasawa theory require an automorphic, geometric
or tower realization of this jet system that has not been constructed.

## 411. Generic inhomogeneous Siegel bounds are provably too weak

Writing a prescribed parity solution as `x=g+2z` converts the problem to
`J_T z=-J_Tg/2`.  General small-integral-solution bounds use maximal minors
and give logarithmic height of order
`N^(27/10+o(1))/log N`, far above `N`; the homogeneous bound remains
`N^(9/10+o(1))/log N` but cannot choose the coset.  This loss is necessary
in general: the chain system `H x_i-x_(i+1)=0` can have arbitrarily many
height-one free kernel directions while an all-odd coset forces height
`H^T`.  Thus high nullity, volume and mean slope cannot replace a structural
right inverse, a dual polar bound or the last-minimum estimate.

## 412. Stirling layers give Smith content, not the last minimum

For the forward-difference jet matrix, put
`M_r=#{(i,k):v_2(i!)+v_2(k!)<r}`.  If `Delta_T` is the gcd of all maximal
minors, then
`v_2(Delta_T)>=sum_(r>=1)(T-M_r)_+`; in the active thin rectangle this is at
least `T^2/(8(B+1))+O(T)`.  This is a genuine all-chart 2-primary gain.
Nevertheless it changes only an `N^(11/10+o(1))` correction inside a
Bombieri--Vaaler ledger whose uncontrolled codimension has exponent `17/10`.
The same jet family with `B=1,T=2A+1` has a rank-one kernel generator of
height `A! binom(2A,A)`.  Hence an active positive theorem must control
hereditary primitive Pluecker slopes or every terminal quotient explicitly.

## 413. Mahler perfectness needs a 2-saturated profile packet

Exponential perfect-system normality proves rational uniqueness for each
profile, and cofactor circuits span the rational Hermite--Pade kernel.
However a single integralized profile has direct logarithmic-height exponent
`27/10`; the subcritical `9/10` exponent appears only after sharing height
across the full `D-T` dimensional kernel.  Rational circuit spanning does not
control the 2-primary saturation index of their integer span and therefore
does not preserve the marked parity class.  The exact construction target is
a packet of adjacent normal profiles with shared exterior height, odd
Pluecker/Bockstein certificate and odd saturation index.

## 414. Bost compiles all-quotient data but does not supply it

Bost's filtered slope inequality applies to the origin-order filtration
`E=E_0 superset ... superset E_T=F` and controls the degree of `E/F` through
the jet lines.  This recovers the homogeneous `9/10` height exponent for the
average slope of `F`.  The filtration stops at `F`, where every origin jet is
zero, and gives no control of the minimum slope or last minimum.  Dualization
produces a surjection `E^vee->F^vee`; choosing a low-height injection back is
exactly the missing primitive-Pluecker/right-inverse bound.  A noncircular
use requires either near-semistability of `F` or a same-map evaluation family
detecting every Harder--Narasimhan quotient.

## 415. Condensed mathematics organizes the tower without height gain

Solid derived 2-completion identifies the jet complex with the inverse limit
of its mod-`2^n` realizations and cleanly organizes the Bockstein tower.
For finite layers the Mittag--Leffler condition kills `lim^1`, but this does
not make a marked mod-2 class lift: already `J=[2]` has a marked class at
level one absent from all higher levels.  At finite `N`, analytic-ring
realizations have closed image automatically and provide neither a smallest
singular value nor an all-quotient slope.  Prismatic, perfectoid and
Fargues--Fontaine tools require additional Frobenius/geometric realizations
and a quantitative comparison with the Roy norm that are not constructed.

## 416. Bost needs a gauge-fixed hereditary Pluecker input

Valuated-basis exchange, representable arithmetic-matroid structure,
Lorentzianity, ultra-log-concavity and ordinary matroid Hodge theory do not
upgrade average Smith content to the terminal quotient slopes required by
Bost.  The integer family with paired columns
`[2^L e_i,2^(L+a_i)e_i]` has fixed average Smith content `L`, while its
primitive pair relations have worst height `2^(max a_i)`; its basis
polynomial is nevertheless a product of positive linear forms.  The exact
missing datum is therefore the hereditary forced-basis margin
`tau(w)=max_(S,e)(m_w(S+e)-m_w(S))`, after fixing the column gauge by the
literal Roy metric.  A uniform bound for this normalized quantity under all
restrictions and contractions is a plausible nonarchimedean input to the
Bost all-Harder--Narasimhan argument; no such active bound is yet proved.

## 417. Primitive profile parity needs support exchange

For active `A,B>=1`, the raw exponential-jet matrix has mod-two rank
`min(T,4)`.  Hence for `T>4` every raw `T`-minor and every unnormalized
profile cofactor is even: a raw odd Pluecker chart cannot exist.  After
primitive division, however, `D-T` circuits generate an odd-index sublattice
of the saturated kernel exactly when their coordinate matrix has an odd
maximal minor; a unitriangular parity staircase is sufficient.  Initial
profile determinants satisfy an exact adjacent diamond with 2-adic slack
`v_2(k-j)`, but the profile `(2,1,3)` proves that internal deletion
coordinates can carry all primitive odd support while every top coordinate
is even.  This blocks a profile-local support recurrence; the global
minimum-basis construction below removes support exchange from the parity
existence problem, while retaining the shared `9/10` height bound as open.

## 418. A minimum 2-adic basis gives the parity packet automatically

Choose a full column basis `B` of `J_T` minimizing `v_2(det J_B)`.  For each
nonbasis column `e`, its primitive fundamental circuit has an odd
`e`-coordinate, because all exchanged determinants have valuation at least
that of `B`.  Distinct circuits vanish on one another's nonbasis pivots, so
their reductions form a basis of `ker_Z(J_T)/2 ker_Z(J_T)`.  Thus a primitive
2-saturated parity staircase exists even though every raw maximal minor is
even; `PrimitiveSupportExchange` is not needed for existence.  The remaining
problem is metric: select such a minimum basis with Roy-small fundamental
Pluecker ratios and controlled quotient norms.
Applied separately to every representable restriction, contraction or
quotient, the same theorem gives a 2-saturated finite-place frame with zero
closure depth.  The unresolved issue is coherent metrized transport between
those independently minimizing frames, not their pointwise existence.

## 419. Uniform hereditary tau is false for the actual jet matrix

In the original Roy coefficient gauge all monomial columns have equal
diagonal cost; the Stirling change is non-diagonal and cannot redefine that
metric.  Actual confluent restrictions with nodes
`1,2^q,2*2^q,...,m*2^q` satisfy
`tau>=q(T-A-1)`.  At the active scales this is
`Omega(N^(27/20))`.  Therefore a subcritical bound over all restrictions and
contractions is false, not merely unavailable.  The surviving Bost target is
a construction-dependent `AdaptedHNFlag` which preserves the mod-16 marker
and avoids the clustered-node bad circuits.

## 420. Stepanov requires arithmetic compression, not geometric relabelling

The real functions `x^i exp(jx)`, `0<=i<=A,0<=j<=B`, form an extended
complete Chebyshev system: a nonzero member has at most `D-1` real zeros
counted with multiplicity, and Hermite jet conditions at distinct real
points have full rank up to total multiplicity `D`.  Hence naive
characteristic-zero auxiliary-function dimension and Stepanov zero counting
meet at the same threshold.  Finite-field gain comes from Frobenius or group
identities that compress the imposed conditions.  A valid theta analogue
must prove a strict same-map arithmetic compression ratio for divisibility
conditions; its accumulated valuation may not be called extra geometric
zero multiplicity.

## 421. Profile packets require global Bockstein closure

The adjacent profile recurrence
`(partial-s)q_(sigma+e_s)=m_s(sigma)q_sigma` is exact, but the parity of
`m_s` and the mod-two kernel of `partial-s` prevent local support transport.
At `(A,B,T)=(1,6,10)`, all 77 normal-profile circuits rationally span the
rank-four kernel while their mod-two span has rank three; every single
adjacent integral half-sum/half-difference stays in that subspace.  The
correct repair is the global chain
`L^(n+1)=L^n+(L^n intersect 2Z^D)/2`, whose limit is exactly the
2-saturation of the profile lattice and whose depth is the largest
2-primary elementary-divisor exponent.  One global half-sum repairs the
finite counterexample.  Active use still requires a uniform closure-depth
and height bound on the adapted HN quotients, not only on the whole kernel.

## 422. Local-packet surjections replace universal semistability

The tail jets of orders `T,...,D-1` restrict to a rational isomorphism on
the exact kernel, hence detect all directions and exterior powers, but their
available adelic height is `N^(9/5+o(1))`; rational factorial rescaling gives
no height discount by the product formula.  Roy-halo evaluations are small
but not number-field morphisms.  Total positivity and perfect-system
normality also do not imply near-semistability, as an explicit saturated
rank-two moment kernel has last minimum growing faster than its mean scale.
The viable noncircular replacement is `LocalPacketHNTransport`.  Consecutive
spectral-window kernels of every width `W` with `(W-1)(A+1)>=T` are now proved
to sum onto the full kernel over `Q`.  The integral cokernel is exactly the
Smith torsion of the concatenated local bases, and the stationary one-step
transfer group has order equal to a ratio of determinantal contents.  The
minimal window is nevertheless metrically useless: its local
Bombieri--Vaaler average has power `3/2`.  A mesoscopic width
`W=N^(beta+o(1))`, `1/2<beta<3/5`, lowers that power to `3/2-beta`; at
`beta=11/20` it is `19/20`, while the sum-map height is only `O(log W)`.
Moreover Bost's surjective slope inequality proves
`mu_min(F_A,B,T)>=mu_min(F_A,W-1,T)-(1/2)log W-O(1)`.  Thus the global HN
problem is reduced to near-semistability of one stationary mesoscopic window.
A uniform Smith-exponent bound for
overlap gluing, mod-16 retention and the literal Roy quotient norm remain
open.

## 423. Minimum-basis packets preserve mod 16 but need balanced content

For a minimum-`v_2` basis, the primitive fundamental-circuit packet has an
odd diagonal nonbasis block.  Its odd index implies
`L/16L isomorphic K/16K`, so every already-existing exact marked mod-16
class is retained.  The nonbasis projection also gives
`||a||_infinity<=||Q(a)||_infinity<=dM||a||_infinity`, where `M` is the
largest circuit norm.  Hence `log(dM)` together with the odd index gives an
explicit sufficient condition for a short saturated HN coordinate flag.
Minimum 2-adic selection alone does not bound `M`: an actual rank-one
clustered-node restriction has `log M=Omega(N^(27/20))`.  Equal loads on
consecutive nodes also fail, since their central/endpoint top-cofactor ratio
is `binom(m-1,floor((m-1)/2))^r`, forcing `log M=Theta(T)`.  The remaining
candidate is a genuinely nonuniform adelic-equilibrium profile which flattens
real, 2-adic, factorial and primitive-content potentials simultaneously.

## 424. Theta smoothing has a quantified one-twentieth target

The continuum logarithmic equilibrium measure on `[0,B]` is the arcsine law.
Its endpoint unit-cell mass is `Theta(B^(-1/2))`, so a one-layer equilibrium
profile of total load `T` has endpoint load power
`27/20-(3/5)/2=21/20`, exactly `1/20` above the coefficient budget.  If one
same-owner theta return distributes that mass over `H=N^eta` interlaced
layers, the per-layer power becomes `21/20-eta`; a strict gain requires
`eta>1/20`.  Largest-remainder rounding of the arcsine cell masses constructs
integer low-order layers with maximum load `O(T/(H sqrt(B))+1)`.  This closes
the pure load-distribution part, but each layer has order only about `T/H` and
hence is not in the active order-`T` kernel.  A theta prefix-composition
identity must combine these layers into one order-`T` certificate on the same
map.  That additive valuation return, mod-16 preservation and adapted-HN
transport have not yet been constructed.

## 425. Naive theta multiplication does not compress

In `K[[x]]`, multiplication is the canonical exact way to add the orders of
the low-order theta layers.  Under `Z->x`, `W->exp(x)`, however, multiplying
the auxiliary polynomials also adds both bidegrees, while the logarithmic
coefficient `l1` height is bounded only by the sum of the layer heights.
Thus it restores total order `T` but cancels the smoothing gain.  Linear
superposition preserves bidegree but generically retains only the minimum
input order.  Power substitutions `x->x^H` and `W->W^H` multiply order and
degree by the same factor in characteristic zero.  The remaining target is
therefore a genuinely Frobenius-like theta endomorphism or correspondence:
valuation growth by `H` with normalized adelic cost `o(H)`, on the same map
and with the mod-16 mark preserved.  It cannot come from an ordinary
endomorphism of `G_a x G_m`: preservation of the formal exponential graph
forces `(Z,W)->(nZ,W^n)`, whose local substitution `x->nx` preserves rather
than amplifies the order in characteristic zero.

## 426. Exact prefix audit closes the naive theta route

The literal identity `J_t(L^(ell t)P)=(J_(ell t),...,J_(ell t+t-1))P`
stacks to exactly `J_T`, with rank `T` and compression ratio one.  Its last
transition has integral height power `27/20`.  If independent low-order
layers are instead multiplied while partitioning the total `W`-degree, the
arcsine endpoint gain is only `sqrt(H)`: coefficient shortness requires
`eta>1/10`, while the product height requires `eta<1/10`.  Hence the strict
exponent window is empty.  Any useful theta action must operate after the
active order-`T` kernel is already formed, accumulating finite-place gains on
distinct Smith/HN quotients before one marked return.

## 427. Fourier moments give an exact harmonic model

For `C_i(theta)=sum_j c_(i,j)e^(ij theta)`, each exponential jet is exactly a
coupled derivative moment of the `C_i` at zero, and Parseval identifies the
coefficient Euclidean norm with their vector `L2` norm.  This turns stationary
mesoscopic near-semistability into a Fourier--Toeplitz exterior-minimum
problem.  The stationary kernel also has an exact residue/Serre-dual model
`S/Q_W`, providing one coordinate system for p-orderings at finite places and
discrete orthogonal polynomials at infinity.  The leading residues retain an
endpoint/centre imbalance `mW log 2+O(m log W)`, so a bulk Toeplitz argument
needs a same-lattice boundary-layer cancellation.  Black-box Turan--Nazarov
charges the ambient `(A+1)W` modes and is supercritical.  Automorphic/Hecke
methods remain admissible only after an exact adelic realization preserving
the jet kernel, all HN quotients, norms, Smith cokernel and mod-16 marker.
The all-HN quantifier itself is now exact: the dual lattice is integral
coordinate classes modulo the saturated jet-row lattice, with norm
`||Pi_F y||`; every rank-`q` quotient covolume is the reciprocal of
`||wedge_i Pi_F y_i||` for a primitive family.  Hence the remaining harmonic
theorem is an arithmetic exterior uncertainty bound for the projector
`Pi_F=I-J^t(JJ^t)^(-1)J`, not merely a real singular-value estimate.
Here `JJ^t` is exactly the Gram operator on degree-`<T` polynomials for the
discrete derivative-Sobolev inner product
`sum_(j<W)sum_(i<m)p^(i)(j)q^(i)(j)`.  Its reproducing Christoffel kernel and
all mixed derivatives give the row-space projector block by block.  Existing
scalar Hahn or fixed-first-derivative Sobolev asymptotics do not cover the
simultaneously growing derivative order `m`, degree `T`, and grid `W`.

## 428. Symmetric-power weights explain but do not remove the boundary

The highest residue multiplier is exactly
`binom(W-1,j)^m/((W-1)!)^m`.  It is the coefficient of the primitive
coordinate-diagonal projection of `(x+y)^((W-1)) tensor ... tensor
(x+y)^((W-1))` in `(Sym^(W-1))^tensor m`.  This diagonal coordinate summand
is not an `sl_2` submodule; a genuine total-weight projection gives the
convolution coefficient `binom(m(W-1),s)`, not the pointwise power.  The
invariant `SU(2)` metric also differs from the Roy coefficient metric by a
large binomial covolume.  Lower residue layers contain asymmetric harmonic
sums already at first order, so fixed classical Krawtchouk/Hahn closure does
not apply.  Representation theory explains the boundary but does not yet
cancel it or bound primitive exterior projections.

## 429. Stationary 2-primary gluing is a truncated-log problem

There is no parameter-free sublinear transfer exponent: at one old node and
`A>=T-1`, it is exactly `v_2((T-1)!)=T-1-s_2(T-1)`.  Finite differences put
the consecutive-node module into coordinates `y^k z^i`, `y=e^z-1`; the
inverse `z=log(1+y)` is a genuine Iwasawa/log-Toeplitz recursion whose
denominators are precisely the Bockstein debt.  Iterated 2-saturation for
exactly `delta_2` layers gives an odd-index lattice and hence canonical
mod-16 transport.  The active missing theorem must exploit mesoscopic
redundancy to prove `delta_2 log D=o(N)`; stationarity and rank alone do not.

## 430. Primitive Gram content gives only the full-volume endpoint

For every primitive rank-`q` family of dual coordinate classes, augmenting
the jet rows preserves their maximal-minor gcd.  Schur complement and
Cauchy--Binet then prove
`||wedge_i Pi_F y_i||>=1/covol(L)`.  Equivalently every saturated quotient
has covolume at most `covol(L)`.  This bound is exact at rank `q=d`, but HN
near-semistability requires the rank-proportional bound
`covol(L)^(q/d) exp(q o(N))`.  Thus bare integrality/content leaves the factor
`covol(L)^(1-q/d)` unresolved.  The missing analytic-arithmetic theorem is
precisely a Sobolev exterior gain interpolating this determinant endpoint
across every rank.  Exact rank-one semistability is in fact false: at
`(m,W,T,d)=(2,6,4,8)` a primitive integral dual class has projection norm
squared `416/4825` and violates the mean determinant scale.  The general
Cauchy--Binet lower bound permits defect power `27/10` at the active scales.
This finite counterexample does not decide whether the mesoscopic defect is
still `o(N)`; that asymptotic statement remains the required target.

## 431. The Sobolev Gram matrix has an exact two-factor symbol

The exponential generating kernel of `G=JJ^t` is exactly
`F(u,v)=(sum_(i<m)(uv)^i)(sum_(j<W)e^(j(u+v)))`.  Hence it factors into a
derivative geometric kernel and a finite-window Dirichlet kernel, with exact
boundary numerators `1-(uv)^m` and `1-e^(W(u+v))`.  The active Gram matrix is
the north-west `T x T` coefficient section.  This replaces a vague search for
fixed-order Sobolev polynomials by a concrete bivariate finite-section inverse
problem.  With Pascal translation `U` and derivative shift `S`, it moreover
satisfies an exact double-displacement identity whose right side is a sum of
four rank-one boundary terms, hence has rank at most four.  Completion still
needs uniform Christoffel inverse asymptotics plus fraction-free primitive
exterior-minor bounds; low displacement rank and entrywise real asymptotics
are not enough.

## 432. Boundary blocks are exact but their state grows with multiplicity

Every principal-part block is an exact lower-triangular Toeplitz correction
`B_j` determined by the truncated symbol
`H_j(t)=prod_(a<=j)(1+t/a)^(-m) prod_(b<=n-j)(1-t/b)^(-m)`.
The resulting block Gram matrix is exactly the Roy-metric Sobolev Gram matrix,
and its block Christoffel formula gives the same projector `Pi_F`.  Adjacent
symbols obey a fraction-free polynomial relation before denominator clearing.
However multiplication by the adjacent transfer has minimal polynomial
`(X-1)^m`; an exact layerwise linear realization therefore needs state
dimension at least `m` (or `m` first-order stages).  Also `det B_j=1` over
`Q` but `B_j` is not uniformly in `GL_m(Z)`.  Thus a fixed-size classical
Riemann--Hilbert model is not supplied.  The viable analytic target is a
growing-block or operator-valued RH/automorphic model that retains the residue
lattice and proves a fraction-free primitive exterior-volume lower bound.

## 433. Integrality closes only the high exterior ranks

For a primitive rank-`q` dual family `Y` and an integral basis `R` of the
saturated row lattice, Schur complementation gives exactly
`det(Y^t Pi_F Y)=det Gram(R,Y)/det Gram(R)`.  The numerator is a positive
integer, hence every rank has the universal lower bound `1/covol(L)`.  Since
`log covol(L)=N^(27/10+o(1))`, this already has the required
`exp(-q o(N))` form whenever `q=N^(gamma+o(1))` with `gamma>17/10`.
The active exterior problem is therefore reduced to low and medium ranks.

Neither structured recurrence closes that range.  The normalized adjacent
residue relation maps the initial integral state into a sublattice of index
`n^(m^2)`, so it does not preserve primitivity before nonlinear Smith
saturation.  The actual local Roy blocks cannot satisfy a closed first-order
transfer when `d>m`.  A rank-four update generally creates
`binom(T,q)-binom(T-4,q)` exterior directions.  Thus the missing theorem is a
low/medium-rank primitive Gram-numerator or adelic saturation inequality.

## 434. Full rank is not enough at the finite place

At the square boundary `T=qM`, every fixed odd `M>=3` admits a certified
family with `delta_2>=T/(4M)-O(log T)`.  Hence `qM>=T` does not imply a
logarithmic Bockstein depth.  Finite evidence supports, but does not prove,
`q>=3 ceil(T/M) => delta_2=0`; constant two is false at
`(q,M,T)=(12,10,60)`.  The conjectural factor three would cover the active
mesoscopic scaling because `qM/T` tends polynomially to infinity.  The finite
place target is now a threefold-redundant Delta-adic elimination theorem.

## 435. Generic operator capacity stops at the same rank threshold

Quiver capacity is conceptually exact for the missing inequality: positive
capacity is equivalent to GIT semistability, and integer non-null data have an
effective capacity lower bound.  The generic bound, however, loses
`O(n log M)`.  A faithful full-jet encoding has `n>=T=N^(27/20+o(1))` and
entry bit size `log M=N^(27/20+o(1))`, so its loss again has power `27/10`.
It therefore closes only `q=N^(gamma+o(1))` with `gamma>17/10`, exactly the
range already handled by Cauchy--Binet.

The viable refinement is a filtered jet capacity whose non-nullness tests all
primitive quotient ranks and whose arithmetic complexity is `o(qN)`, while
retaining Smith saturation and the Roy metric.  Ordinary operator scaling,
unstructured Brascamp--Lieb capacity and real moment-map balancing do not yet
provide this rank-sensitive integral estimate.

## 436. The arithmetic-geometry catalogue reduces to three tail theorems

Adelic slopes give the exact dictionary for the literal Roy lattice but do
not manufacture minimum slope from average degree.  Bost theta invariants are
the closest direct analytic interface if upgraded uniformly over every
primitive quotient.  Sectional capacity, arithmetic Hilbert--Samuel and
filtered Okounkov bodies control total volume or weak slope distributions;
they permit a vanishing-proportion bad HN tail and therefore do not imply the
required low/medium-rank inequality.  Fargues--Fontaine HN theory additionally
requires a Frobenius realization and an `o(N)` comparison to the Archimedean
Roy polygon.

The catalogue initially leaves three formulations: quotient theta;
boundary-uniform Sobolev capacity plus primitive arithmetic discrepancy; or a
truncated HN-tail large-deviation theorem.  Section 437 sharpens this: the
quotient quantifier collapses to one full-dual theta estimate, and rank one
already implies every exterior rank.  Capacity and HN tails are now secondary
ways to attack that same local-CLT supplier.

## 437. The exterior gate collapses to rank one and one local CLT

The all-quotient theta quantifier is unnecessary.  For every metric quotient
`Q` of the literal jet-kernel lattice, `Q^dual` embeds isometrically in
`L^dual`, and Poisson positivity gives
`covol(Q)<=s^q theta(sL^dual)`.  Hence one bound
`log theta(sL^dual)=o(N)` with
`log(s/covol(L)^(1/d))=o(N)` proves the primitive exterior target for every
`1<=q<=d` simultaneously.

There is an even sharper deterministic reduction.  A rank-one lower bound
`lambda_1(L^dual)>=covol(L)^(-1/d)exp(-o(N))`, followed by Minkowski's first
theorem in each primitive dual sublattice, gives all exterior ranks with only
`(1/2)log d+O(1)=o(N)` extra defect.  Thus the former low/medium-rank exterior
program is now a rank-one near-semistability problem.

For iid discrete-Gaussian `X` of width `s`, the exact identity is
`theta(sL^dual)=covol(L)s^T theta(sZ)^D Pr[JX=0]`, with
`covol(L)=sqrt(det(JJ^t))/g` and `g` the gcd of the maximal minors of `J`.
The open theorem is therefore a structured upper local CLT, equivalently a
Fourier minor-arc bound on the correct Smith image torus.  The known
rank-four displacement and boundary blocks control the central Hessian, not
the minor arcs.

Pure real capacity is now classified precisely: its DPP identity finds one
good coordinate section with tiny loss, but an explicit primitive shear
family shows it cannot control every primitive class.  Its useful role is the
central-arc/main-term analysis; full-dual theta supplies the arithmetic
quantifier.  Schanuel remains unproved until the structured minor-arc bound
and the independent finite-place marker gate are closed.

## 438. Minor arcs are exactly the rank-one gate, not a new shortcut

For a frequency `alpha`, define the wrapped energy
`E(alpha)=dist(J^t alpha,Z^D)^2`.  The exact inverse threshold is
`lambda_1(L^dual)^2`: below it the nearest integer vector lies in the
saturated row lattice and `alpha` is in the Smith major arc; a shortest dual
vector constructs a secondary center at the endpoint.  Thus an active-scale
wrapped-energy inverse theorem is equivalent to rank-one near-semistability.

Smith normal form removes all duplicate exact periods, but not secondary
Gaussian sheets.  Those sheets are indexed by the discriminant group
`L^dual/L`, and their floor in a class is the shortest norm in that class.
The central Hessian, rank-four displacement and boundary recurrence describe
the common curvature, not these floors.

Three direct integral coordinates have now been audited and are
supercritical without a new cancellation theorem.  The falling-factorial
identity `D=log(1+Delta)` costs `lcm(1,...,T-1)` with logarithm of power
`27/20`; raw-to-Hasse normalization costs `(m-1)!` with power `6/5`; the
canonical residue boundary has height power `7/4`.  A full balanced Hermite
minor is worse, with Vandermonde power `27/10`.  These are barriers to the
uncorrected methods, not counterexamples to active near-semistability.

The remaining positive target can be stated theta-free: construct an
integral rational basis of `ker J` whose maximum norm has logarithm at most
`log(covol(L))/d+o(N)`, or prove the equivalent simultaneous near-integrality
inequality for all ordinary derivative samples without globally clearing the
above denominators.

## 439. Mesoscopic short packets isolate a finite Toeplitz observability gate

The product form of Siegel's lemma is now strong enough to produce at least
`m` independent integral vectors in each active mesoscopic window with
logarithmic norm power `19/20`.  More generally, the rational span of all
vectors below the rank-one cutoff has codimension at most
`N^(17/10+o(1))`.  Translates of the full local kernel generate the global
kernel, but replacing it by this canonical short subspace is equivalent to a
finite truncated block-Toeplitz rank assertion.  It is not a consequence of
the product bound.

Natural invariances do not close the assertion.  The proper subspaces
`Z^k F_(T-k)(m-k,W)` are stable under spatial shift, additive shift,
reflection and the shifted Euler operator; they omit `k` rational-function
channels and have exact codimension `k(W-1)`.  The present defect bound allows
`k=N^(23/20+o(1))`.  Consequently the required new inequality must couple
the additive filtration rather than merely preserve it.  There is an exact
first coupling operator,
`B=(X-1)(partial_Z+X partial_X):F_T(m,W)->F_T(m,W+1)`, which lowers the
`Z`-filtration by at most one.  It cannot be iterated across the current
defect: the needed iteration count has power `23/20`, while the available
spectral degree has power at most `3/5`, and the accumulated height cost is
not `o(N)`.  It is therefore a thin-tail repair, not the missing inequality.
Nor can the scalar high-order ansatz compress the iteration: preservation by
`M(X)(partial_Z+X partial_X)^r` forces `(X-1)^r|M(X)`, hence spectral degree
at least `r`.  A viable high-order mechanism must use matrix channels or
quotient cancellation rather than a scalar polynomial multiplier.

Two overlapping redundant windows do span the global rational kernel and
give a short integral frame outside an `N^(17/10+o(1))` exceptional state.
The cofinal minimal-window circuit has height `exp(Omega(T))`, so a standard
minimal Forney/Popov basis cannot remove that state within `exp(o(N))` cost.
The exact remaining theorem is a boundary-aware exceptional-state
observability estimate for redundant windows.  Proving it would close the
Archimedean rank-one gate; the independent finite-place threefold-redundancy
Bockstein gate would still remain before the Roy/Schanuel assembly.

## 440. Forney theory closes rational controllability, not integral height

The literal family is a rank-`m` translation convolutional code over
`Q[x]`, with quotient `Q[x]/(x-1)^T`.  Its controllability rank after `R`
nodes is `min(T,mR)`, so its Forney indices are exactly the balanced integers
`floor(T/m)` and `ceil(T/m)`.  All finite allowed shifts of a Forney basis
form a rational basis of the corresponding finite jet kernel.  This removes
any ambiguity about rational boundary generation.

The active inequality is now an integral reduction theorem for this very
specific code: find a polynomial unimodularly mixed primitive Forney basis
whose maximum logarithmic Euclidean norm is `o(N)`.  Such a basis would prove
rank-one near-semistability directly.  The canonical Hermite/Krylov basis has
height `exp(Omega(T))`, with active power `27/20`, and therefore fails
strictly.  Bombieri--Vaaler controls the product of a larger redundant short
frame, but does not by itself distribute that gain across the `m` minimal
module generators.  The missing Archimedean theorem can equivalently be
called primitive Forney reduction, exceptional-state observability, or
canonical-short-space Toeplitz controllability; all three formulations must
retain Smith saturation and both finite boundaries.

## 441. Minimal-window Forney reduction is impossible

The near-square saturated kernel has an exact primitive-Pluecker obstruction.
For `T=mq+s` and `R=ceil(T/m)+1`, ratios of explicit confluent maximal minors
survive division by their common Smith gcd and contain the central-binomial
factor to power `m^2`.  Exact Cauchy--Binet therefore gives
`log covol(L_R)=Omega(mT)` and mean logarithmic covolume `Omega(T)`.
Every integral rational spanning family in that window contains a vector of
logarithmic norm `Omega(T)=N^(27/20+o(1))`.  Hence no minimal-window primitive
Forney basis, constant generator-lattice reduction, or redundant frame
confined to that width can meet the `o(N)` target.  The Archimedean route must
use genuinely larger redundant windows and eliminate their exceptional
state without collapsing back to a minimal reconstruction.

## 442. Mixed channel coupling moves the obstruction to denominators

The truncated-exponential multiplier produces an exact operator of spectral
degree one that lowers `r` additive channels at once.  This defeats the
scalar spectral-degree no-go analytically, but not arithmetically.  On the
literal integral kernel, middle-prime witnesses force restricted common
denominator logarithm `Theta(r)` for `W=o(r)`.  At the needed
`r=N^(23/20+o(1))` this is supercritical.  Replacing `X` by `X^q` can remove
those primes only with `log q=Omega(r)`, which is incompatible with the
global polynomial spectral width.  The remaining narrow possibility is a
special congruence-selected short packet whose extra content cancels these
denominators and whose finite shift matrix still has full rank.

## 443. A single breaker cannot have full finite Toeplitz rank

The special-congruence escape fails before height is considered.  Every
output of the mixed `r`-channel operator and every allowed spectral shift is
divisible by the same `M_r`.  Multiples of `M_r` in the global coefficient
box have exact dimension `(m-r+1)B`, leaving rank deficit at least
`(r-1)B+m-T`.  Its active leading power is `7/4`.  Thus factorial content,
primitive normalization and congruence selection cannot make a one-breaker
packet span the literal kernel.  The next viable algebraic target is a
multibreaker multiplier ideal satisfying an explicit finite-box Bezout rank
certificate, together with compatible `exp(o(N))` integral realizations.

## 444. More windows need a cross-observability minor

The quotient left after two redundant short windows is
`E_12=K/(U_1+U_2)`.  A third window closes it exactly when its short space
surjects onto `E_12`; equivalently a cross-window observability matrix has
full row rank.  Local codimension and covolume estimates cannot force this.
A common rational quotient can align the same exception across any finite
number of windows, and a literal four-window example retains one global
missing dimension despite very short integral local generators.  Therefore
the `N^(17/10+o(1))` exceptional power cannot be reduced merely by adding
BV-controlled windows.  A successful redundant-window theorem must exploit
the canonical norm cutoff to prove an actual cross-window nonzero minor.

## 445. Threefold oddness cannot be proved one diagonal at a time

In normalized log-Toeplitz coordinates, fixed-total-order Newton elimination
has an exact residual.  Its first coefficient is `2^(-s)` and all endpoints
are absorbed within their own diagonal exactly for
`T<=M+min(M,q-1)`.  This does not reach the conjectural threefold-redundancy
region.  An explicit odd case beyond the diagonal range shows that the
threefold theorem may still be true, but its proof must mix total orders and
cancel tails across multiple Bockstein layers.  Scalar load optimization,
initial derivative segments and one-step Newton extrapolation are now
excluded as proofs of the active finite-place gate.

## 446. Multiplier dimension is insufficient: transverse jets remain

The reflected and adjacent Taylor breaker pairs survive the coarse Bezout
dimension screen but their actual outputs satisfy `r` extra transverse jet
conditions independent of the literal longitudinal jet rows.  Their global
Toeplitz rank is therefore at most `d_B-r`.  This persists for every finite
family whose contact orders lie in `r<=s<=T-r`, including reflections and
spectral shifts.  Congruence content can change integrality but not these
linear equations.  Future multibreakers must explicitly generate the missing
normal jets, rather than merely generate a large multiplier ideal.

## 447. Canonical short spaces grow by observable shells

The canonical all-short definition does not force closure at a fixed
threshold.  A literal example has global shift rank `8/9` at squared norm
`6` and `9/9` at squared norm `8`.  In general the rank gained between two
thresholds is exactly the rank of the new successive-minimum shell paired
with the old annihilator quotient.  The remaining Archimedean inequality is
therefore a shell-observability nonzero minor with controlled integral size.

## 448. The first cross-diagonal Bockstein fan is exact

At `q>=2`, `M>=q`, `T=M+q`, two adjacent diagonal finite differences cancel
the first tail layer and leave one terminal class.  Every new endpoint tail
is an integer multiple of that class, proving equality of the old and
augmented literal ordinary-jet lattices.  This advances the finite-place zero
range by one row and identifies the factor three with the quadratic
logarithmic carry.  The next target is a higher fan contracting a growing
number of overrun rows, which is what the active threefold region requires.

## 449. Spencer normal coupling escapes the Taylor transverse no-go

In normal coordinates `u=X-e^Z`, preservation by
`C=sum_a M_a partial_X^a delta^s` is classified exactly: the tangential
multiplier needs contact `min(s,T)`, while every normal derivative multiplier
needs contact `T`.  Thus `M partial_X delta^s`, with contact `T` and unit
normal gain through order `r`, really generates the formerly missing normal
channels.

A single multiplier still cannot have full Toeplitz rank.  All outputs share
the factor `M`; for bidegree `(d,q)` the exact box deficit is at least
`mq+d(B+1-q)-T`, of active power at least `7/4` in the stable range.
Homogeneous contact multipliers can have `exp(o(N))` height, but normalized
transverse gain has no subcritical general bound.  The surviving target is a
multi-multiplier matrix Spencer packet with no common factor, actual finite
Toeplitz rank, and structured Smith-normalized height.

## 450. Shell observability is an escape-radius inequality

For each nonzero global annihilator `ell`, let `h_R(ell)` be the shortest
local integral vector, over all windows, on which `ell` is nonzero.  Then

```text
rho_obs=max_(ell!=0) h_R(ell),
S_W(H)=K_W  iff  H>=rho_obs.
```

This is the exact missing canonical-short-space inequality.  It is
direction-sensitive: covolume mean, theta mass, and a dual norm bound alone
do not control `rho_obs`.  The active supplier must use the literal
sliding-block Toeplitz structure to prove `rho_obs<=exp(o(N))`.

## 451. A maximal Bockstein fan reaches two overruns and then fails

With `u=1-v`, `w=yv/u`, adjacent maximal differences become powers of `w`.
Reversion at `t=w-2` gives

```text
y=3t+3t^2+(6/5)t^3+(3/10)t^4+...
```

The fan is integral for one overrun and 2-locally integral for two, proving
endpoint oddness through `T=M+q+2` in the stable range.  At the third overrun
the unique coordinate `3/10` has negative 2-adic valuation.  Literal Smith
computations remain odd there, so the next target is a second,
non-maximal-difference family.

## 452. External avoidance theorems identify the missing structured upgrade

The closest published directional results are avoidance versions of Siegel's
lemma, affine Diophantine small-solution bounds, and adelic lattice-point
counting.  They genuinely force a vector outside a prescribed hyperplane, but
their general bounds pay either the full subspace height or maximal augmented
minors.  Both are on the active `N^(27/10+o(1))` logarithmic scale, and the
full-height dependence is sharp for abstract skew lattices.

Forney and block-Toeplitz theory supply exact degree and rank, not primitive
integer coefficient height.  Fixed-symbol Toeplitz stability does not apply to
the growing symbol with `(x-1)^T` on the unit circle.  Arithmetic
Nullstellensatz bounds return an uncontrolled nonzero integer rather than a
unit Smith identity.  No checked external theorem proves
`rho_obs<=exp(o(N))`.

The exact new target is a jet-specific arithmetic unimodular-completion or
Wiener--Bezout theorem controlling both primitive coefficient height and the
finite-boundary Smith index by `exp(o(N))`.

## 453. Spencer transverse rank needs only one nonzero gain coefficient

For `Y=M partial_X delta^sP`, the transverse action modulo `Z^r` is
multiplication by `a(Z)=e^Z M_X(Z,e^Z)`.  Its coefficient matrix is triangular
Toeplitz with determinant `a(0)^r`.  Hence all first `r` normal channels are
recovered exactly when `M_X(0,1)!=0`; prescribing
`a(Z)=1+O(Z^r)` was unnecessarily strong.

The augmented existence screen therefore has only `T+1` rows.  For integral
`M`, no division by `a(0)` is needed for integral outputs or rational rank.
The remaining arithmetic cost is the Smith contribution of `a(0)^r` and the
combined boundary index of several multipliers.  The single-principal-factor
Toeplitz no-go is unchanged.

## 454. The third overrun is globally, not locally, absorbed in small cases

At `T=M+q+3`, complete ordinary-jet Smith lists agree before and after endpoint
augmentation for all `4<=q<=8` and `q<=M<=q+2`.  Exact HNF/LLL certificates
are short; the `(6,6,15)` endpoint certificate has 24 nonzero coefficients and
maximum absolute coefficient 17.

These certificates occupy the entire lower Hermite--Pade staircase rather
than a fixed number of top diagonals.  The local `3/10` obstruction therefore
rules out only fixed-width maximal fans, not integral absorption itself.  The
finite-place target is now a parameterized rectangular Hermite--Pade staircase
identity with controlled coefficients and 2-primary Smith content.

## 455. Matrix Spencer has rational rank but an integral primorial barrier

In completed normal coordinates the contact-`T` multiplier ideal is exactly
`(u,Z^T)`, so two local conormal generators are necessary and sufficient.
This is not merely formal: at `T=4` two explicit multipliers make the actual
shifted `M_i partial_X delta` outputs fill the complete finite contact kernel
over `Q`.  Thus the matrix Spencer proposal survives the rational-rank test.

Its direct integral-height form does not survive.  For the integer contact
matrix `A_T` and transverse row `ell(M)=M_X(0,1)`, every prime `p<T` satisfies
`row_p(A_T)=ell (mod p)`.  Hence

```text
prod_(p<T) p | ell(ker_Z A_T),
log ||M|| >= theta(T)-O(log q)=Omega(T)
```

for every transverse-active integral multiplier.  Since a generating family
for `(u,Z^T)` must contain such a member, adding more integral multipliers
cannot meet the active `o(N)` height budget.  The only remaining Spencer
escape is a rational multiplier whose primorial denominator is cancelled by
structured content in the actual integral source/output lattice before
primitive saturation; that cancellation is open.

## 456. The global finite staircase has an exact Newton--log formulation

Write `f(x)=sum_k a_k binom(x,k)`.  Old values at `0,...,M-1` are integrally
equivalent to `a_0,...,a_(M-1)`, while `f(M)` differs from an integer old-value
combination by the single coefficient `a_M`.  Moreover

```text
Delta^n f^(r)(0)=sum_(s>=r) a_(n+s)[t^s]log(1+t)^r.
```

Therefore endpoint absorption for degree `<T` is integrally equivalent to
integer polynomials `D_r`, `deg D_r<M`, satisfying

```text
sum_(r<q) D_r(t) log(1+t)^r = t^M mod t^T.
```

This is the exact parameterized global Hermite--Pade staircase, not merely a
heuristic analogy.  Its least right-side multiplier is the ratio of the old
and augmented top determinantal divisors.  At `T=M+q+3`, exact computation
gives multiplier one for all `4<=q<=20`, `q<=M<=q+2` (51 cases), but an
all-parameter construction and subcritical coefficient bound remain open.
Ordinary Bhargava point orderings do not directly prove it because the
ordinary derivative columns retain their factorial layers.

## 457. Source derivative content cancels Spencer denominators only partially

In the first rational-full-rank example, normalize the two transverse gains
by dividing the multipliers by `6` and `12`.  Using the saturated integral
source contact lattice, the cleared actual output matrix has rank 31 and
Smith factors

```text
1^10,2^10,4^8,12,24^2.
```

After dividing by 12 and intersecting the complete rational image with the
integral target contact lattice, the remaining factors are `1^29,2^2`.
Thus derivative content really cancels most of the multiplier primorial, but
the integral normalized image still has exact index four, purely at `p=2`.
This is a finite positive/negative diagnostic, not an asymptotic no-go.

The surviving Archimedean target is now the `p`-primary Smith profile of the
combined rational-multiplier/source-derivative map.  A further typed issue is
whether the actual Roy target metric uses the ordinary monomial integral
lattice; only in that coordinate system does the transverse primorial
immediately force an `Omega(T)` last-minimum lower bound.

## 458. The declared raw jet lattice is not rank-one near-semistable

The coordinate audit resolves the preceding type question: the current T4
target is the saturated kernel of the raw ordinary-derivative matrix inside
the ordinary monomial lattice, with the ordinary coefficient Euclidean norm.
No later interface changes this owner to a divided-power lattice.

For `ell(P)=partial_X P(0,1)`, the prime-row congruence gives
`prod_(p<T)p | ell(L)`.  Projecting the ambient coefficient vector of
`ell/g` to `span_R L`, where `ell(L)=gZ`, gives a literal nonzero dual vector:

```text
lambda_1(L^dual) <= (B+1)^(3/2)/prod_(p<T)p = exp(-Omega(T)),
lambda_rank(L)(L) >= exp(Omega(T)).
```

Since the active geometric-mean logarithm is only `N^(9/10+o(1))` while
`T=N^(27/20+o(1))`, the proposed rank-one near-semistability inequality is
false for this declared lattice.  Spectral translation preserves `ell` on
the contact kernel, so a target-height short Toeplitz packet cannot evade the
same codimension-one obstruction.  The raw-lattice Archimedean route is
closed.  Any replacement must introduce a genuinely new divided/weighted
integral owner and reprove its metric, covolume, theta duality, finite-place
return, and same-object Roy interface.

## 459. Ordinary endpoint thresholds have a residue-sensitive 2-adic profile

A multilevel Bockstein elimination, calibrated pointwise against exact Smith
forms, computes the first positive ordinary endpoint gain for `q<=15` and
`M<=12`.  The threshold is piecewise linear but not a function of `3M`,
`M+2q`, or redundancy alone.  For `M=5,...,12` in the scanned range it has
slope four in `q`, with intercept jumps at `M=8` and `M=12`; for example
`tau(6,6)=26`, `tau(10,10)=50`, and `tau(12,12)=64`.

The `T=M+q+3` positive family through `q=8` remains valid, but its lower
condition matters: `(q,M,T)=(3,3,9)` has 2-adic gain two.  Ordinary and Hasse
thresholds are also genuinely different: at `(q,M)=(5,4)`, the ordinary
threshold is 20 while the Hasse threshold is 12.  These data reinforce that
the missing theorem is an ordinary-confluent 2-ordering/Hermite--Pade theorem,
not a cardinality-only redundancy estimate.

## 460. Three integral seeds prove the H3 staircase for `4<=q<=23`

If an integer seed of width `s` satisfies

```text
sum_(r<s) E_r(t)log(1+t)^r=t^s mod t^N, deg E_r<s,
```

then multiplying by `t^(M-s)` proves the target at every `M>=s` and every
`s<=q<=N-s-3`.  Exact seeds `(s,N)=(4,14),(5,21),(6,32)` therefore prove the
literal ordinary-jet endpoint absorption at `T=M+q+3` for every `M>=q` and
`4<=q<=23`.

The inverse binomial transform gives a closed integer formula for every
ordinary derivative coefficient, with no Hasse substitution, and
`log ||c||<=M log 2+O(1)`.  Thus the third-overrun finite gate is now a theorem
on a substantial parameter interval.  The all-`q` problem reduces to an
overlapping family of integer seeds with `N_s-s-3` unbounded; no such general
seed formula is yet proved.

## 461. Same-polynomial owner changes cannot remove the primorial height

For any transverse-active rational line in the same contact-polynomial
space, its primitive ordinary integral representative has projective height
at least `theta(T)-O(log B)=Omega(T)`.  This is coordinate invariant.  A
divided or Smith-weighted owner can only move the cost among the infinite
norm, coefficient denominators, and finite return indices.

Exact comparison of additive divided powers, divided Newton coordinates,
and Smith-dual weighting confirms this.  The divided Newton owner has
subcritical shift, return, and Gram-comparison costs, but primes between
`max(m,B)` and `T` reproduce the same transverse congruence.  Hence no
rational owner change in the current polynomial auxiliary space can restore
a full subcritical transverse frame.  The two genuine exits are a different
auxiliary-function space, or a new Roy consumer theorem factoring through
the codimension-one subspace `L intersect ker ell`.

## 462. Exponential Hermite--Pade seeds extend H3 through `q=41`

After `t=e^z-1`, an integer seed becomes a confluent exponential relation

```text
sum_(k=0)^s A_k(z)e^(kz)=O(z^N), deg A_k<s, A_s=-1.
```

The classical residue perfect-system construction gives rational order
`s^2`, but it does not supply the primitive integral normalization `A_s=-1`;
that is exactly a top-minor content condition.  Two new exact primitive seeds
at `(s,N)=(7,40)` and `(8,52)` extend the seed-shift theorem to every
`M>=q` and `4<=q<=41`.  Their next endpoint orders are respectively 2 and
15, proving that 40 and 52 are the maximal integral orders at those widths.

For `s=4,...,10`, the maximal observed orders are
`14,21,32,40,52,65,85`.  They grow roughly quadratically but have varying
first obstruction primes, so no polynomial formula is claimed.  The all-`q`
target is now a uniform primitive-minor theorem at order `c s^2`, plus a
certificate-height theorem; the current literal certificates give only
`log ||c||=O(M)`.

## 463. The primorial obstruction is a transverse HN flag, not one line

Write `D=partial_Z+X partial_X`, `E=X partial_X`, and
`ell_(k,a)(P)=(D^a E^k P)(0,1)`.  For every prime
`p>max(m,B)` with `kp+a<T`, the raw jet row satisfies

```text
D^(kp+a)P(0,1) = ell_(k,a)(P) mod p.
```

For the one-level family `ell_(1,a)`, the first `R` restrictions to the raw
kernel are independent whenever
`T+R-3<(m-1)(B+1)` and `R<=mB`.  Spectral translation acts on this flag by a
lower-triangular Pascal matrix, so its common kernel is translation invariant.
The exact image on each successive common kernel is a ratio of determinantal
divisors, not merely the gcd of the corresponding row on the original kernel.

At the active scale one may remove `R=O(T)` such directions and still retain
rank `N^(9/5+o(1))`.  This proves bulk dimension only; it does not prove a
short basis, slope concentration, or uniform independence of a growing
two-dimensional `(k,a)` rectangle when the number of levels itself grows.

## 464. A partial codimensional Roy truncation is affordable but insufficient

Taking the rigorously controlled one-level depth
`R=floor(m/log N)=N^(6/5+o(1))` produces an `R`-step primorial HN flag.  Thus
factoring through `L intersect ker ell` alone is insufficient.  Factoring
through this partial common kernel `L_R` is compatible with the parameter
budget:

```text
R/d=N^(-3/5+o(1)),
RT=N^(51/20+o(1)) < N^(27/10+o(1)),
the average-slope correction has power 3/4 < 9/10.
```

This does not remove the full short-dual frontier: later analysis proves that
even most short `k=1` directions, as well as the multilevel directions, remain.
Thus the calculation is only a partial-truncation budget, not a sufficient
Archimedean supplier.

Tracing the consumer nevertheless shows that the final endpoint determinant and Roy zero
estimate do not require recovering `L/L_R`.  Full transverse span first
enters in the current sufficient supplier for hitting an arbitrary marked
mod-16 class.  The replacement target is therefore the same-object statement
`CodimensionalMarkedIncidence`: a good marked class must meet `L_R/16L_R`,
and the Roy-small packet inside `L_R` must hit that intersection.  Neither
incidence assertion is currently proved.  The raw all-coset covering theorem
has been replaced by this narrower conditional gate, not solved.

## 465. All-`s` residue formula localizes primitive-content failure

For the full-order exponential Hermite--Pade system, put

```text
G_(s,k)(x)=1/((x-s) product_(j!=k)(x-j)^s).
```

The unique rational coefficients satisfy

```text
[z^m]A_(s,k)=((s!)^s)/(m!(s-1-m)!) G_(s,k)^(s-1-m)(k),
e^(sz)+sum_(k<s) A_(s,k)(z)e^(kz)=O(z^(s^2)).
```

The least possible full-order endpoint multiplier `d_s(s^2)` is exactly the
lcm of the denominators of these coefficients.  The ordinary confluent
Vandermonde determinant is

```text
product_(k,r) r! * product_(i<j)(j-i)^(s^2).
```

Consequently `v_p(d_s(N))=0` for every `p>=s` and `N<=s^2`: every content
obstruction is at a prime below `s`.  Also
`d_s(s^2) | s! lcm(1,...,s)^(s^2)`, yielding a cleared rational relation of
logarithmic height `O(s^3 log s)`.  This relation has endpoint multiplier
`d_s(s^2)`, generally not one.  Thus the exact all-`s` content formula is now
proved, while an infinite quadratic primitive subsequence, a uniform
quadratic primitive-order lower bound, and subcritical primitive height all
remain open.

## 466. Fixed-level multitheta primorial rank has a Wronskian theorem

For fixed `K`, consider all rows `ell_(k,a)` with `1<=k<=K` and `0<=a<R`.
Put

```text
d_s=(T-1)+(s-1)(R-1)-s(s-1)/2.
```

If `T>=R`, `m>=K+1`, `B>=K`, and

```text
d_s < (m-s+1)(B-K+s) for every 1<=s<=K+1,
```

then the longitudinal rows together with these multilevel rows have exact
rank `T+KR`.  The proof stratifies a possible relation by the true dimension
`s` of its polynomial components and compares the degree of their Wronskian
with the multiplicity forced at at least `B-K+s` nodes.  This avoids the false
inference that a zero full Wronskian always annihilates every component.

At the active scale, every fixed `K` and `R=O(T)` satisfies the criterion, so
the common bulk has exact rank `d-KR=N^(9/5+o(1))`.  The restriction
`m>=K+1` is substantive: for `K=2,(m,B,T,R)=(2,3,3,2)`, the relation is the
operator identity `(D-E)^2=partial_Z^2`.

Rank is still not height.  Since
`log ||ell_(k,a)||=O(a log(a+B)+K log B+log(mB))`, the present primorial bound
gives `KR` independent exponentially short dual classes only for fixed `K`
and `R=o(T/log T)`.  For `R=Theta(T)` it proves rank and image indices, not a
short HN batch.

## 467. Small-prime primitive content is a higher Smith problem

For every prime `p<s`, the ordinary exponential-jet matrix and its endpoint
augmentation have the same exact rank

```text
rank_Fp J = rank_Fp(J|e_s) = min(N,p^2).
```

Thus no Lucas-style one-level mod-`p` rank jump can detect the first primitive
failure; the obstruction begins at `p^a`.  There is nevertheless an explicit
local primitive block.  With

```text
L=min(p-1,floor(s/p)),
```

normalized confluent interpolation on the nodes `s-p,...,s-Lp` gives an
ordinary-derivative endpoint coefficient exactly one over `Z_(p)`, proving
`v_p(d_s(N))=0` for `N<=Ls`.

A complementary one-centre Taylor argument gives

```text
v_p(d_s(N)) <= max(0,E_p(s,N)-K_p(s,N)),
K_p(s,N)=min_(s<=r<N)(a r-v_p(r!)),
a=floor(log_p s).
```

Equivalently the minimized expression retains the base-`p` digit sum, so it
cannot be replaced blindly by its value at `r=s`.  The local block degenerates
to order `s` at `p=2`; consequently a uniform `c s^2` primitive theorem now
requires a genuinely multilevel 2-adic confluent Smith bound.  The available
local coefficient estimate is not yet a global subcritical integer height.

## 468. The proved full short-dual frontier has linear codimension

A uniform sufficient shortness region is

```text
1<=k<=K=Theta(T/m),
0<=a<A_k=Theta(T/(k log T)).
```

The growing-`K` Wronskian criterion proves every row in this staircase
independent on the raw kernel.  Harmonic summation gives

```text
Q=sum_k A_k=Theta(T),
certified negative dual-slope mass=Omega(T^2/log T).
```

Consequently deleting only the `k=1` prefix `m/log N` is rigorously
insufficient: it removes only an `N^(-3/20+o(1))` fraction of the certified
mass.  Deleting the full staircase has codimension `Theta(T)=o(d)`, and its
explicit primorial charge `Theta(T^2/log T)` is one logarithm below the total
covolume scale `Theta(T^2)`.  However this is a lower bound on known bad
slope mass, not an upper bound for the exact Smith index or Euclidean exterior
distortion.  Gram angles are uncontrolled.  Therefore the full-frontier bulk
determinant and a short basis for its common kernel remain open.

## 469. Marked incidence splits into modular, Bockstein, and smallness gates

Let `C` stack the longitudinal rows and the chosen transverse rows.  The
explicit polynomial `P_dag(W^8-1)^2` has the required marked Smith profile and
lies in `ker(C mod 16)`, so good-class modular compatibility is proved.

Exact lifting is strictly stronger.  For a representative `g` with `Cg`
divisible by 16,

```text
[g] has a representative in ker_Z(C)  iff  Cg/16 belongs to im_Z(C).
```

Equivalently, for `B=L->I=B(L)` and `L_R=ker B`, the split exact sequence
gives

```text
image(L_R/16L_R -> L/16L)=ker(L/16L -> I/16I).
```

For an affine good family `g_0+H`, incidence is exactly
`-pi(g_0) in pi(H)`.  Fixed finite examples contain both adjacent successes
and failures, so modular incidence does not imply Bockstein vanishing.  At
the active scale uniform exact good-class incidence is open; Roy-small
hitting of such an exact class is a separate, strictly later gate.

## 470. The full-frontier metric gate is an exact Schur--Smith ratio

Let `A` be the raw longitudinal jet matrix, `C` the selected staircase rows,
`L=ker_Z A`, and `L_S=ker_Z[A;C]`.  With
`P_L=I-A^t(AA^t)^(-1)A` and determinantal divisor `Delta`, one has

```text
covol(L_S)/covol(L)
 =sqrt(det(C P_L C^t))/(Delta([A;C])/Delta(A))
 =product_r rho_r/g_r.
```

Here `rho_r` is the Euclidean distance of the new row from the preceding real
row space, while `g_r=Delta(A_r)/Delta(A_(r-1))` is its exact image gcd on the
preceding saturated integer kernel.  For the proved short staircase,

```text
-Theta(T^2) <= log covol(L_S)-log covol(L)
             <= -Omega(T^2/log T).
```

The needed statement is precisely
`sum_r log(g_r/rho_r)=O(T^2/log T)`.  A raw-jet moment subfamily has projected
normalized Hilbert volume `exp(-(log 2)R^2+O(R log R))`, so independence and
individual row norms do not imply adequate angles.  At `R=T/log T` this
particular loss is only `T^2/log^2 T`; it is a warning rather than an active
counterexample.  The two-sided Schur--Smith estimate remains open.

## 471. Powers of two have full quadratic 2-local primitive order

The one-centre condition `E_2<=K_2` is not necessary: already at `(s,N)=(3,7)`
it fails while the endpoint denominator remains odd.  Direct valuation of the
all-`s` residue formula gives the correct multilevel replacement.  If
`s=2^a`, every full-order coefficient is in `Z_(2)` and the endpoint
multiplier is exactly one.  Hence

```text
v_2(d_s(N))=0 for every N<=s^2 and s=2^a.
```

This supplies an infinite quadratic-order subsequence for the 2-local gate.
It does not prove global primitiveness: odd primes below `s` still divide the
full denominator in examples such as `s=4,8`.  The finite target is therefore
an odd-prime theorem along the power-of-two widths, or a compatible family of
local quadratic certificates whose intersection is global and has
subcritical coefficient height.

## 472. A full-dimensional good affine family reduces exact lift to one image

Put `H_s=(W^(8s)-1)^2`, `G_s=P_dag H_s`, and
`K_(q,s)=Z^q(G_s-G_1)` in the allowed coefficient box.  Every such direction
is null under all longitudinal and selected transverse rows modulo 16, and
the same six-column marked Smith profile is preserved.  The number of
independent parameters is

```text
(A-2)(floor((B-2)/16)-1)=Theta(AB)=N^(9/5+o(1)),
```

so parameter dimension is no longer the obstruction.

For `beta_C(g)=[Cg/16] in coker(C)[16]`, exact incidence is equivalent to

```text
-beta_C(G_1) in span{beta_C(K_(q,s))}.
```

Fixed models show that the variable family repairs failures of the fixed
Hurwitz cylinder.  Uniform active surjectivity of this structured Bockstein
image remains open; raw derivative pivots contain factorials, so a formal
triangular recursion without matching divisibility cannot prove it.  Even
surjectivity would not establish Roy-small hitting.

## 473. The full staircase reduces to a dyadic discrete Sobolev--Smith theorem

The actual row Gram is the discrete diagonal Sobolev form

```text
<f,g>=sum_(j=0)^B sum_(i=0)^(m-1)
      (partial_x^i f)(j,j)(partial_x^i g)(j,j),
```

followed by Schur projection against `span{x^h:0<=h<T}`. It is not a
continuous two-dimensional Hilbert moment matrix. In the active range the
degrees satisfy `a/B -> infinity`, and exact power-moment models show
exponential endpoint concentration, so a continuous Christoffel transfer is
invalid without a new uniform high-degree discrete estimate.

Put the staircase levels `k` into blocks `2^b<=k<2^(b+1)`. Each block has
`q_b=Theta(T/log T)` rows and

```text
sum_b q_b^2=Theta(T^2/log T).
```

If `G_b` is the complete successive Smith product and `V_b` the orthogonal
pivot product, both after all previous blocks on the same saturated kernel,
then the exact Schur--Smith identity shows that
`log(G_b/V_b)=O(q_b^2)` for every block would prove the target
`sum_r log(g_r/rho_r)=O(T^2/log T)`. Neither the extra-Smith part nor the
normalized-angle part is presently proved. No active `Omega(T^2)`
counterexample is known. Thus the Archimedean terminal is open, but its
smallest multiscale supplier is now identified exactly.

The bare block formulation above is subsequently refuted by the first block;
Section 477 gives the corrected baseline-subtracted supplier.

## 474. The current three inequalities are suppliers, not the final assembly

Closing primitive content, the actual based Gram bound, and augmented
Bockstein incidence does not by itself imply Schanuel. The audited typed route
is

```text
FC + actual based GG
+ UAR for every relation/window
+ actual arbitrary-relation primitive owner split
+ same-object production-Hasse to raw Roy-small attachment
=> actual DROC by absolute based elementary invariance
=> Roy/product-formula contradiction after the final quantifier audit.
```

The absolute elementary invariance step is available once these inputs are
present. `UAR`, the arbitrary-relation owner split, the same-object
production-Hasse attachment, and the final Roy/Schanuel quantifier assembly
remain open. Consequently the finite and Archimedean work here supplies
necessary middle gates rather than a proof claim.

## 475. Full-frontier Bockstein incidence is a top-Fitting equality

For the observation matrix `C`, divided direction columns `Y`, and target
`y_0=CG_1/16`, exact incidence is equivalent to
`v_2 Delta_r([C|Y])=v_2 Delta_r([C|Y|y_0])`. The quotient of these top
determinantal divisors is exactly the order of the target Bockstein class.

The unqualified surjectivity claim is false: at
`(A,B,T,R)=(3,34,41,2)` the two valuations are `494` and `493`, so a residual
class of exact order two survives. At `T=40` both are `464`.

The mechanism is structural. Divided Hurwitz moments have the factor
`2^(3h-3)(2^(h-1)-1)(s^h-1)`, while ordinary `Z^q` shifts introduce falling
factorials `(h)_q` with nonunit 2-adic pivots. Thus coefficient-space rank and
parameter dimension cannot establish integral surjectivity. The active
growing-scale top-Fitting equality remains open, and Roy-small hitting must
come strictly after it.

## 476. Global primitive order reaches one half of the full quadratic range

For every `s>=2`, prime-adapted nonuniform residue multiplicities prove

```text
d_s(floor(s^2/2))=1.
```

For `p<s`, take `q` to be the largest power of `p` not exceeding `s`, put
`r=s mod q`, and assign multiplicity one below `r` and multiplicity `s`
above it. The residue relation has order `r+s(s-r)>s^2/2`. Complete residue
blocks at every `p^h|q` pay both the inverse-series loss and the ordinary
derivative factor `v_p(m!)`, leaving all coefficients in `Z_(p)` with
endpoint multiplier exactly one. Primes `p>=s` are excluded by the unit
confluent determinant, and local membership at every prime gives the global
integral result.

This closes the primitive-content existence gate with uniform quadratic
constant `1/2`. It does not close its metric companion: generic HNF/minor
bounds give only `log H=O(s^4 log s)`, not the required subcritical
`o(N_0)`. Compressing the primewise certificates into one short global
Bezout certificate is now the finite-place height problem.

## 477. The bare dyadic block bound is false; only excess may be quadratic

For the first block `S_0={(1,a):0<=a<A_1}`, exact same-kernel divisibility and
the ambient norm bound give

```text
log(G_0/V_0)=Omega(T^2/log T),
q_0^2=Theta(T^2/log^2 T).
```

Thus the uniform bare assertion `log(G_b/V_b)=O(q_b^2)` is false. Its missing
term is not an angle artefact: it is the forced primorial-minus-numerator
baseline already present row by row. A Newton/falling-factorial row change is
unimodular on the lower set and preserves both the Smith product and the Gram
determinant, so it cannot remove this term.

Define

```text
W_b=sum_((k,a) in S_b)
    (log Pi_(k,a)-log ||ell_(k,a)||_2)_+.
```

The corrected possible theorem is
`log(G_b/V_b)<=W_b+O(q_b^2)`, equivalently separate `O(q_b^2)` control of the
extra Smith factor `G_b/Pi_b` and normalized angle loss `V_b/N_b`. Since both
`sum_b W_b` and `sum_b q_b^2` have order `T^2/log T`, this would still close
the global target. Both excess estimates remain open.

## 478. Translated masks repair the fixed Bockstein failure without changing the mark

The enlarged directions `K_(q,t)=Z^q W^t G_1`, for `0<=q<=A-3` and
`8<=t<=B-18`, remain null for every augmented row modulo 16, preserve the
fixed low six-row mark, and give `(A-2)(B-25)=Theta(AB)` independent
directions. Their divided observations form explicit coupled
confluent-Pascal blocks. Passing from consecutive `W^(8+i)` to
`W^8(W-1)^k` is an integral unitriangular change of basis and exposes the
associated-graded vanishing orders without divided-power denominators.

This translated family repairs the exact order-two counterexample at
`(A,B,T,R)=(3,34,41,2)` using nine directions. It strictly improves the
scale-only family, but does not yet prove the active Fitting equality. The
remaining theorem is a layerwise comparison between the confluent-Pascal
factorial pivots and the 2-primary Smith filtration of `C`.

## 479. Newton leading order cannot close active Bockstein surjectivity

For the fixed seed, `J_h(G_1)/16` first appears at `h=8` with 2-adic
valuation `6=v_2(8!)-1`, while the transverse divided jet first appears at
order two with valuation four. In the integral Newton basis the first
longitudinal pivot at total order `n` has valuation exactly `v_2(n!)-1`;
the transverse one has valuation `v_2(n!)+3`.

Consequently the order flag supplies only `A+B-28` distinct binary layers,
whereas the active longitudinal deficit is `T-A-B+O(1)`. Order triangularity
alone cannot prove the active Fitting equality. The exact translated matrix
factors through a seed lower-triangular convolution and a shifted-Stirling
block; the remaining finite gate is a target-specific theorem that redundant
shifted-Stirling Fitting minors compensate the seed valuations relative to
the Smith layers of the same augmented `C`.

## 480. CRT and Bezout reduce primitive certificate height to the critical scale

The primewise half-quadratic residue certificates admit exact common
denominators `D_p` with `p` not dividing `D_p`, all prime factors below `s`,
and `gcd_(p<s) D_p=1`. A bounded Bezout combination therefore produces one
global integer ordinary-jet certificate with endpoint multiplier exactly one.

The light/heavy profiles are two intervals. At every `ell^h` level their
residue-class counts differ by at most one, which yields

```text
log D_p=O(s^2),  log H_s=O(s^2).
```

This supersedes the generic `O(s^4 log s)` estimate. It is still critical
relative to `N_0=Theta(s^2)`, not subcritical; `log H_s=o(s^2)` remains open.

## 481. A linear multi-auxiliary Roy exterior exists before T4 totalization

The common affine-fibre box contains `N^(9/5+o(1))-O(N^(17/10+o(1)))`
independent integer auxiliary polynomials, all small for the same complete
raw Roy row set. Since the complete raw sampling map is injective, any `r`
chosen columns have a nonzero adaptive `r` by `r` row minor. Hadamard retains
the full `r`-fold smallness gain.

Dividing the coefficient exterior by its Pluecker content only makes every
analytic minor smaller, so an individually small saturated basis is not
needed. This gives a genuine linear multi-auxiliary alternating provider and
avoids the rank-one principal-power defect of shifts of one polynomial. The
fixed symmetric relation-label placement and survival through the actual T4
totalization remain open; hence this is a raw UAR supplier, not UAR.

## 482. The primorial baseline is cutoff-free and the remaining excess is nonnegative

For every prime with `kp+a<T`, the integral falling-factorial identity and
Fermat give

```text
F_(kp+a)=ell_(k,a) mod p
```

on every raw coefficient column, without a restriction involving `m` or
`B`. Hence the full squarefree product
`Pi*_(k,a)=product_(kp+a<T) p` divides the functional image on the base
kernel and on every later successive saturated kernel.

Adding back the formerly excluded low primes changes each dyadic block by
`o(q_b^2)` and the full staircase by `o(T^2/log T)`. With `N_b` the product
of ambient row norms, the corrected excess is exactly

```text
log(G_b/V_b)-log(Pi*_b/N_b)
 =log(G_b/Pi*_b)+log(N_b/V_b).
```

Both terms are nonnegative. The remaining Archimedean theorem must therefore
bound higher-prime-power/successive-kernel Smith amplification and normalized
Schur angle loss separately by a total `O(q_b^2)` per block.

## 483. The first high-prime Smith lift is a twisted Krylov transversality problem

For `p>max(m,B)`, the integral endomorphism `H_p=(D^p-E)/p` satisfies

```text
(D^(a+kp)-D^aE^k)/p
 =k D^aE^(k-1)H_p mod p.
```

Thus extra `p^2` divisibility beyond the cutoff-free squarefree baseline is
controlled exactly by the rank of an `H_p`-twisted staircase modulo `p`,
after quotienting by the base Krylov rows and all earlier block rows. The
high-prime Smith problem is now a finite-field controllability/transversality
theorem. Small primes still require confluent treatment.

## 484. The translated Bockstein gate is a global `(q,t)` Fitting optimization

The translated observation matrix factors integrally as a seed
lower-triangular convolution times a shifted-Stirling block. Prefix Hermite
minors have the standard confluent Vandermonde determinant, and consecutive
nodes minimize their 2-adic collision energy. This statement is restricted
to prefix derivative columns: arbitrary `q` columns can remain independent
even when nodes collide, so the quadratic prefix collision is not the global
Fitting minimum.

A unit minor is nevertheless impossible by the all-minor factorial-column
lower bound. The correct remaining problem is the joint global optimization
over `(q,t)` and identification of its Fitting gcd, including the transverse
augmentation. Displaying one confluent minor supplies only an upper bound on
the gcd valuation.

## 485. The true endpoint-one height lies between `s^(3/2)` and `s^2`

Let `H_min(s)` be the least coefficient height of an endpoint-one certificate
at `N=floor(s^2/2)`. Applying every certificate to a rescaled degree `N-1`
Chebyshev polynomial gives

```text
(1-o(1))s^(3/2) <= log H_min(s) <= O(s^2).
```

The lower bound is universal: the old-node derivatives cost only
`exp(O(s log s))`, while extrapolation one unit beyond `[0,s-1]` has size
`exp((1+o(1))s^(3/2))`. The upper bound is the CRT/Bezout construction.
Exact small cases have `H_min(2)=H_min(3)=1`; hence the CRT critical height is
not automatically minimal. Neither an `Omega(s^2)` obstruction nor an
`o(s^2)` construction is presently proved.

## 486. The longitudinal translated and target blocks match through valuation three

In shifted-Stirling coordinates every translated column contains `q!k!`.
Modulo 16, all columns with `q>=6` or `k>=6` vanish, so the active shallow
image is controlled by a universal 36-column block. Its exact nonzero Smith
spectrum below valuation four is

```text
1^4, 2^4, 8^4.
```

The 36 polynomial-exponential sequences satisfy the monic recurrence
`product_(k=0)^5(X-k)^6`, so later rows are integral combinations of the
first 36 and cannot change this spectrum. The same block occurs in the full
longitudinal target `C`; hence their shallow Smith spectra agree uniformly.

The seed convolution shifts the relevant target window by roughly five
longitudinal and four transverse valuations. Therefore the shallow match is
not the desired Fitting equality. The remaining gate is the augmented
shifted-window Fitting problem for `L(v)M+L(u)M diag(t)` against the matching
deeper Smith windows of `C`.

## 487. A fixed global relation resolution removes localization support drift

For every fixed characteristic-zero relation prime, choose one finite
polynomial free resolution over `Q`, clear its coefficients once, and apply
the Hasse block functor. The resulting integral complexes are square-zero at
every order, form literal prefixes, retain fixed support padding and have
relation-side logarithmic height `O_p(h log(h+2)+T)`, which is subcritical on
the active schedule. The primitive lowest-jet augmentation is literal.

This closes the former `O(h deg s)` localization-support obstruction on the
relation factor. Actual production-label attachment, raw Roy-row attachment,
and hence UAR remain open.

## 488. CDR is a positive Sobolev-kernel recurrence, not a Jacobi recurrence

The exact Chebyshev jet sum gives
`log H_R(s)>=s^(3/2)-2s log s+O(s)`. The full discrete Sobolev Christoffel
kernel grows by nonnegative determinant-quotient increments. Multiplication
by `x` is not self-adjoint for the derivative inner product, so the ordinary
three-term Favard/Jacobi recurrence is unavailable; only a full Hessenberg
recurrence is automatic. The needed subquadratic upper bound remains open.

## 489. AAC has two exact Archimedean routes after finite primitivity closes

Endpoint-one solvability and all local primitive conditions are closed. The
remaining affine height follows either from CDR plus IJCS,
`-log gamma_s=o(s^2)`, or from the stronger reverse-Minkowski/HN condition

```text
sup_(0!=Gamma subset Lambda_s^*)
  -(1/rank Gamma)log det Gamma=o(s^2).
```

With `P_s` the kernel projection, the latter is the all-rank Schur--Gram
bound `-(1/(2r))log det(Z^tP_sZ)=o(s^2)` for every primitive projected
integer frame. Total determinant control alone is insufficient.

## 490. H_p transversality has an exact positive range and an exact failure

At a nonzero node, `D=j exp(y)` and `H_p=q_p(j)+jy`. Fixed-`r` consecutive
symbols have rank `min(c,S_r)`, giving a uniform independent width
`<B(m-r)`. Unrestricted full rank is false: at `(5,2,2,2)`,
`D^2H_5^2+DH_5^2+4H_5^2=0 mod 5`. The remaining finite theorem is the
weighted relative rank defect on the actual frontier plus the small-prime
confluent carry, not generic transversality.

## 491. The four advances do not bypass the actual-object interfaces

CDR/AAC can close a certificate-height supplier; `H_p` advances FC; the
fixed resolution advances the relation side of UAR. None constructs the
based attachment into permitted production labels or identifies the
normalized relative cocycle with raw Roy-small rows. The authoritative
conditional closure remains

```text
FC + actual based GG + UAR + (DROC or (FFB3+AEO)).
```

The direct shortest branch is actual relative DROC after a uniform based
fixed-resolution attachment. Schanuel remains unproved.

## 492. Rank one propagates to every Schur slope

Let `ell_s` be the Euclidean first minimum of the projected dual jet lattice.
Minkowski's first theorem gives, for every rank-`r` sublattice,

```text
det(Gamma)^(1/r)>=ell_s/sqrt(r).
```

The IJCS polar minimum lies between `ell_s` and `s ell_s`.  Hence IJCS,
Euclidean rank one, and the hereditary all-rank determinant condition are
equivalent at the `s^2` scale.  The previous description of middle exterior
ranks as an independent gate is withdrawn.  The remaining AAC inequality is
the rank-one integral jet-code separation bound.

## 493. Production attachment is one integer system plus two metric gates

For finite grammar variables `u`, transported row `h(u)`, actual endpoint
`D^+` and owner `E`, a relative-DROC attachment exists exactly when

```text
G u=g,   h(u)E=1,   (h(u)-lambda)D^+=3t
```

has an integral solution.  This combines grammar, owner normalization and
every production-collar congruence into one Smith/Hermite membership test.
The least joint height of `(u,t)` is a separate affine-lattice optimization;
the required Roy packet rank and smallness are separate analytic gates.

## 494. `U=3` gives a specialized `D_3` packet, not a complete theta flag

The relation-free fold satisfies

```text
ev_3 F_pure(b)[j,r]
 =D_3^r(sum b_(m,k)(3)X^kY^m)(j,2^j).
```

This proves an exact rank-one algebraic compression, but the specialized
coefficients need not be those of the selected Roy polynomial.  Positive
production-Hasse rows obey a mixed coefficient/Euler product formula.  Pure
`D` and `D_3` powers already fail to recover all mixed second jets; adding all
mixed compositions is rationally sufficient but has a non-unimodular
`2^(q(q+1)/2)` change-of-basis determinant.  Same-object mixed-row smallness
and its 2-primary ledger remain open.

## 495. The IJCS/global-covering premise is false; retain only its conditional implication

Two literal confluent maximal minors have ratio

```text
log R_s=(log 2/8)s^4+O(s^3 log s).
```

The saturated-kernel Gram identity then forces a projected-dual vector with

```text
liminf_(even s) -log ell_s/s^2 >= log 2/4.
```

Since the IJCS polar minimum differs from `ell_s` by at most a polynomial
factor, the desired little-oh statement is false.  Rank-one propagation
therefore makes all four former formulations fail together:

```text
IJCS little-oh premise                         FALSE;
Euclidean rank-one little-oh premise           FALSE;
hereditary all-rank Schur--HN premise           FALSE;
phase-blind global covering-radius premise      FALSE.
```

The statements

```text
CDR + IJCS -> subcritical endpoint height,
CDR + hereditary all-rank slope -> subcritical endpoint height
```

remain valid conditional implications.  Their shared premise is now
disproved, so they are not live proof routes and must not be used in the
Schanuel assembly.  This supersedes the live-route interpretation of
Sections 489 and 492 without deleting their implication theorems.

The minor-ratio no-go concerns the worst affine phase.  It does not prove a
quadratic lower bound for the distinguished endpoint-one coset.  The main
replacement is the endpoint-anchored phase-weighted theta/CVP problem.  For
the actual phase

```text
delta=P c_0=c_0+A^t(AA^t)^(-1)b,
```

the exact target is `dist(delta,ker_Z A)`, and Poisson summation must retain
the characters

```text
exp(2 pi i <xi,delta>)
```

instead of taking absolute dual theta mass.  Equivalently, the grade-one
coefficient of the augmented endpoint Jacobi theta series must carry enough
mass inside radius `exp(o(s^2))`.  This anchored theta/CVP estimate remains
open, but it has the correct endpoint phase and is not contradicted by the
minor-ratio theorem.

## 496. Triangular collars organize lifting but do not make it short

For a prefix combined attachment system

```text
K_(j+1)=[K_j 0; B_j C_j],
```

retaining an old solution reduces the new collar to

```text
C_j y_j=d_j-B_j w_j.
```

Thus exact extension is a column-lattice membership test.  A quantitative
extension additionally needs a short integral section on the actual residual
lattice.  If

```text
||R_j rho||<=kappa_j||rho||,
beta_j=||B_j||,  delta_j=||d_j||,
```

then one has the rigorous recurrence

```text
H_(j+1)<=max(H_j,kappa_j(delta_j+beta_j H_j)).
```

The cumulative logarithmic gain, not triangularity or Smith factors alone,
must be `o(N^u)`.

This extra hypothesis is necessary.  The bounded-entry, unit-Smith,
literal-prefix system

```text
x_0=1,       x_j-2x_(j-1)=1
```

has the unique solution `x_j=2^(j+1)-1`.  It embeds into a bounded
owner-three endpoint `D=3I`, where every mod-three collar condition holds but
the relative-DROC correction has the same exponential height.  Therefore
fixed global resolution, triangular Hasse structure, Smith stability and
mod-three Hensel solvability do not by themselves emit a uniform short
attachment.

For the repaired folded direct-B3 attachment, the actual label `(q,1,0)` and
returned conormal role give the all-window lower bound

```text
max |t_q| >= 36*3^q.
```

This excludes cutoff-independent correction height.  Its logarithmic cost
is only `q log 3+O(1)`, so it may still be subcritical when `q=o(N^u)`; it is
not by itself a fatal exponent obstruction.  The independent analytic rank
defect of the folded packet remains.

## 497. Mixed `D,D_3` smallness has one precise open tube window

Every mixed row has the same-object bidisc realization

```text
F_(x,y)(z,w)=P(x+z+w,y exp(z+3w)),
partial_z^a partial_w^b F(0,0)=D^aD_3^bP(x,y).
```

The existing Roy theorem controls only `w=0`.  It neither analytically nor
algebraically supplies the transverse packet.  For a transverse tube radius

```text
rho_N=exp(-N^(gamma+o(1))),
```

integer nonvanishing forces `gamma>=u-t0=3/20`, while the deepest transverse
Cauchy derivative requires `gamma<u-t1=3/4`.  Hence the exact elementary
viable window is

```text
3/20 <= gamma < 3/4.
```

No current theorem constructs such a tube.  Ordinary reselection can impose
only a transverse-depth exponent

```text
h < 1+t0+t1-2u = 1/10,
```

whereas the required Euler depth is `t1=3/5`.  The strict mismatch
`<1/10` versus `3/5` rules out ordinary independent constraint stacking,
not a new same-object tube theorem sharing analytic gain across levels.

The authoritative endpoint-height route is therefore:

```text
CDR for the real solution
 + endpoint-anchored phase-weighted theta/CVP for integral rounding,
```

while the authoritative mixed-row route is a same-object `D,D_3` tube in
`[3/20,3/4)`.  Both remain open.  Schanuel remains unproved.

## 498. Abstract primitive-grade transfer is false

Splitting the endpoint dual theta by the cyclic character gives exact phase
layers `W_a` and Fourier grades

```text
Phi_l=sum_a W_a exp(2 pi i l a/q).
```

Parseval does not transfer a large primitive grade to grade one.  This is
not repaired by positive definiteness, strict positivity, or the heat
semigroup.  On `L=Z` with `alpha(n)=2n/5`, Poisson summation gives strictly
positive lattice theta values satisfying

```text
log(Phi_1(1/s)/Phi_2(1/s))=-3pi s^2/25+O(1).
```

Hence a fixed phase order already permits a quadratic grade-one loss.  The
live endpoint theorem must prove a confluent norm--phase compatibility,
such as distinguished-phase energy control, a low-distortion unit action on
the metric character pair, or a direct grade-one mass/CVP bound.

Finite quadratic modules and Weil representations do not supply that step
formally.  They act on residue labels rather than exact integer grades;
orthogonal groups need not be transitive on primitive labels; a
Galois-similitude only identifies conjugate representations unless the
specific theta vector has a proved semilinear descent.  Even a residue-class
lower bound still requires a tail estimate to isolate exact grade one.

```text
PARSEVAL_PRIMITIVE_GRADE_TRANSFER                    FALSE
HEAT_KERNEL_PRIMITIVE_GRADE_TRANSFER_SUBEXP          FALSE
WEIL_ORTHOGONAL_PRIMITIVE_TRANSITIVITY               FALSE_IN_GENERAL
GALOIS_SIMILITUDE_ALONE_TRANSFERS_GRADE_ONE          FALSE
CONFLUENT_ENDPOINT_NORM_PHASE_COMPATIBILITY          OPEN
```

## 499. Endpoint height is an anchored Type-I Hermite--Pade theorem

For integer polynomials `P_j(z)=sum_(r<s)c_(j,r)z^r`, the literal endpoint
system is exactly

```text
exp(sz)+sum_(j<s)P_j(z)exp(jz)=O(z^floor(s^2/2)).
```

The coefficient of `exp(sz)` is fixed to one, and the polynomial coefficient
height is exactly the certificate height.  Thus endpoint theta/CVP and an
integral anchored growing-rank Type-I Hermite--Pade theorem are two exact
forms of the same missing inequality.

The Hermite--Thue/maximal-minor literature supplies large common factors for
homogeneous exponential Pade systems and motivates an anchored cofactor-ideal
theorem.  It does not control one specified affine fiber or prove the needed
`o(s^2)` height.  A homogeneous short vector with anchor zero or `d!=1`
cannot be divided to anchor one over `Z`.

An exact HNF/anchored-LLL scan gives literal grade-one certificates through
`s=12`, with heights

```text
1,1,4,13,638,2845,172930,5936162,520084918,
74184366507,24445566967483.
```

This is finite evidence for a global Newton--log staircase, not an
asymptotic theorem or a proof of minimality.

```text
ENDPOINT_SYSTEM_IFF_ANCHORED_TYPE_I_HERMITE_PADE     PROVED
HALFQUADRATIC_GRADE_ONE_CERTIFICATES_S2_TO_S12       VERIFIED
ANCHORED_HP_LOG_HEIGHT_LITTLE_O_S2                   OPEN
PARAMETERIZED_GLOBAL_NEWTON_LOG_STAIRCASE            OPEN
```

## 500. Generic several-complex-variable propagation is also closed

For the mixed-flow model, knowing only

```text
|F(z,0)|<=epsilon,       |F(z,w)|<=M
```

gives at best `|F(z,w)|<=epsilon+2M|w|`; the affine function in `w` makes
this order sharp.  With the active exponents, preserving Roy smallness by
this generic route requires `gamma>=u=27/20`, while mixed Cauchy requires
`gamma<3/4`.  The intervals are disjoint.  Three-lines, Cartan, generic SCV
unique continuation and pluripotential theory cannot infer the desired tube
from one hypersurface slice plus ambient height.

The surviving analytic target is narrower: an anisotropic restriction
inverse for the actual finite-dimensional bidegree box, using its integral
exponential-polynomial structure.  It must bound the transverse coefficient
operators at `(A,B)=(N^(6/5),N^(3/5))` below the active budget.  No such
theorem is currently supplied.

```text
GENERIC_SCV_SLICE_TO_ACTIVE_TUBE                      FALSE
SPECIAL_ANISOTROPIC_RESTRICTION_INVERSE               OPEN
SCHANUEL_PROVED                                       FALSE
```

## 525. Boundary-band grade is an integer-valued Hermite extrapolation problem

For the carrier `k+r<=s`, the integral Pascal change gives exponential
columns `z^r exp(jz)` with multiplicities

```text
m_0=s,                 m_j=s-j+1  (1<=j<s).          (525.1)
```

Dual-lattice reflexivity identifies endpoint grade one exactly with:

```text
deg P<N and P^(r)(j) in Z for j<s, r<m_j
                    ==> P(s) in Z.                   (525.2)
```

The same statement over every `Z_p` is equivalent. Thus the finite-place
question belongs to integer-valued Hermite interpolation, but ordinary
prefix p-ordering is not sufficient: it predicts grade `25` instead of `5`
for triangular `s=8` and grade `5` instead of `1` for width-one `s=9`.
The state must retain the full primitive Plucker/Fitting module.

```text
WIDTH_ONE_TO_HERMITE_EXTRAPOLATION                   EQUIVALENT
PRIME_LOCAL_REDUCTION                               EXACT
PREFIX_P_ORDERING_ENERGY_EQUALS_SMITH_GRADE          FALSE
```

## 526. The width-one all-s conjecture fails at s=13

Exact FLINT HNF gives

```text
g_13=49=7^2.                                         (526.1)
```

An explicit 84-coefficient dual polynomial modulo `7^10` satisfies every
allowed jet integrality condition but has endpoint value congruent to
`8/49 mod Z_7`. Hence (526.1) has a direct finite certificate. Adding the
complete next antidiagonal `k+r=14` restores grade one, while no single
column of that band does.

```text
WIDTH_ONE_ALL_S_GRADE_ONE                            FALSE
FIRST_NEW_COUNTEREXAMPLE                             s=13
LOCAL_OBSTRUCTION                                    7^2
FULL_NEXT_BAND_REPAIRS_s13                           TRUE
SINGLE_NEXT_BAND_COLUMN_REPAIRS_s13                  FALSE
```

## 527. Every sublinear total-degree bandwidth has quadratic height

For general bandwidth `w`, the exponential-node capacities are

```text
m_j=min(s,s+w-j).                                    (527.1)
```

Choose a degree-`N-1` polynomial whose root multiplicity equals `m_j` at
every node `j>w`, and put its remaining roots among `j<=w`. It annihilates
all late samples. If `w=o(s)`, a uniform endpoint-to-early-node potential
calculation gives

```text
log |P(s)/P^(r)(j)| >= (1/2-o(1))s^2.                (527.2)
```

Applying the exact dual contact identity proves, even over `Q`,

```text
log H >= (1/2-o(1))s^2.                              (527.3)
```

The prefix version remains positive for `w~alpha s` whenever

```text
alpha < alpha_0=0.181675018786785... .               (527.4)
```

Consequently any total-degree band capable of `o(s^2)` height must have
`liminf w/s>=alpha_0`. This is necessary, not sufficient.

```text
FIXED_OR_SUBLINEAR_BANDWIDTH_o_S2_HEIGHT             IMPOSSIBLE
PROVED_LINEAR_WIDTH_LOWER_FRACTION                   0.181675018786785...
LINEAR_WIDTH_SUFFICIENCY                             OPEN
```

## 528. Intermediate linear-sector candidate (superseded by Section 529)

Sections 526--527 supersede the width-one compressed candidate. The next
admissible total-degree carrier must have `w~alpha s` with
`alpha>=alpha_0`, together with full cross-row saturation. Its continuous
dual is a constrained weighted-potential obstacle problem:

```text
0<=nu(x)<=min(1,1+alpha-x),     integral nu=1/2,
U_nu(beta)=integral nu(x) log((1-x)/|beta-x|) dx.     (528.1)
```

A positive potential on every unsaturated node proves another quadratic
lower bound. A viable construction must first reach a sector where this
dual obstruction vanishes, then still prove prime-local grade one and an
Archimedean short lift. Non-total-degree carriers remain possible.

```text
TRIANGLE_PLUS_ONE_BAND_PRIMARY_CANDIDATE             WITHDRAWN
LINEAR_SECTOR_WEIGHTED_CAPACITY                      SUPERSEDED_BY_FULL_SQUARE_OBSTRUCTION
NON_TOTAL_DEGREE_PRIME_ADAPTIVE_CARRIER              OPEN_ALTERNATIVE
ENDPOINT_ANCHORED_TYPE_I_HP_LITTLE_O_S2              OPEN
SCHANUEL_PROVED                                      FALSE
```

## 529. The full square itself has a strict quadratic monic-height obstruction

For every normalized full-square relation

```text
exp(sz)+sum_(0<=j,r<s)c_(j,r)z^r exp(jz)=O(z^N),
N=floor(s^2/2),                                      (529.1)
```

the exact dual identity is

```text
P(s)+sum_(j,r)c_(j,r)P^(r)(j)=0       (deg P<N).     (529.2)
```

Use the already certified root density equal to `1` on the two boundary
tenths and `3/8` in the middle. Its endpoint potential exceeds every middle
potential by more than `0.1094`. Discretize it with bounded discrepancy,
fully saturate every boundary node, and put the parity-dependent degree
defect at one middle node. The resulting polynomial has degree `N-1`; all
boundary jets vanish, and every surviving middle jet satisfies

```text
|P^(r)(j)/P(s)|<=exp(-0.1s^2+O(s log s)).            (529.3)
```

Equation (529.2) and the triangle inequality prove, over `R` already,

```text
log max(1,|c_(j,r)|)>=0.1s^2-O(s log s).             (529.4)
```

The integral Pascal transform costs only `O(s)`, so (529.4) also holds for
the monic formal-group polynomial. Thus `log H=o(s^2)` is impossible in the
entire `s by s` square. Smith saturation, wider bands, or better LLL cannot
repair a real dual-capacity obstruction.

This does not decide Schanuel. It invalidates the current auxiliary-function
architecture. A successor must change the macroscopic degree/contact
profile, use coupled marked anchors with a matrix-valued signed phase, or
use a nonlinear determinant/exterior-power auxiliary object.

```text
FULL_SQUARE_MONIC_HEIGHT_LOWER_BOUND                 0.1s^2-O(s log s)
FULL_SQUARE_LOG_HEIGHT_LITTLE_O_S2                   IMPOSSIBLE
CURRENT_ANCHORED_HP_ARCHITECTURE                     REJECTED
NEXT_GATE                                            REDESIGN_AUXILIARY_PARAMETER_GEOMETRY
SCHANUEL_PROVED                                      FALSE
```

## 530. Fixed-density scalar rectangles also have extensive height

The obstruction is not caused by the square aspect ratio. For an `m` by
`d` scalar Hermite--Pade rectangle, anchor `m`, and contact order
`N=floor(c m d)` with fixed `0<c<1` and `log d=o(m)`, the general-mass capped
equilibrium profile gives

```text
G(c)=c atanh(c)+(1/2)log(1-c^2)>0,
log H >= (G(c)-o(1)) m d.
```

A different ordinary rectangular aspect ratio therefore cannot repair the
old scalar carrier. The surviving designs are sharply limited: either let
the contact fraction tend to zero and recover strength through a genuine
multilevel composition, or replace the scalar endpoint pairing by a signed
matrix/determinant/exterior-power pairing.

Full proof and checker:

```text
T4-H3-SCALAR-RECTANGULAR-CAPACITY-NOGO.md
computations/check_t4_h3_scalar_rectangular_capacity_nogo.py

SCALAR_RECTANGLE_FIXED_CONTACT_FRACTION_HEIGHT       EXTENSIVE
ASPECT_RATIO_ONLY_REPAIR                             IMPOSSIBLE
LOW_CONTACT_MULTILEVEL_REDESIGN                      ACTIVE
SIGNED_MATRIX_OR_DETERMINANT_REDESIGN                ACTIVE
```

## 531. Additive low-contact layers cannot evade the capacity rate

The exact scalar rate satisfies `G(c)>=c^2/2`. Hence layers of dimensions
`D_l` and contacts `N_l`, under any ledger which adds their scalar capacity
costs, obey

```text
sum_l D_l G(N_l/D_l)
 >= (sum_l N_l)^2/(2 sum_l D_l).
```

Splitting fixed-density contact into many low-density layers therefore gives
no asymptotic gain when contact, dimension, and costs are all additive.
The stronger final-object theorem removes the additivity assumption whenever
the output is flattened to one scalar rectangle: same-carrier increments
have final cost `G(sum_l c_l)`, with recombination penalty at least
`sum_(l<k)c_l c_k`; direct sums lose macroscopic contact, and natural nested
substitutions multiply their contact efficiencies. Thus no flattened scalar
multilevel construction can have both `liminf N/Q>0` and `log H=o(Q)`.

```text
T4-H3-LOW-CONTACT-MULTILEVEL-CAPACITY-LEDGER.md
computations/check_t4_h3_low_contact_multilevel_capacity_ledger.py
T4-H3-LOW-CONTACT-MULTILEVEL-SCALAR-NOGO.md
computations/check_t4_h3_low_contact_multilevel_scalar.py

ADDITIVE_LOW_CONTACT_SPLITTING                      NO_GAIN
FLATTENED_SCALAR_MULTILEVEL_MACROCONTACT             IMPOSSIBLE
CROSS_OBJECT_SUBMACROCONTACT_ZERO_ESTIMATE           OPEN_PRIMARY_GATE
```

## 532. The minimal two-anchor exterior power preserves the scalar barrier

For the simultaneous anchors `e^(sz), z e^(sz)`, choose the legal dual pair
`P,xP`. Its confluent anchor determinant is exactly `P(s)^2`. Hermite's
product rule bounds every sampled `2 by 2` minor by a polynomial factor
times the square of the scalar jet ratio. Cauchy--Binet forces a coefficient
minor of inverse size; taking its square root to recover entry height returns
the original scalar capacity exponent.

Using the full-square root witness with degree lowered to `N-2` gives

```text
log H >= 0.1s^2-O(s log s)
```

also for this two-anchor matrix relation. A nearly singular anchor wedge
does not help: its apparent determinant cancellation is repaid by the small
singular value of the anchor matrix. Higher-rank vector equilibrium remains
open only when its components have genuinely different densities or phases.

```text
T4-H3-TWO-ANCHOR-EXTERIOR-CAPACITY-NOGO.md
computations/check_t4_h3_two_anchor_exterior_capacity.py

COMMON_SCALAR_POTENTIAL_IN_2X2_EXTERIOR_POWER       NO_GAIN
GENUINELY_DIFFERENT_VECTOR_EQUILIBRIUM               OPEN
```

## 533. Prime-power spines repair finite grade but not real height

The p-typical support consisting of the triangular base plus full derivative
spines at distances `1,p,p^2,...` has endpoint grade one for `s=3,...,13`.
At `s=13`, the channels `(6,8)` and `(12,2)` give a minimal two-column repair
of the old grade-49 class. This is concrete evidence that prime-power spines
are useful finite-place saturation coordinates.

They are not a surviving Archimedean carrier. Although tall spines escape
the earlier sublinear total-degree-band theorem, the support remains a
subset of the full `s by s` square. The full-square dual witness is small on
every jet in that square, so it proves for the spine subset as well

```text
log H >= 0.1s^2-O(s log s).
```

The all-`s` grade theorem remains potentially reusable in a future
non-scalar or low-contact construction, but the old half-contact height
target is closed negatively.

```text
T4-H3-PRIME-POWER-SPINE-CARRIER-AUDIT.md
computations/check_t4_h3_prime_power_spine_carrier.py

PRIME_POWER_SPINE_GRADE_S3_TO_S13                   ONE
PRIME_POWER_SPINE_ALL_S_GRADE                       OPEN_FINITE_PLACE
PRIME_POWER_SPINE_HALF_CONTACT_SUBQUADRATIC_HEIGHT  IMPOSSIBLE
```

## 534. General exterior powers retain the average scalar capacity gap

For `k` legal dual polynomials with componentwise jet ratios
`epsilon_i=exp(-g_iQ+o(Q))`, let their normalized anchor wedge have size
`delta=exp(-kappa Q+o(Q))`. Exact Cauchy--Binet plus Hadamard gives

```text
log H/Q >= (sum_i g_i-kappa)/k-o(1).
```

Thus a well-conditioned exterior power merely averages the scalar gaps. If
all components have the same gap, increasing exterior rank gives no gain.
Making the anchor wedge exponentially singular pays the apparent
cancellation through `kappa` or, equivalently, through `A^(-1)`.

```text
T4-H3-K-ANCHOR-WEDGE-CONDITIONING-CRITERION.md
computations/check_t4_h3_k_anchor_wedge_conditioning.py

WELL_CONDITIONED_EXTERIOR_POWER_OF_SCALAR_DUALS     NO_GAIN
COUPLED_VECTOR_MINOR_BEYOND_COMPONENTWISE_BOUNDS     OPEN_PRIMARY_GATE
```

## 535. Distinct densities do not rescue the minimal rank-two carrier

For two root densities with potentials `V_1,V_2`, the leading two-anchor
determinant rate is the tropical assignment maximum

```text
max(V_1(a_0)+V_2(a_1), V_1(a_1)+V_2(a_0))-kappa_A,
```

minus the analogous sampled assignment maximum. The conditioning loss
`kappa_A` records exponential anchor cancellation. There is no automatic
Nikishin term `-I(nu_1,nu_2)`: at polynomial level that term is a cross-root
resultant, absent from the minimal evaluation determinant.

More decisively, exterior dual capacity is a supremum over all legal dual
pairs. The common-density pair `P,xP` remains legal even while one searches
among different densities, so its positive full-square rate still forces
`log H>=0.1s^2-O(s log s)`. A zero-rate distinct-density pair is only a weak
lower-bound certificate; it cannot prove existence of a small primal matrix.

```text
T4-H3-TWO-COMPONENT-VECTOR-EQUILIBRIUM-NOGO.md
computations/check_t4_h3_two_component_vector_equilibrium.py

MINIMAL_RANK2_DISTINCT_DENSITY_CARRIER               RULED_OUT
RESULTANT_BEARING_HIGHER_BIORTHOGONAL_IDENTITY        OPEN
```

## 536. Cross-object submacroscopic contacts have a Wronskian resource window

**Status correction (Section 541).** The numerical height/contact window and
the independent integer family below are valid, but they do not furnish a
transverse zero-estimate input: common contact at one point is a common local
factor. The scalar cross-object Wronskian architecture is therefore closed
negatively unless the contacts are redesigned in distinct points or
directions.

Let independent scalar objects have dimensions `Q_l`, contacts `N_l`, and
`max N_l/Q_l -> 0`. Their Wronskian satisfies

```text
ord_0 W >= sum_l N_l-binomial(L,2),
h(W) <= sum_l h_l+binomial(L,2)log Lambda+log L!.
```

Capacity and Hadamard do not forbid `h(W)=o(sum N_l)`. For example,
`L=t`, `Q_l=t^4`, `N_l=t^3` gives total contact `t^4`, scalar capacity cost
`Theta(t^3)`, and polynomial-derivative Wronskian tax `O(t^2 log t)`.

The previously conditional construction now exists. The integer confluent
jet matrix has full row rank, its kernel lattice is saturated, and the
kernel covolume formula plus Minkowski's second theorem gives `L=t`
independent primitive integer objects with

```text
log H_l=O((N_l^2/Q_l)log N_l+log Q_l)
       =O(t^2 log t)=o(N_l).
```

Thus the total input height is `O(t^3 log t)=o(t^4)`. This proves the
resource window, although it does not give preassigned unit anchors, a
unimodular marked minor, or the sharper pure `O(N_l^2/Q_l)` estimate.

The remaining obstruction is the zero estimate. Ordinary scalar estimates
charge total dimension `t^5` or the larger expanded determinant support. A
universal rank-only zero estimate is false by the exact Wronskian of shifted
monomials. The target must therefore be a new determinant-native arithmetic
estimate with additional structural charge `o(sum N_l)` and a hypothesis
that excludes common-factor or proper-subgroup degeneracies.

```text
T4-H3-CROSS-OBJECT-SUBMACROSCOPIC-DETERMINANT-AUDIT.md
computations/check_t4_h3_cross_object_submacroscopic_determinant.py

CROSS_OBJECT_HEIGHT_MULTIPLICITY_WINDOW              CONSTRUCTIVELY_NONEMPTY
CAPACITY_MATCHED_INTEGRAL_INDEPENDENT_FAMILY          PROVED_AT_o_N_PRECISION
PREASSIGNED_UNIT_ANCHORS                              OPEN
DETERMINANT_NATIVE_ARITHMETIC_ZERO_ESTIMATE           OPEN_PRIMARY_GATE
```

## 537. Classical Nikishin and Angelesco theory does not literally fit the jet module

There is an exact incomplete type-I rewriting:

```text
F_j(z)=e^(jz),
multi-index=(s,...,s,2),
A_s^(0)=1, A_s^(1)=z,
sum_j A_j^(a)F_j=O(z^N), N=floor(s^2/2).
```

The marked anchor matrix in the `(1,z)` basis is exactly the identity. The
earliest classical failure is algebraic: a normal type-I problem for this
multi-index asks for contact `s^2+1` and has one solution line, while the
current incomplete problem has two marked affine fibers of dimension about
`s^2/2`.

The Borel transform makes the analytic failure explicit:

```text
B(z^r e^(jz))=r!/(w-j)^(r+1).
```

These higher poles are Cauchy transforms of derivative distributions, not
positive measures. The type-II common denominator is fixed, and there is no
moving cut or zero divisor for the classical Nikishin/Angelesco equilibrium.
Any usable successor must be a new confluent, nonpositive, incomplete-contact
Riemann--Hilbert or determinant-zero-estimate theory.

```text
T4-H3-NIKISHIN-ANGELESCO-TWO-ANCHOR-INTERFACE-AUDIT.md
computations/check_t4_h3_nikishin_angelesco_two_anchor_interface.py

INCOMPLETE_TYPE_I_LITERAL_MAP                       EXACT
CLASSICAL_NIKISHIN_ANGELESCO_DIRECT_TRANSFER         FALSE
CONFLUENT_NONPOSITIVE_INCOMPLETE_HP_THEORY            OPEN
```

## 538. The independent low-contact integer family is unconditional

For `m=d=t^2`, let `A` be the first `N=t^3` rows of the confluent jet
matrix of the `Q=t^4` functions `z^r exp(jz)`. The full confluent
Wronskian implies `rank(A)=N`, so

```text
Lambda=ker(A:Z^Q -> Z^N),   rank Lambda=R=Q-N
```

is saturated. With `Delta_N(A)` the maximal-minor gcd,

```text
det Lambda=sqrt(det(AA^T))/Delta_N(A)<=sqrt(det(AA^T)).
```

Hadamard and Minkowski's second theorem then bound the `L=t`-th successive
minimum and produce `t` independent primitive kernel vectors satisfying

```text
log H=O(t^2 log t)=o(t^3)=o(N).
```

Coefficient independence is analytic independence because the exponential-
polynomial basis is independent. Also `D(z^r exp(jz))` stays in the same
rectangle, with operator norm polynomial in `t`; hence the Wronskian
derivative tax remains `O(t^2 log t)`. The construction supplies exactly
the previously conditional height resource, but only existential marked
coordinates. Individual primitivity does not imply a prescribed coefficient
`+/-1`. However, saturating the rational span and rebasing by successive
minima does produce a primitive rank-`L` row sublattice at the same height
scale; Section 542 records this upgrade.

```text
T4-H3-INDEPENDENT-LOW-CONTACT-INTEGER-FAMILY.md
computations/check_t4_h3_independent_low_contact_integer_family.py

LOW_CONTACT_INDEPENDENT_INTEGER_FAMILY               PROVED
TOTAL_WRONSKIAN_INPUT_HEIGHT_o_TOTAL_CONTACT          PROVED
SHARP_PURE_CAPACITY_HEIGHT                            OPEN
UNIMODULAR_ANCHORED_FAMILY                            OPEN
```

## 539. Finite arithmetic points and classical degree charges do not close the window

For `f_j=z^(T+a_j)`, the exact Wronskian is

```text
W_T=V(a) z^(sum_j(T+a_j)-binomial(L,2)).
```

At every nonzero algebraic point `alpha`, its anchor-normalized phase is

```text
W_T(alpha)/product_j f_j(alpha)=V(a)alpha^(-binomial(L,2)),
```

which is independent of the common shift `T`. Raw `p`-adic gain is paid
exactly by anchor/Archimedean height; after normalization, both gain and cost
lose `T`. Any finite collection of arithmetic points has the same defect.
Thus product formula alone cannot be the missing zero estimate.

Nor do the standard multiplicity theorems have the required scale. If the
rows have declared bidegrees `(A_j,B_j)=(t^2,t^2)`, then the determinant has
declared sums `A_sum=B_sum=t^3`, while

```text
ord_0 W >= t^4-O(t^2),
Philippon/Wustholz Hilbert charge
  (A_sum+1)(B_sum+1)=t^6+2t^3+1.
```

Even maximal determinant cancellation cannot turn a conventional faithful
bidegree/Hilbert charge into `o(t^4)`: a nonzero exponential polynomial of
actual bidegree `(A_eff,B_eff)` and vanishing order `M` satisfies
`(A_eff+1)(B_eff+1)>=M+1` by the confluent Vandermonde bound.
Proper-subgroup alternatives and the D-property are
necessary to classify exceptional common-composition branches, but they do
not by themselves reduce this dimension charge. In particular, the common
exponent orbit lies in a diagonal copy of `G_a x G_m`; restricting to it
adds degrees and restores the supercritical Hilbert ledger.

```text
T4-H3-MULTIPOINT-PRODUCT-FORMULA-WRONSKIAN-NOGO.md
computations/check_t4_h3_multipoint_product_formula_wronskian.py
T4-H3-PMW-NESTERENKO-WRONSKIAN-MULTIPLICITY-AUDIT.md
computations/check_t4_h3_pmw_nesterenko_wronskian.py

PRODUCT_FORMULA_ONLY_ZERO_ESTIMATE                   RULED_OUT
CLASSICAL_HILBERT_CHARGE_o_TOTAL_CONTACT              IMPOSSIBLE
SUBGROUP_EXCLUSION_ALONE_CLOSES_LEDGER                FALSE
REQUIRED_NEW_OBJECT                                  ANCHORED_NONDEGREE_ARITHMETIC_INVARIANT
SCHANUEL_PROVED                                      FALSE
```

## 540. The remaining invariant must be Khovanskii-relative

The low-contact family and its high-order nonzero Wronskian exist
unconditionally for every large parameter. Therefore no theorem using only
their coefficient height, contact order and nonvanishing can imply
transcendence. A coefficient-lattice, Plucker, resultant or differential
invariant is relevant only if it also consumes the nonsingular Khovanskii
certificate attached to an essential Schanuel counterexample.

For a fixed certificate

```text
K_i(x,exp(x))=0,
det(delta_j K_i)(xi,exp(xi))!=0,
```

the needed object is a certificate-relative exterior value whose selected
analytic branch is nonzero, whose Archimedean norm inherits the `t^4`
contact gain, and whose integral/adelic model has only `o(t^4)` growing
charge. The inverse Jacobian gives local analytic separation but no ordinary
number-field product formula, because `xi` is exponentially algebraic rather
than algebraic.

Also, origin contact is not automatically smallness at `xi` or on the Roy
grid. The new primitive exterior line still needs a same-object integral
transport to the actual Roy-small packet. Matching only the asymptotic
height/contact ledger is not a valid attachment.

The mandatory first pressure test is `(log 2,log 3)`: eliminating only the
algebraic multiplicative coordinates `2,3` discards the additive logarithms
and cannot prove their algebraic independence. The new invariant must retain
both sides of the exponential graph.

```text
T4-H3-KHOVANSKII-ATTACHMENT-TYPE-AUDIT.md

STANDALONE_LOW_CONTACT_WRONSKIAN_CONTRADICTION        FALSE
KHOVANSKII_RELATIVE_EXTERIOR_ATTACHMENT              OPEN_PRIMARY_GATE
SAME_OBJECT_ORIGIN_TO_ROY_TRANSPORT                   OPEN_PRIMARY_GATE
LOCAL_INVERSE_JACOBIAN_ALONE_GIVES_ARITHMETIC_BOUND  FALSE
LOG2_LOG3_TYPED_PRESSURE_TEST                         MANDATORY
SCHANUEL_PROVED                                      FALSE
```

## 541. Common-point Wronskian contact is longitudinal, not transverse

If `f_j=g u_j`, the exact Leibniz factorization of the derivative matrix
gives

```text
W(f_1,...,f_L)=g^L W(u_1,...,u_L).
```

Every member of the constructed family has `ord_0 f_j>=N`, so all rows share
the local factor `g=z^N`. The apparent addition of contacts in the
Wronskian is therefore dominated by the divisor `z^(LN)`. A primitive
subresultant, transverse Wronskian, or common-factor quotient necessarily
erases this term; retaining it charges the divisor/order and restores the
full multiplicity cost.

This is not just a monomial pathology. The legal family

```text
f_j=z^(t^3) exp(jz),  0<=j<t,
Q=t(t^3+1)=t^4+t
```

has unit coefficient height, distinct frequencies and raw Wronskian order
`t^4`, while its primitive transverse Wronskian has order zero and
coefficient height `O(t^2 log t)`. Differential annihilators show the same
dichotomy: primitive factors forget `t^3`, while raw operator orders grow by
`t^3+1`.

Arithmetic intersection, Chow/Fitting heights, Dyson indices and weighted
zero estimates do not repair this. A genuine algebraic test curve of
bidegree `(u,v)` would cost `Av+Bu`, but an algebraic surrogate following the
exponential graph to order `M` must satisfy `(u+1)(v+1)>=M+1`. In the current
`A=B=t^3`, `M~t^4` window, even the optimally balanced mixed charge is
`t^(5+o(1))`. Dyson--Roth requires a full partial-derivative simplex, whereas
the construction has only one directional jet.

The surviving redesign must make multiplicity genuinely transverse: use
distinct arithmetic points, independent tangent directions on a
multivariable exponential graph, or a same-source syzygy whose removed
divisor has an additive certified cost. It cannot be another invariant of
the same common-point scalar Wronskian.

```text
T4-H3-DIFFERENTIAL-SUBRESULTANT-TRANSVERSE-DEFECT-NOGO.md
computations/check_t4_h3_differential_subresultant_transverse_defect.py
T4-H4-ARITHMETIC-INTERSECTION-DYSON-WEIGHTED-ZERO-AUDIT.md
computations/check_t4_h4_arithmetic_dyson_weighted_audit.py

COMMON_POINT_CROSS_OBJECT_WRONSKIAN_ROUTE            CLOSED_NEGATIVE
PRIMITIVE_TRANSVERSE_INVARIANT_RETAINS_TOTAL_CONTACT FALSE
ARITHMETIC_INTERSECTION_MIXED_CHARGE_o_M             FALSE_IN_WINDOW
NEXT_ARCHITECTURE                                    MULTIPOINT_OR_MULTIDIRECTION_TRANSVERSE_CONTACT
SCHANUEL_PROVED                                      FALSE
```

## 542. Short Pluecker primitivity survives saturation

Let `x_1,...,x_L` be the short independent kernel vectors, put

```text
V=span_Q(x_1,...,x_L),   S=V intersect Z^Q.
```

Because the ambient jet kernel is rational, `S` remains inside it; by
definition `S` is saturated in `Z^Q`. Its `L`-th successive minimum is no
larger than the maximum norm of the original vectors. The standard lattice-
basis lemma gives a basis `b_i` of `S` with

```text
||b_i||_2 <= max(1,i/2) lambda_i(S).
```

Hence in the `t` window the rebased family still has
`log H=O(t^2 log t)`. Smith normal form now gives

```text
gcd_(|J|=L) det(X_J)=1.
```

This is an adelic Pluecker anchor: for every prime some maximal minor is a
unit. It is strictly weaker than one fixed minor being `+/-1`; the minors
`5,-3,2` give a saturated example with no unit coordinate. The theorem is
useful for future multipoint/multidirection constructions, but it does not
remove the common local factor in Section 541.

```text
T4-H3-ANCHORED-PLUCKER-NONDEGREE-INVARIANT.md
computations/check_t4_h3_anchored_plucker_nondegree.py

SHORT_PRIMITIVE_RANK_L_KERNEL_FRAME                  PROVED
PLUCKER_CONTENT_ONE                                  PROVED
ONE_PREASSIGNED_UNIT_MINOR                           NOT_PROVED
COMMON_FACTOR_WRONSKIAN_REPAIR                       FALSE
```

## 543. Distinct centers remove the common factor but force critical height

At a nonzero algebraic center `a`, Lindemann--Weierstrass separates the
frequencies in

```text
F(z)=sum_j P_j(z)exp(jz).
```

Order `N` at `a` forces `mu_a^N` to divide every `P_j`; cross-frequency
integer cancellation is impossible. At a logarithmic center
`alpha=log(beta)`, expansion in powers of the transcendental `alpha` gives
the dual statement: every spectral block `S_r(y)` is divisible by
`mu_beta(y)^N`. In particular, at `log 2`,

```text
log H(S_r)>=N log 2-O(log m).
```

Distinct integer centers do give a genuine coprime construction:

```text
f_l=(z-a_l)^N exp(qz),
exp(-Lqz)W(f_1,...,f_L)
 = +/- product_(i<L)(N)_i V(a) product_l(z-a_l)^(N-L+1).
```

Thus contact accumulates to `L(N-L+1)` without a common local divisor. But
for `a_l=l`, `L=t`, `N=t^3`, the input and determinant height are at least
`N log(L!)=Theta(t^4 log t)`, exceeding the `t^4` contact. Ordinary distinct
centers trade the common-factor obstruction for a center-height obstruction.

```text
T4-H3-DISTINCT-CENTER-MULTIPOINT-CONTACT-AUDIT.md
computations/check_t4_h3_distinct_center_multipoint_contact.py

DISTINCT_CENTER_CONTACT_ADDITIVE                     PROVED
CROSS_FREQUENCY_CHEAP_CANCELLATION_AT_NONZERO_CENTER IMPOSSIBLE
LOG2_CENTER_HEIGHT_o_N                               FALSE
TARGET_MULTIPOINT_HEIGHT_o_CONTACT                   FALSE
```

## 544. Different tangent directions compress to, but not below, jet length

Directional contacts can avoid an ambient common polynomial factor, but
they do not automatically become a large local intersection. The minimal
example

```text
f=x^N+y,   g=x-y^N
```

has order `N` along the two coordinate axes respectively, while its Jacobian
at zero has determinant `-1`, so the local intersection multiplicity is one.

If the contacts are genuinely assembled into the union of `L` length-`N`
curvilinear jets in two variables, its exact scheme length is

```text
sum_(d<N) min(L,d+1)=LN-binomial(L,2)   (L<=N).
```

For fixed dimension `n`, the generic formula is

```text
C_n(L,N)=sum_(d<N) min(L,binomial(n+d-1,n-1)).
```

Below saturation this is `LN` minus a lower-order overlap; above saturation
extra directions are redundant. Hence multidirection geometry can compress
the declared ambient Hilbert box to the correct jet scheme, but that scheme
still has length `Theta(M)`. It cannot supply an `o(M)` charge.

```text
T4-H5-MULTIDIRECTION-TRANSVERSE-CONTACT-AUDIT.md
computations/check_t4_h5_multidirection_transverse_contact.py

MULTIDIRECTION_AMBIENT_COMPRESSION                   PROVED
DIRECTIONAL_CONTACTS_AUTOMATICALLY_INTERSECT         FALSE
UNION_JET_SCHEME_LENGTH_o_TOTAL_CONTACT              FALSE
NEXT_LIVE_BRANCH                                     SAME_SOURCE_ADDITIVE_PRIMITIVE_CERTIFICATE
SCHANUEL_PROVED                                      FALSE
```

## 545. Fixed-node additivity fails generally, but the active anisotropic window remains open

For every `A` there is a bidegree `(A,A)` affine pencil whose first
`K=A+1` genuine consecutive `D=partial_Z+W partial_W` jets at one nonzero
node have polynomial gcd one, while their primitive adjacent Pluecker
certificate has height slope `A` times the input slope.  This refutes a
universal fixed-node additive theorem.

The exact realization of an arbitrary jet tuple uses `B>=K-1`.  It does
not cover the active Roy regime

```text
A=N^1.2,  B=N^0.5,  K=N^1.25,
```

where `B<<K`.  In particular, the explicit `B=A,K=A+1` pencil does not by
itself prove an `AB/K` lower bound after all additional active jets are
adjoined.

Two exact pencils show that high-jet redundancy is not an automatic rescue.
For `(A,B,K)=(2,1,4)` and `(3,1,5)`, all jets are included and `K>A+B`,
yet the primitive certificate slopes are respectively `1` and `2`. Their
common maximal-minor factors are exactly `T(T-1)` and `T(T-1)(T-2)`, while
the deleted-row minors have no polynomial common factor. This is finite
evidence for a contact-fiber defect law, not an all-parameter
`Omega((AB/K)log H)` lower bound.

```text
UNIVERSAL_FIXED_NODE_ADDITIVE_CERTIFICATE_BOUND       FALSE
GENUINE_D_JET_COUNTEREXAMPLE                          PROVED_FOR_B_GE_K_MINUS_1
K_GREATER_THAN_A_PLUS_B_DEFECT_EXAMPLES               VERIFIED_FINITE
ACTIVE_B_MUCH_LESS_THAN_K_WINDOW                      OPEN
GROWING_ORBIT_CURVE_CONDITIONED_WINDOW                OPEN
SCHANUEL_PROVED                                       FALSE
```

## 546. The Roy grid is one confluent flow, and literature leaves a Krylov pivot gap

At `x=log 2`, put `f(t)=P(y+t,3 exp(t))`.  The invariant-flow identity is

```text
(D^kP)(mx+y,3*2^m)=f^(k)(mx).                         (546.1)
```

Thus `(m,k)` is a Hermite sampling scheme for one exponential polynomial,
not two independent transverse directions.  The coefficient basis is
`t^i exp(jt)`; the square rectangle `0<=m<=B,0<=k<=A` is qualitatively
invertible by the extended-Chebyshev zero bound, but has rank
`(A+1)(B+1)=N^1.7`.  Raw Hadamard--Cramer estimates are supercritical, and
the determinant does not split into independent `m` and `k` Vandermondes.

The audited general arithmetic Nullstellensatz gives exponent `2.45`,
effective differential Nullstellensatz controls order rather than integer
height, and differential Chow/resultant and Ruppert--Gao methods do not
control the primitive Smith--Pluecker quotient.  Constant-coefficient
spectral descent lowers only `K/(B+1)=N^0.75=o(A)` levels.  Conversely,
same-source examples show that a universal `A log H` lower bound is false.

The remaining theorem is an arithmetic pivot-product bound for the
primitive confluent Krylov matrix, globally refined by a relation-curve
mapping cone whose content gain genuinely disappears when `G` is removed.

```text
ROY_GRID_TWO_INDEPENDENT_DIRECTIONS                   FALSE_AT_TARGET
ONE_FLOW_CONFLUENT_HERMITE_REDUCTION                  PROVED
EXISTING_GENERAL_HEIGHT_THEOREM_CLOSES_TARGET         FALSE
GENERAL_DEGREE_TIMES_HEIGHT_LOWER_BOUND               FALSE_FOR_SAME_SOURCE
PRIMITIVE_KRYLOV_PIVOT_PRODUCT_BOUND                  OPEN
SCHANUEL_PROVED                                       FALSE
```

## 547. Two fixed nodes plus an ordinary G-mapping cone retain the residual-degree cost

Let `H_2,H_3` be the fixed-node derivative gcds.  Prescribing divisors
`J_c|H_c` imposes at most `K(deg J_2+deg J_3)` linear conditions on the
`(A+1)(B+1)` coefficients of the same `P`.  Hence, below this capacity, one
common source can carry two arbitrary independent residual divisors of
degrees `Theta(AB/K)`; same-source origin does not couple their roots.

The minimal scalar retaining a hypothetical relation curve is

```text
E_G=Res_U(H_2(U),Res_V(G(U,V),H_3(V))).               (547.1)
```

Its multidegrees are `g_U deg H_3` in `H_2` and `g_V deg H_2` in `H_3`.
For every actual primitive irreducible `G`, a squarefree primitive family
forces `log|E_G|=g_U deg(H_3) log M+O_G(deg H_2+deg H_3)`.  Thus radical
reduction and primitive saturation do not remove the residual-degree
multiplier; an ordinary Koszul or mapping-cone presentation has the same
intersection number.

This is a formal-structure no-go, not a no-go for all curve-conditioned
methods.  The surviving order of operations is rigid: use the numerical
smallness of the complete one-flow Roy grid first, and only then seek a
primitive Smith--Pluecker compression inside `Z[U,V]/(G)`.  Separating the
two node gcds before inserting `G` is supercritical.

```text
SAME_P_TWO_ARBITRARY_RESIDUAL_DIVISORS_BELOW_CAPACITY PROVED
ORDINARY_G_JOINT_RESULTANT_REMOVES_AB_OVER_K_COST     FALSE
PRIMITIVE_OR_RADICAL_SATURATION_REMOVES_MULTIDEGREE   FALSE
FORMAL_TWO_NODE_SECOND_GATE                           CLOSED_NEGATIVE
FULL_GRID_CURVE_QUOTIENT_PRIMITIVE_COMPRESSION        OPEN
SCHANUEL_PROVED                                       FALSE
```

## 548. Fraction-free and Popov tools save degree bookkeeping, not Archimedean pivot height

Bareiss elimination expresses intermediate entries as minors and avoids
repeated denominator growth. Smith form charges the product of finite-place
invariant factors once through the determinantal divisor. Minimal
approximant/Popov bases charge the pivot-degree sum once, and low
displacement rank lowers operation count. None bounds primitive integral
coefficient height additively: Hadamard still gives
`rho(h_entry+O(log rho))`. A displacement-rank-one Vandermonde with
`x_i=iM` already has determinant divisible by `M^(n(n-1)/2)`.

The exact spectral lowering operator `C_B(D)` gives a rigorous hybrid
partial bound. It lowers the additive degree by at most
`K/(B+1)=N^0.75`; after gcd removal, the one-variable arithmetic
Nullstellensatz still gives exponent `2.45`, saving only a lower-order
`N^2.0` term.

```text
FRACTION_FREE_REMOVES_REPEATED_DENOMINATOR_GROWTH     TRUE
POPOV_SMITH_GIVES_ADDITIVE_ARCHIMEDEAN_HEIGHT         FALSE
LOW_DISPLACEMENT_RANK_IMPLIES_SMALL_DETERMINANT       FALSE
SPECTRAL_DESCENT_PLUS_KPS_EXPONENT                    2.45
COMMON_SMITH_CONTENT_CANCELLATION_THEOREM             OPEN
SCHANUEL_PROVED                                       FALSE
```

## 549. The unsplit curve quotient changes finite content but not the tested height slope

Using the correct source derivation `D=partial_Z+W partial_W` before
specialization, exact scans for `G=V^2-U-1` compare the unsplit Roy columns
in the ambient plane, their curve normal forms, and a minimal monic
`G`-mapping cone. One exact case changes the adjacent Smith index from
`28838` to `2`; the cone and intrinsic quotient indices agree.

This is a real `G`-dependent finite-place effect, but not yet the height
inequality. Integral triangular reduction is not orthogonal: the raw cone
loses nearly all of the intrinsic quotient's Euclidean Pluecker gain. In
three coefficient-height families, ambient, quotient, and cone have the
same terminal logarithmic slope, approximately `-1`.

An earlier trial applied `U partial_U+partial_V` after specialization. That
is not the Roy derivation, and all of its figures were discarded. The
stated scan recomputes `D^kP` in `(Z,W)` before substitution.

```text
UNSPLIT_G_DEPENDENT_FINITE_SMITH_GAIN                 VERIFIED_SMALL_CASES
QUOTIENT_AND_MONIC_CONE_SMITH_INDEX_AGREE             VERIFIED_SMALL_CASES
RAW_CONE_PRESERVES_INTRINSIC_EUCLIDEAN_GAIN           FALSE_IN_SCAN
HEIGHT_EXPONENT_DROP                                  NOT_OBSERVED
ROY_SMALLNESS_CONDITIONED_METRIC_TORSION_BOUND        OPEN
SCHANUEL_PROVED                                       FALSE
```

## 550. An infinite B=1 family retains primitive defect beyond the high-jet threshold

There is an explicit antiderivative recursion with

```text
B=1,  A=d,  K=d+2,  d>=2,
```

using every consecutive fixed-node jet. It has two isolated contact fibers;
the full prolongation has maximal-minor gcd `T(T-1)`, while the
constant-row-deleted prolongation has gcd one. For `d>=3` the primitive
Pluecker degrees are exactly `(d,d-1)`, so the certificate-height defect is
one. The base `d=2` case has `(3,2)` and the same defect.

The recursion inverts `1+partial_Z` on the `W`-coefficient and integrates
the additive coefficient, so `DP_(d+1)=P_d`; two affine constants preserve
the contact roots `0,1`. This proves by induction that the generic jets span
`Q[Z]_(<=d)` and the two exceptional fibers span the corresponding root
hyperplanes.

Thus arbitrarily many high jets with `B<<K` do not make the primitive
height defect vanish. Here, however, `AB/K=d/(d+2)` is bounded, so the
active growing lower bound `Omega((AB/K)log H)` remains open.

```text
B1_K_EQUALS_A_PLUS_2_INFINITE_FAMILY                  PROVED
ALL_HIGH_JETS_INCLUDED                                PROVED
PRIMITIVE_CERTIFICATE_DEFECT                          ONE
B_MUCH_LESS_THAN_K_IMPLIES_ZERO_DEFECT                FALSE
ACTIVE_GROWING_AB_OVER_K_DEFECT                       OPEN
SCHANUEL_PROVED                                       FALSE
```

## 551. Canonical graph cones remove the fixed-curve metric rank loss

For a fixed polynomial `G` monic in one variable, choose the relation
columns canonically as `h-NF_G(h)`. Their high-monomial block is the
identity, so the graph sequence is saturated over `Z`: the cone and the
intrinsic quotient have exactly the same full and adjacent Smith divisors.
This assertion is about the selectable graph basis, not an arbitrary raw
relation basis; a nonorthogonal unimodular column change need not preserve
Gram determinants.

Writing the graph-preconditioned cone as

```text
C=[QX 0; X_H I],   W=(I+X_H^t X_H)^(-1),            (551.1)
```

the high-block determinant cancels exactly in an adjacent covolume ratio.
The remaining cone/quotient comparison is the metric change from `I` to
`W`, costing at most

```text
0.5 log kappa(W) <= log ||X_H||_2+O(1),              (551.2)
```

once, with no rank multiplier. More generally, if
`alpha W_1<=W_2<=beta W_1`, an adjacent primitive quotient changes by at
most `0.5 log(beta/alpha)`; its Smith normalization is metric-independent.

For `G=V^2-U-1`, exact normal-form matrices give
`log kappa=O(E)`; for any fixed monic `G`, the same recurrence gives
`O_G(E)`. With `E=O(A)=O(N^1.2)`, this is subcritical relative to the
declared `N^u`, `u=1.3`. Thus the fixed-curve presentation/metric layer is
closed. The remaining theorem is internal to the `P`-dependent curve
quotient: control its primitive adjacent determinant and finite Smith orbit
using the unsplit Roy-small same-source grid.

```text
CANONICAL_GRAPH_RELATION_LATTICE_SATURATED            PROVED
GRAPH_CONE_AND_QUOTIENT_SMITH_DIVISORS                EQUAL
ADJACENT_METRIC_CHANGE_PAYS_CONDITION_NUMBER_ONCE     PROVED
FIXED_MONIC_G_METRIC_ANOMALY                          O_G(E)
ARBITRARY_RAW_BASIS_HAS_SAME_EUCLIDEAN_METRIC         FALSE
P_DEPENDENT_INTRINSIC_ADJACENT_BOUND                  OPEN
FINITE_SMITH_ORBIT_PRIMITIVITY                        OPEN
SCHANUEL_PROVED                                       FALSE
```

## 552. Exact two-direction recurrences begin beyond the active Roy box

For `q_(m,k)(U,V)=(D^kP)(mU+V,3*2^m)`, with
`D=partial_Z+W partial_W`, the jet and node directions have exact integer
characteristic polynomials

```text
chi_k(T)=product_(j=0)^B (T-j)^(A+1),
chi_m(T)=product_(j=0)^B (T-2^j)^(A+1).             (552.1)
```

They survive reduction modulo every fixed curve `G` and subsequent Roy
evaluation. For generic `P`, both have minimal order
`R=(A+1)(B+1)`. If a grid direction crossed `R`, the full packet would be an
integral extension of its first `R` columns, preserving full/deleted Smith
divisors and charging only one condition number in the adjacent metric.

The active box does not cross that order:

```text
R=N^(1.7+o(1)),   K=N^(1.25+o(1)),   M=N^(0.7+o(1)).
```

Thus neither direction contains a complete recurrence stencil. Spectral
separation before completing the recurrence reintroduces projector height.
The surviving target is specifically a short-window, common-source
primitive inequality below the generic minimal recurrence order.

```text
EXACT_K_AND_M_INTEGER_RECURRENCES                     PROVED
GENERIC_MINIMAL_RECURRENCE_ORDER                      (A+1)(B+1)
RECURRENCE_STENCIL_INSIDE_ACTIVE_ROY_BOX              FALSE
FULL_KRYLOV_RECURRENCE_CLOSES_INTRINSIC_BOUND         FALSE
SHORT_WINDOW_COMMON_SOURCE_PRIMITIVE_INEQUALITY       OPEN
SCHANUEL_PROVED                                       FALSE
```

## 553. The finite Smith gate equals one saturated-kernel return gcd

For an adjacent integral pair `A=[c;B]`, with
`rank(A)=rank(B)+1=r+1`, let `K=ker_Z(B)` be the saturated integral kernel.
The primitive-kernel contraction identity gives exactly

```text
Delta_(r+1)(A)/Delta_r(B) = positive generator of c(K). (553.1)
```

Thus one explicit `z in K` with nonzero return gives the divisibility
`a|c(z)`. The whole finite Smith gate closes once one constructs

```text
0<|c_N(z_N)|,   log |c_N(z_N)|=o(N^u).             (553.2)
```

Modulo `p^e`, the correct object is the image of the exact saturated kernel,
not the generally larger kernel of `B mod p^e`. Ordinary mod-`p` rank tests
work only away from primes dividing `Delta_r(B)`, and a fixed mod-`p` rank
pattern can hide arbitrarily deep valuations. Chebotarev or a large sieve
alone therefore cannot control the finite height.

A complete confluent reconstruction packet containing the node-zero value
column has adjacent index one: all factorial and node-difference factors
cancel. A fixed `P` packet need not. On `G=V^2-U-1`, `P=Z^d`, and the
single-node jets `0<=k<=d`, the exact adjacent index is `d!`; adding nodes
makes the index divide `d!`. Since `log(d!)=O(A log A)=N^(1.2+o(1))`, this
is a subcritical supplier model, but not yet an all-`P` construction.

```text
ADJACENT_SMITH_RATIO_AS_SATURATED_KERNEL_RETURN_GCD  PROVED
COMPLETE_CONFLUENT_RECONSTRUCTION_INDEX              ONE
FIXED_P_ORBIT_INDEX_AUTOMATICALLY_ONE                FALSE
NAIVE_BAD_PRIME_MOD_P_RANK_TEST                      FALSE
ONE_SHORT_NONZERO_KERNEL_RETURN_SUFFICES             PROVED
GENERAL_ROY_KERNEL_RETURN_SUPPLIER                    OPEN
SCHANUEL_PROVED                                       FALSE
```

## 554. Two-dimensional area oversampling does not force an integral border relation

The Roy shifts can be written as commuting operators

```text
D=partial_Z+W partial_W,
S_U F(Z,W)=F(Z+U,2W).
```

After a fixed numerical evaluation, their state dimension is
`R=(A+1)(B+1)`, so `(M+1)K>R` does create numerical relations. Before
evaluation, coefficientwise translation and jets produce the larger feature
space

```text
D_feat=(B+1) binom(A+2,2).
```

The active scale has `R=N^1.7 < (M+1)K=N^1.95 < D_feat=N^2.9`.
Exact examples have evaluation rank `R` but full coefficientwise rank equal
to the number of grid points. Thus numerical oversampling does not give an
integer curve-quotient relation.

There is also a strict universal fat-point obstruction. If a polynomial
`F(S,D)` with `deg_S F<=M<=A`, `deg_D F<=K` kills every positive spectral
mode through `Z`-degree `A`, then either `F=0` or

```text
K >= B(A+1-M).                                      (554.1)
```

For the active tuple `A=N^(6/5)`, `B=N^(1/2)`, `M=N^(3/5)`,
`K=N^(49/40)`, (554.1) fails by exponent `17/10` versus `49/40`.
A universal commuting-shift return exists outside the window, but its best
structural height is `O(AB log B)`, also supercritical. Therefore a usable
relation must depend on the selected `P`; generic function-field Cramer
clearing costs `O(AR)=N^2.9` and merely restates the Smith problem.

```text
FIXED_EVALUATION_2D_OVERSAMPLING                      TRUE
COEFFICIENTWISE_INTEGER_OVERSAMPLING                  FALSE
UNIVERSAL_BORDER_RELATION_IN_ACTIVE_RECTANGLE         IMPOSSIBLE
GENERIC_FUNCTION_FIELD_DENOMINATOR_COST               SUPERCRITICAL
P_DEPENDENT_SHORT_RETURN_OR_STAIRCASE_BOUNDARY        OPEN
SCHANUEL_PROVED                                       FALSE
```

## 555. Rectangular spectral-Hermite pencils realize the full AB/K obstruction

Let `n=(A+1)(B+1)`, `A+1<=K<n`, and `r=floor(n/K)`. A rectangular
spectral-Hermite interpolation theorem constructs an integral affine pencil
at the fixed node `W=1` whose first `K` consecutive genuine
`D=partial_Z+W partial_W` jets have `r` prescribed contact fibers. For its
first prolongation,

```text
gcd(maxmin S_+)=1,
product_(i=1)^r (T-t_i) divides gcd(maxmin S),       (555.1)
```

and therefore

```text
deg pl_prim(S_+) - deg pl_prim(S) >= r-1.            (555.2)
```

The proof uses a rectangular confluent rank lemma, exact-contact kernels,
and a support-stratified codimension-two avoidance argument for the deleted
row. Exact checkers verify the rank lemmas and an explicit `(A,B,K)=(3,2,5)`
certificate; an additional exhaustive small audit found no special
annihilator-direction rank drop.

At `A=N^1.2`, `B=N^0.5`, `K=N^1.25`, equation (555.2) has size
`r-1=N^(0.45+o(1))`, exactly `AB/K` scale. Hence no universal theorem based
only on a fixed node, same-source consecutive jets, and anisotropy can make
this defect `o(AB/K)`. A viable Schanuel inequality must use information
absent from the pencil: the complete Roy node grid, its simultaneous
numerical smallness, or the special Siegel-selected construction of `P`.

```text
RECTANGULAR_SPECTRAL_HERMITE_INTERPOLATION            PROVED
ACTIVE_K_GREATER_THAN_A_DEFECT                        OMEGA(AB/K)
UNIVERSAL_FIXED_NODE_SHORT_WINDOW_ADDITIVITY          FALSE
ROY_MULTI_NODE_SMALLNESS_DEPENDENT_BOUND              OPEN
SCHANUEL_PROVED                                       FALSE
```

## 499A. Marked PM factors preserve monicity over Q but not after separate integral normalization

In `t=y`, `L=log(1+t)` coordinates, marked order-basis factors can be chosen
in the subgroup

```text
P_i=[[K_i,0],[b_i,1]],
P_2 P_1=[[K_2K_1,0],[b_2K_1+b_1,1]].               (525.1)
```

The direct sum `M_m=M_m^0+Q[t]p_*`, with marked coordinate of `p_*` equal
to one, proves existence of such rational factors at every order.  Thus
monicity can be retained throughout divide and conquer.

The integral analogue is false for factorwise row clearing.  At half splits
for `s=4,...,8`, the second-factor grades are `1,8,16,36,729`; even primitive
normalization of the rational product's single anchor row leaves grades
`2,81` at `s=6,8`.  The exact affine lattice update is

```text
L_(m+n)={x+u:u in K_m, rho_(m,n)(u)=-r_(m,n)(x)}.   (525.2)
```

It requires the full kernel/coset state.  The arithmetic internal node must
perform cross-row Smith/Fitting saturation before selecting a short anchor.

```text
RATIONAL_MARKED_PM_BLOCK_GROUP                        PROVED
MONICITY_THROUGH_RATIONAL_SPLITS                      PROVED
FACTORWISE_PRIMITIVE_CLEARING_PRESERVES_GRADE_ONE     FALSE
CROSS_ROW_SATURATED_PM_HEIGHT_BOUND                   OPEN
```

## 499B. Tail Newton transport gives the exact matrix-valued residual recurrence

For `A_(h;(j,r))=(h)_r j^(h-r)` and a prefix length `m`, unimodular Newton
differences on the tail satisfy

```text
sum_(u=0)^q (-1)^(q-u)binom(q,u)A_(m+u;(j,r))
 =d^r/dj^r [j^m(j-1)^q].                            (526.1)
```

Leibniz therefore factors each tail node block as

```text
NewtonTail_m(A_j)=V(j-1)T_m(j),
T_m(j)_(b,r)=binom(r,b)(m)_(r-b)j^(m-r+b),          (526.2)
det T_m(j)=j^(md)                                   (526.3)
```

for jet height `d` and `j!=0`, with the `j=0` boundary interpreted by
polynomial derivatives and retained as a singular block.  This is the
channel-mixing recurrence missing from scalar layer convolution.  It also
shows why separate node-block inversion is supercritical: its determinant
cost sums to the familiar factorial-scale prime powers.  All node blocks
must be saturated jointly.

```text
TAIL_NEWTON_JET_FACTORIZATION                         PROVED
NODE_BLOCK_DETERMINANT_J_POWER_MD                     PROVED
INDEPENDENT_NODE_BLOCK_INVERSION_SHORT                FALSE_AS_STRATEGY
```

## 499C. A node-adapted block-LU and multilevel theta lift are available integrally

Inside each fixed total-degree block, the unitriangular basis

```text
W_(d,a)=z^(d-l-a)y^l(y-z)^a,
l=max(0,d-s+1),                                     (527.1)
```

has exact contact order `d+a`; in the augmented `d=s` block the top channel
still has literal anchor coefficient one.  For the triangular correction
space with node multiplicities `m_j=s-j`, repeat the nodes in a list
`lambda_h` and set

```text
p_h(D)=product_(t<h)(D-lambda_t).
```

This is an integral lower-unitriangular row transform.  It makes the contact
matrix triangular with diagonal

```text
delta_(j,r)=r! product_(i<j)(j-i)^(s-i).            (527.2)
```

Hence every row prefix has full rational rank for all `s`, with an explicit
confluent determinant and all-`s` Smith-content sandwich.

The primitive higher lifts

```text
theta_m=(m-1)!y-sum_(q=1)^(m-1)(m-1)! z^q/q!,
theta_(m+1)=m theta_m-z^m                            (527.3)
```

raise contact order by one without changing the `y^s` anchor.  Their
two-column determinant is `m`, however, so levels `m>1` are not unimodular.
The fixed-level staircase index is explicitly `((m-1)!)^E_m(s)`.  Joint
cross-level saturation, rather than independent theta lifting, is required.

```text
TOTAL_DEGREE_THETA2_UNIMODULAR_LIFT                   PROVED
NODE_ADAPTED_INTEGRAL_BLOCK_LU                        PROVED
ALL_CONTACT_ROW_PREFIXES_FULL_RANK                    PROVED
FRACTION_FREE_MULTILEVEL_THETA_RECURRENCE             PROVED
CROSS_LEVEL_TRANSFORM_UNIMODULAR_FOR_M_GT_1           FALSE
```

## 499D. The literature supplies cheap Newton preconditioning, not the marked height theorem

A strict audit of explicit exponential Hermite--Pade, shifted Popov and
fraction-free interpolation bases, Bost--Kunnemann arithmetic extensions,
Gaudron formal-group slopes, and Bhargava p-orderings found no theorem that
simultaneously gives integral coefficients, literal `[y^s]=1`, contact order
`floor(s^2/2)`, and logarithmic height `o(s^2)`.

One useful positive transfer is rigorous: changing each `B_k(z)` between
monomials and falling-factorial/Newton coordinates preserves the anchor and
costs only `O(s log s)=o(s^2)` logarithmic height in both directions.  Bost--
Kunnemann models the marked datum exactly as an arithmetic extension class,
but its general covering-radius theorem controls the worst class, not the
specific endpoint phase.  Popov/fraction-free algorithms expose contents
but do not bound the primitive affine representative.

The missing statement is therefore an anchored adelic formal-group
approximant-basis theorem for the specific extension class, with cross-row
and cross-level saturation built into every recursive node.

```text
NEWTON_BHARGAVA_Z_PRECONDITIONING_COST                O_S_LOG_S
PUBLISHED_INTEGRAL_MONIC_CONTACT_HEIGHT_THEOREM       NOT_FOUND
ANCHORED_ADELIC_FORMAL_GROUP_APPROXIMANT_BASIS        OPEN_PRIMARY_TOOL
SCHANUEL_PROVED                                       FALSE
```

## 499E. Full capped cross-row saturation restores the marked ideal at every tested PM node

For a rational PM factor `P`, include every predictable-degree multiple
`t^a P_i` below the final cap, flatten coefficients, and primitively clear
each row.  If the marker column occurs only in one row with value `g_0`, let
`A` be the resulting rank-`r` integer matrix and let `U` delete that row and
the marker column.  The saturated marked image ideal has exact generator

```text
g_sat=g_0 Delta_(r-1)(U)/Delta_r(A).                (499E.1)
```

This follows from mandatory-marker primitive Plucker coordinates.  At every
half split `4<=s<=10`, (499E.1) gives `g_sat=1` for the first factor, residual
second factor, and product.  Thus single-anchor grades as large as
`23219011584` are artifacts of discarding cross-row saturation.

Scalar determinantal content is not multiplicative: already at `s=4`, the
three contents are `144,108,81`.  The exact recursive state is an oriented
primitive Plucker/Fitting class transformed by the exterior power of the
coefficient-convolution map, not merely a grade or gcd.

```text
MARKED_FITTING_QUOTIENT_FORMULA                      PROVED
FULL_CAPPED_SATURATED_GRADE_S4_TO_S10                ONE
SCALAR_CONTENT_MULTIPLICATIVITY                       FALSE
ALL_S_INTERNAL_MARKED_PRIMITIVITY                     OPEN
SHORT_SATURATED_REPRESENTATIVE                        OPEN
```

## 499F. The triangular core loses grade one, but one omitted antidiagonal repairs it

For

```text
T_s=<z^b(y-z)^a:a+b<s>_Z,
```

let `g_s` be the order of the `y^s` endpoint class in the target contact
quotient.  Exact HNF gives, for `s=2,...,12`,

```text
g_s=1,1,1,1,1,2,5,125,7,7,343.                     (499F.1)
```

The first failure at `s=7` has an explicit modulo `2^15` dual certificate,
so the rational block-LU cannot be promoted to an integral monic theorem.

Let `T_(s,w)` include rectangle columns with `k+r<=s-1+w`.  For every
`7<=s<=12`, exact HNF gives

```text
minimum repair bandwidth w_min=1.                   (499F.2)
```

Thus the first omitted antidiagonal `k+r=s`, not the whole upper rectangle,
carries the missing saturation in this range.  One column suffices for
`s=7,...,11`; no single column suffices for `s=12`, while the full band does.
The correct compressed state is therefore a triangular core plus a dynamic
boundary band, with joint saturation before norm measurement.

```text
TRIANGULAR_CORE_GRADE_ONE_ALL_S                      FALSE
FIRST_GRADE_FAILURE                                  S7_GRADE2
FIRST_OMITTED_BAND_REPAIRS_S7_TO_S12                 VERIFIED
BOUNDARY_BAND_WIDTH_ONE_ALL_S                         OPEN
BOUNDARY_BAND_SHORT_HEIGHT                            OPEN
```

## 499G. Generic Siegel and extension bounds remain supercritical on the near-square core

The triangular core has

```text
Q=s(s+1)/2, N=floor(s^2/2), d=Q-N=ceil(s/2).
```

For the last `d` node-adapted LU pivots,

```text
(1/d) log product_tail delta_(j,r)
 = (1/2)s^2 log s-(1/4)s^2+o(s^2).                 (499G.1)
```

Therefore even the maximally optimistic Bombieri--Vaaler budget, pretending
all bulk content cancels and charging only the omitted tail pivots, is still
`Theta(s^2 log s)`.  Bost--Kunnemann's covering-radius inequality also needs
a first dual minimum or endpoint phase estimate not supplied by the LU
diagonal.

For the particular anchor, the tail ratios `p_h(s)/delta_h` are genuinely
`exp(o(s^2))`; however their full-row rate has positive maximum
`0.508198846... s^2`, and rational back-substitution ratios do not control
the integral extension phase.  The missing theorem must cancel the early
critical rows against the `Theta(s)` tail/boundary degrees of freedom.

```text
GENERIC_NEARSQUARE_SIEGEL_LITTLE_O_S2                FALSE
BLOCK_LU_PLUS_GENERIC_BOST_EXTENSION_LITTLE_O_S2     FALSE
TAIL_ANCHOR_RATIO_SUBQUADRATIC                        TRUE
GLOBAL_ENDPOINT_SPECIFIC_PHASE_CANCELLATION           OPEN
```

## 499H. Historical width-one candidate (superseded by Sections 526--528)

**Status correction.**  The candidate recorded below was inferred from
`s<=12`.  It is false as an all-`s` finite-place claim: `s=13` has grade
`49`, and every sublinear-width version also has a quadratic height lower
bound.  Sections 526--528 contain the authoritative replacement.  The
remainder of this section is retained only as the finite-range audit trail.

The combined evidence now identifies a smaller exact carrier than the full
rectangle but a larger one than the rational triangle:

```text
C_s=<z^r y^k:0<=r,k<s, k+r<=s>.                     (499H.1)
```

It has only `s-1` more columns than the triangular core and restores literal
grade one for every tested `s<=12`.  A viable marked PM tree should propagate
the saturated capped lattice of (499H.1), using node-adapted LU for the core,
the first omitted antidiagonal as the finite-place repair state, and
tail-Newton transport for residual convolution.

The next quantitative target is no longer an unspecified whole-row Bezout
theorem.  It is a **width-one boundary-band marked saturation theorem**:
prove all-`s` grade one and construct its unit generator with logarithmic
height `o(s^2)`.  Neither property is currently proved beyond the finite
range.

```text
CORE_PLUS_ONE_BAND_GRADE_ONE_S2_TO_S12               VERIFIED
CORE_PLUS_ONE_BAND_GRADE_ONE_ALL_S                    FALSE_AT_s13
CORE_PLUS_ONE_BAND_LOG_HEIGHT_LITTLE_O_S2             IMPOSSIBLE_ASYMPTOTICALLY
SCHANUEL_PROVED                                       FALSE
```

## 501. The marked endpoint has no relative finite-place obstruction for any `s`

Let

```text
N=floor(s^2/2),
A_s[h;(j,r)]=(h)_r j^(h-r),
b_s[h]=s^h,
B_s=[A_s|b_s].
```

Write `Delta_s` for the gcd of the maximal minors of `A_s`, and `E_s` for
the gcd of the maximal minors of `B_s` which contain the marked endpoint
column.  The all-`s` integral solvability theorem gives
`b_s in im_Z(A_s)`.  Since the first coordinate of
`b_s=(1,s,s^2,...)` is one, `Z b_s` is saturated in `Z^N`, hence also in
`im_Z(A_s)`.  Projection away from the endpoint coordinate identifies

```text
Z^(s^2)/pi ker_Z(B_s) ~= im_Z(A_s)/Z b_s,
```

so the projected kernel is primitive for every `s`.  Complementary-minor
duality therefore proves the exact all-`s` identity

```text
E_s/Delta_s=1.                                      (501.1)
```

This is a theorem, not an extrapolation from a finite scan.  Exact HNF/SNF
computations for `4<=s<=8` independently verify (501.1) and show that the
large central-binomial content of a naive balanced Hermite basis is not
forced by the relative marked ideal.

Equation (501.1) supplies only an unbounded Bezout combination, or
equivalently an integral left inverse for the projected kernel.  It gives no
bound on the coefficients of that combination or on a unimodular
completion.  The surviving metric theorem is a small-height primitive
completion with endpoint-one column of height `exp(o(s^2))`.

```text
ALL_S_PROJECTED_KERNEL_PRIMITIVE                     PROVED
ALL_S_MARKED_RELATIVE_COFACTOR_CONTENT               ONE
FINITE_S_SNF_CONFIRMATION_RANGE                      4_TO_8
SMALL_HEIGHT_PRIMITIVE_COMPLETION                    OPEN
ANCHORED_HP_LOG_HEIGHT_LITTLE_O_S2                   OPEN
```

## 502. Shifted Popov form solves the degree profile, not the integer height

In Newton--log coordinates the rational order-`N` approximant module has
shift `(0,...,0,s-1)`.  Exact shifted-Popov computation for `4<=s<=10`
gives the stable balanced staircase: if `k=qs+r`, the logarithmic rows have
shifted degrees `q+1` (`r` times) and `q` (`s-r` times), while the anchor row
has shifted degree `s-1`.  Thus the rational dimension and degree cap are
exactly right.

The arithmetic conclusion fails.  After denominator clearing, the canonical
anchor row has endpoint grade greater than one for `s=6,8,9,10`; even when
its grade is one, its primitive coefficient height can be vastly larger than
the literal grade-one vector found in the full affine lattice.  Popov
canonicity minimizes shifted degree over `Q[t]`, not Archimedean height in
the saturated integral module.  Rowwise denominator clearing can also miss
integral cancellations between rational Popov rows.

Consequently PM-Basis is a valid divide-and-conquer skeleton only if each
recursive product carries the marked endpoint image ideal, local
content/Fitting data, saturation, and an Archimedean norm estimate.  Standard
field-operation complexity or a fraction-free implementation does not imply
the required height recurrence.

```text
RATIONAL_SHIFTED_DEGREE_STAIRCASE_S4_TO_S10          VERIFIED
RATIONAL_POPOV_DEGREE_CONTROLS_INTEGER_HEIGHT        FALSE
INTEGRAL_GRADE_ONE_FROM_STANDARD_POPOV_THEORY        NOT_PROVED
MARKED_SATURATED_PM_HEIGHT_RECURRENCE                OPEN
```

## 503. Short dual vectors carry a finite-scale nonzero endpoint obstruction

For the literal endpoint fiber, exact-denominator LLL generated short vectors
of `ker_Z(A_s)^*` for `4<=s<=10`; exact arithmetic then verified membership,
the endpoint phase, and the Cauchy--Schwarz lower bound

```text
H(c)>=dist(<xi,c_0>,Z)/(s||xi||_2).                 (503.1)
```

Among the eight shortest rows of each reduced dual basis, no endpoint phase
is zero.  For every tested `s`, at least one row gives a rigorous positive
finite-`s` lower bound, and the denominator cancels exactly between phase and
norm.  Therefore the endpoint does not simply annihilate all readily visible
exponentially short dual directions, and a phase-aware proof must confront
these obstructions rather than discard them by absolute theta bounds.

This computation is deliberately finite.  LLL candidates are not claimed to
be globally shortest for `s>=6`, eight rows do not optimize over the full
dual lattice, and seven values of `s` prove no asymptotic quadratic lower
bound.  In particular, they neither refute nor prove
`log H=o(s^2)`.  A genuine negative theorem would require an explicit
all-`s` family with a positive liminf for
`s^(-2)log(dist(<xi_s,c_0>,Z)/||xi_s||_2)`.

```text
DUAL_CANDIDATE_MEMBERSHIP_S4_TO_S10                  EXACT_VERIFIED
EIGHT_SHORTEST_LLL_BASIS_PHASE_ZERO_COUNT            ZERO
FINITE_S_ENDPOINT_HEIGHT_LOWER_BOUNDS                PROVED
ASYMPTOTIC_QUADRATIC_ENDPOINT_LOWER_BOUND            NOT_PROVED
ANCHORED_TYPE_I_HP_LITTLE_O_S2                       OPEN
SCHANUEL_PROVED                                      FALSE
```

## 503A. Kawashima rows require cross-layer Smith cancellation

Kawashima 2025, Proposition 3.8 and Corollary 3.9, give explicit rational
Newton--log rows with the required degree and half-quadratic order after a
monomial shift.  A single central row has endpoint coefficient
`1/(floor(s/2)!)^s`; primitive clearing has grade greater than one for every
checked `s>=3`, so rank-one saturation does not produce the integer anchor.

Combining all `k` at one fixed `n` cannot help: the illegal degree-`s`
logarithmic boundary channels form a triangular matrix and force all
`k>1` coefficients to vanish.  Cross-`n` combinations are genuinely
stronger.  For the legal adjacent packet with
`q in {floor(s/2)-1,floor(s/2),floor(s/2)+1}`, exact saturated Smith
calculation gives endpoint grade ideals

```text
s=3,...,10:  1,1,1,1,5,1,21,7.
```

Hence adjacent layers reach grade one at `s=3,4,5,6,8`, but retain factors
`5,21,7` at `s=7,9,10`.  This validates cross-layer Bezout cancellation as a
mechanism while refuting a fixed radius-one uniform solution.  No asymptotic
height estimate follows from the finite packet.

```text
KAWASHIMA_DIRECT_RATIONAL_ORDER_AND_CAPS             VERIFIED
SAME_N_ALL_K_IMPROVES_ENDPOINT_GRADE                 FALSE
ADJACENT_N_ENDPOINT_GRADE_S3_TO_S10                  EXACT
ADJACENT_N_GRADE_ONE_FOR_ALL_S3_TO_S10               FALSE
UNIFORM_KAWASHIMA_PACKET_HEIGHT_o_S2                 OPEN
SCHANUEL_PROVED                                      FALSE
```

## 504. A canonical corner dual reduces the endpoint question to arithmetic Christoffel separation

The LLL evidence now has an explicit all-`s` replacement.  With

```text
P_s=I-A_s^t(A_sA_s^t)^(-1)A_s,
xi_s=P_s e_(s-1,s-1),
```

one has `xi_s in ker_Z(A_s)^*` for every `s`, because every dual vector is
the projection of an integral vector.  If `a_s` is the corner column and
`b_s=(s^h)`, then

```text
||xi_s||_2^2=1-a_s^t(A_sA_s^t)^(-1)a_s,
theta_s=dist(a_s^t(A_sA_s^t)^(-1)b_s,Z),
H(c)>=theta_s/(s||xi_s||_2).                       (504.1)
```

The norm is also the exact Gram ratio obtained by deleting the corner
column.  Thus it is a confluent Sobolev Christoffel quantity, while
`theta_s` is the fractional part of a canonical minimum-norm Hermite
extrapolation weight.

For `4<=s<=10`, exact rational comparison places that weight strictly in
`(0,1/2)`, so `theta_s` equals the weight itself on the checked range.  If
this interval property is eventually uniform, the modular arithmetic drops
out and (504.2) becomes a purely analytic comparison of an extrapolation
weight with a complementary Christoffel norm.

More precisely, if `H_s` is the Gram matrix after deleting the corner
column, Sherman--Morrison gives the exact identity

```text
(theta_s/||xi_s||_2)^2
 =b_s^t(H_s^(-1)-(A_sA_s^t)^(-1))b_s              (504.3)
```

whenever the corner weight lies in `(0,1/2)`.  Thus the desired negative
theorem is a lower asymptotic for one positive Christoffel energy decrement,
not separate estimates for a phase and a dual norm.

Exact arithmetic for `2<=s<=10` finds every coordinate-projector phase
nonzero.  The corner is best among all `s^2` coordinate projectors for
`4<=s<=10`, and (504.1) gives a positive normalized height lower exponent
for every `5<=s<=10`; at `s=10` it is `0.094223990`.  Unlike the LLL rows,
this family is already defined for all `s`.

The finite data do not prove a positive asymptotic gap.  The precise negative
target is now

```text
liminf_s (log theta_s-log||xi_s||_2)/s^2>0.         (504.2)
```

Proving (504.2) would refute the proposed anchored little-`o(s^2)` supplier
and force a different Schanuel route.  Its norm side is a determinant or
Christoffel asymptotic; its arithmetic side requires a non-cancellation
lower bound for one rational cofactor modulo the Gram determinant.

```text
EXPLICIT_CORNER_DUAL_MEMBERSHIP_ALL_S                PROVED
CORNER_BEST_COORDINATE_S4_TO_S10                     EXACT_VERIFIED
CORNER_PHASE_EQUALS_WEIGHT_S4_TO_S12                EXACT_VERIFIED
FINITE_S_CORNER_HEIGHT_LOWER_BOUND_S5_TO_S10         PROVED
ASYMPTOTIC_POSITIVE_CORNER_GAP                       NOT_PROVED
ANCHORED_TYPE_I_HP_LITTLE_O_S2                       OPEN
SCHANUEL_PROVED                                      FALSE
```

## 505. Corner volume sampling isolates a boundary free-energy difference

Let `C_s` be obtained from `A_s` by deleting the corner column and put
`q_s=||P_s e_corner||_2^2`.  Matrix determinant, minimum-norm, and
Cauchy--Binet identities give for every `s`

```text
q_s=det(C_s C_s^t)/det(A_s A_s^t)
   =1/(1+a_s^t(C_s C_s^t)^(-1)a_s),
q_s^(-1)=min{||y||_2^2:A_s y=0,y_corner=1},
q_s=Pr_(I proportional to det(A_s[:,I])^2)(corner notin I).
```

Choosing one nearly balanced invertible confluent Vandermonde block and
using Cramer plus Hadamard gives the unconditional all-`s` baseline

```text
exp(-O(s^4 log s))<=q_s<=1.
```

This is far weaker than the observed `exp(-Theta(s^2))` scale.  The missing
theorem is now a sharp boundary free-energy difference for the confluent
maximal-minor ensemble, or equivalently a growing-order discrete Sobolev
Christoffel asymptotic.  Ordinary total positivity cannot provide it: the
correctly normalized confluent matrix has an invariant negative minor sign
cycle, the corner Cauchy--Binet numerator has genuine negative summands, and
the same incidence pattern has a negative corner weight at another cutoff.
The special half-quadratic cutoff must be used quantitatively.

```text
CORNER_GRAM_RATIO_ALL_S                              PROVED
CORNER_VOLUME_SAMPLING_IDENTITY_ALL_S                PROVED
CORNER_UNCONDITIONAL_LOWER_BOUND                     EXP_MINUS_BIG_O_S4_LOG_S
ORDINARY_TOTAL_POSITIVITY_CORNER_SIGN                FALSE
HALF_QUADRATIC_WEIGHT_IN_ZERO_HALF_S4_TO_S12         EXACT_VERIFIED
HALF_QUADRATIC_WEIGHT_EVENTUALLY_IN_ZERO_HALF        OPEN
CORNER_EXP_MINUS_THETA_S2_ASYMPTOTIC                 OPEN
SCHANUEL_PROVED                                      FALSE
```

## 506. An explicit multiplicity polynomial proves the quadratic corner-norm decay

The norm half of Section 505 is now closed at the required quadratic scale.
For the dual extremal formula

```text
q_s=1/(1+u_s),
u_s=max_(deg p<N) |p^(s-1)(s-1)|^2/
                    sum_other |p^(r)(j)|^2,
```

choose a root density equal to `1` on the two boundary tenths and `3/8` in
the middle.  It has total mass `1/2`, and exact rational logarithm bounds plus
Sturm isolation prove that its endpoint logarithmic potential exceeds every
middle value by more than `1/10`.  Discretize the density, put multiplicity
`s` at the selected sites and multiplicity `s-1` at the corner (with the
single parity correction for odd `s`).  The resulting polynomial has degree
`N-1` and satisfies

```text
max_other |p_s^(r)(j)/p_s^(s-1)(s-1)|
 <=exp(-0.1s^2+O(s log s)).
```

Therefore

```text
q_s<=exp(-0.2s^2+O(s log s)).                       (506.1)
```

This supersedes the `CORNER_EXP_MINUS_THETA_S2_ASYMPTOTIC OPEN` marker in
Section 505.  It does not determine the signed extrapolation weight `w_s`.

```text
CORNER_EXPLICIT_MULTIPLICITY_DUAL                    PROVED
CORNER_LOG_POTENTIAL_GAP_GT_ONE_TENTH                PROVED
CORNER_Q_UPPER_EXP_MINUS_POINT_TWO_S2                PROVED
CORNER_WEIGHT_POSITIVE_ALL_S                         OPEN
CORNER_WEIGHT_LOG_RECIPROCAL_o_S2                    OPEN
SCHANUEL_PROVED                                      FALSE
```

## 507. The multiplicity-to-weight bridge is exact but loses the current constant

For the minimum-energy coefficient vector `c_*=A^t(AA^t)^(-1)b`, every
degree-`<N` polynomial gives the exact comparison

```text
|w_s-p(s)/p_corner|<=sqrt(b^t(AA^t)^(-1)b) rho_s,
rho_s^2=sum_other |p^(r)(j)/p_corner|^2.             (507.1)
```

For the multiplicity polynomial in Section 506, `p(s)/p_corner>0` and its
logarithm is `O(s log s)`.  Hence a strict exponent gap between `rho_s` and
the evaluation norm would prove `w_s>0` and
`log(1/w_s)=o(s^2)`.  The proved gap is only `0.1`; exact arithmetic gives

```text
log sqrt(b^t(AA^t)^(-1)b)/s^2
=0.100323,0.105828,0.109413,0.114327
```

for `s=9,10,11,12`.  In particular the proposed uniform coefficient
`0.1-epsilon` is false.  The remaining route must improve the potential
constant or exploit signed/reflection cancellation instead of global
Cauchy--Schwarz.  The attractive bound
`w_s>=1/binom(s,floor(s/2))` and its two reflection-block refinements are
exactly verified through `s=14`, but remain unproved for all `s`.

```text
MULTIPLICITY_TO_WEIGHT_IDENTITY                      PROVED
CURRENT_POINT_ONE_CAUCHY_BRIDGE_CLOSES               FALSE
CENTRAL_BINOMIAL_WEIGHT_BOUND_S2_TO_S14              EXACT_VERIFIED
CENTRAL_BINOMIAL_WEIGHT_BOUND_ALL_S                  OPEN
```

## 508. The full Kawashima packet is grade one; only short saturation remains

After `x=log(1+t)`, the full coefficient space is

```text
span{x^j exp(hx):0<=h<=s,0<=j<s},
```

the complete solution space of the order-`s(s+1)` constant-coefficient ODE
`product_(h=0)^s(partial_x-h)^s F=0`.  Initial-value uniqueness proves that
the first `N` Taylor conditions have rank `N`.  The Kawashima rows have every
successive exact order from `N` through `s(s+1)-1`, so the full staircase
spans the entire rational Pade kernel.  The `q=s,k=2,...,s` boundary rows
have triangular degree-`s` channels and prove boundary rank `s-1`.

The all-`s` integral endpoint solution therefore lies in the boundary-legal
rational span, and the saturated integer lattice of the full packet has
endpoint ideal `Z`.  This statement concerns the saturated lattice, not the
raw denominator-cleared row span.  Row denominator primes are at most `s`.

```text
KAWASHIMA_FULL_PACKET_SPANS_PADE_SPACE               PROVED
KAWASHIMA_FULL_PACKET_SATURATED_ENDPOINT_GRADE_ONE   PROVED
KAWASHIMA_ROW_DENOMINATOR_PRIMES_LE_S                PROVED
PRIME_ADAPTIVE_SHORT_LOCAL_BEZOUT                     OPEN
KAWASHIMA_FULL_PACKET_LOG_HEIGHT_o_S2                 OPEN
SCHANUEL_PROVED                                      FALSE
```

## 509. Generic affine Siegel and Bezout theorems do not close the height

A primary-source audit of six short-Bezout and affine-lattice results found
no theorem that upgrades endpoint grade one to logarithmic height `o(s^2)`.
The cleanest exact interface is Banaszczyk transference.  If
`Lambda_s=ker_Z(A_s)`, `r=rank Lambda_s`, and `c_R` is the minimum-norm real
solution, then the prescribed integral coset contains `c` with

```text
||c||_2<=||c_R||_2+r/(2 lambda_1(Lambda_s^*)).       (509.1)
```

Consequently a structured lower bound
`-log lambda_1(Lambda_s^*)=o(s^2)` would close the affine rounding cost, but
this is the same dual Christoffel/phase bottleneck in another language.
Veselov's affine bound pays a largest maximal minor; Bombieri--Vaaler finds
short homogeneous kernel vectors without endpoint one; arithmetic
Nullstellensatz bounds pay cofactor height; and effective Smith multipliers
allow a designated exceptional column of determinant size.

The required new result is therefore a **marked Newton--log affine Siegel
lemma**: it must charge only the excess local saturation and angle cost of
the endpoint class, rather than total determinant, maximum minor, or an
unmarked basis.

```text
GENERIC_GRADE_ONE_IMPLIES_HEIGHT_o_S2                FALSE_AS_AVAILABLE_THEOREM
BANASZCZYK_DUAL_MINIMUM_INTERFACE                    EXACT
MARKED_NEWTON_LOG_AFFINE_SIEGEL_LEMMA                REQUIRED_NEW_TOOL
```

## 510. Direct Kawashima transition clearing has factorial-power height

The nearest-neighbour transfer skeleton does not itself give a short
integral packet.  The `k=1` row at layer `q` has newest simple-pole residue

```text
1/(q!)^s.
```

Boundary triangularity therefore forces the leading adjacent-transition
coefficient to be `t/(q+1)^s`.  Any procedure that clears every full
transition separately pays at least

```text
product_(q=1)^(s-1)(q+1)^s=(s!)^s,
log((s!)^s)=s^2 log s-s^2+O(s log s).               (510.1)
```

This is supercritical.  Kawashima's published common denominator and the
ordinary `p`-ordering factorials have the same growing-rank defect.  Knowing
that all primes are at most `s` is insufficient because their valuations may
be quadratic.  The only surviving recurrence route is fraction-free
cross-row elimination before normalization, with a marked local ledger

```text
sum_(p<=s) lambda_p(s) log p=o(s^2),                 (510.2)
```

followed by an Archimedean CRT gluing bound of the same scale.

```text
SEPARATE_FULL_TRANSITION_CLEARING_HEIGHT_o_S2        FALSE
PRIME_SUPPORT_LE_S_IMPLIES_SHORT_HEIGHT              FALSE
CROSS_ROW_PRENORMALIZATION_CONTENT_CANCELLATION      OPEN
MARKED_LOCAL_BEZOUT_LEDGER_o_S2                      OPEN
```

## 511. The reflection blocks have at most `2s` inverse-displacement channels

In the centered divided-power basis, the normalized Sobolev Gram series has
the exact factorization

```text
F_s(z,w)=C_s(z+w)R_s(zw),
C_s(u)=sinh(su/2)/sinh(u/2),
R_s(v)=(1-v^s)/(1-v).                               (511.1)
```

Multiplication by `1-zw` yields a full-Gram displacement equation of rank at
most `2s`.  A first parity restriction gives a coarse `4s` bound.  Pairing
the centered nodes shows that the parity source matrix itself has rank at
most `s`, so each parity block in fact satisfies

```text
rank(B-SBS^t)<=2s.
```

The Kailath--Kung--Morf inverse-displacement identity gives the same bound
for `B^-1-S^tB^-1S`.  Nilpotent telescoping therefore expresses each signed
reflection pairing as at most `2s` convolutional concomitants.  The block
dimension is about `s^2/4`, so this is a real structural reduction, but not
fixed-rank scalar CD.

The classical total-positivity route is false.  Exact negative `4 x 4`
minors occur in both parity blocks at `s=5`, and the inverse checkerboard sign
rule fails.  Positive definiteness, positive boundary data, and small `q_s`
also do not imply a positive signed weight: an explicit two-dimensional
family has `q->0` while `w=0`.

The minimal sufficient new lemma is now:

```text
canonically pair at most 2s boundary concomitants from the parity displacement;
prove W_s^epsilon>=exp(-o(s^2)) for epsilon=+,-.     (511.2)
```

```text
CENTERED_GRAM_KERNEL_FACTORIZATION                   PROVED
PARITY_FORWARD_AND_INVERSE_DISPLACEMENT_RANK_LE_2S   PROVED
GENERALIZED_CD_CONCOMITANTS_LE_2S                    PROVED
PARITY_BLOCK_TOTAL_POSITIVITY                        FALSE
POSITIVE_DEFINITE_Q_TO_SIGNED_W_TRANSFER              FALSE
O_S_CHANNEL_SIGNED_CD_EXPONENTIAL_LOWER_BOUND        OPEN
```

## 512. Krylov--Jordan apolarity converts the jet kernel to scalar moment orthogonality

Let

```text
X=diag(0,...,s-1) tensor I_s+I_s tensor L_s,
(L_s)_(r,r-1)=r,       v=1_s tensor e_0.
```

The normalized jet rows are `(X^h v)^t/h!`.  The anti-diagonal binomial
matrix

```text
J=I_s tensor H_s,
(H_s)_(r,s-1-r)=binom(s-1,r)
```

satisfies `JX=X^tJ`, and `v` is cyclic for `X`.  Hence every coefficient
vector is uniquely `c=Jp(X)v`, `deg p<s^2`.  Under this map,

```text
c in ker A  iff
sum_(j=0)^(s-1)(x^h p(x))^(s-1)|_(x=j)=0, 0<=h<N,
c_(j,r)=binom(s-1,r)p^(s-1-r)(j),
c_corner=p(s-1).                                    (512.1)
```

Thus the corner dual is a scalar signed-moment orthogonality problem with a
positive binomial Sobolev metric.  This makes the observed binomial scale
structural, though it does not prove the central-binomial lower bound.

```text
JET_KRYLOV_JORDAN_MODEL                              PROVED
BINOMIAL_APOLAR_SYMMETRIZER                          PROVED
SCALAR_SIGNED_MOMENT_KERNEL_EQUIVALENCE              PROVED
```

## 513. Cauchy--apolarity gives a half-degree fixed-denominator rational space

For

```text
Q_s(z)=product_(j=0)^(s-1)(z-j)^s,
T_s p(z)=sum_j partial_x^(s-1)[p(x)/(z-x)]_(x=j),
```

one has

```text
T_s p=N_p/Q_s,
p in V_(s,N) iff deg N_p<s^2-N.                     (513.1)
```

The transform `p -> N_p` is an isomorphism.  If

```text
N_p/Q_s=sum_(j,m) a_(j,m)/(z-j)^m,
```

then the original jet-kernel vector is simply

```text
c_(j,r)=a_(j,r+1)/r!,
||c||^2=sum_(j,m)|a_(j,m)|^2/((m-1)!)^2.            (513.2)
```

At `N=floor(s^2/2)`, the kernel is therefore exactly the rational space with
fixed denominator `Q_s` and numerator degree below `ceil(s^2/2)`.  This
opens rational model-space, Bezoutian, subresultant, and principal-part
methods.  The remaining task is to express and bound the marked endpoint
phase in this model; the norm extremal alone is already understood.

```text
CAUCHY_APOLAR_NUMERATOR_DEGREE_DUALITY               PROVED
HALF_DEGREE_FIXED_DENOMINATOR_KERNEL                 PROVED
JET_NORM_WEIGHTED_PRINCIPAL_PART_IDENTITY            PROVED
RATIONAL_MODEL_MARKED_ENDPOINT_PHASE                 OPEN
SCHANUEL_PROVED                                      FALSE
```

## 514. The marked phase has an exact fixed-denominator projection formula

Put `M=s^2`, `N=floor(M/2)`, `L=M-N`, and

```text
Q(z)=product_(j=0)^(s-1)(z-j)^s,
H_L={n/Q: deg n<L}.
```

Equip principal parts with the jet norm

```text
<f,g>_*=sum_(j,m) a_(j,m)(f)a_(j,m)(g)/((m-1)!)^2.
```

Two explicit rational functions encode the endpoint evaluation and the
marked corner:

```text
D=(Q-Q(s))/((z-s)Q),
E=(s-1)!/(z-(s-1))^s.
```

If `P_H` is orthogonal projection onto `H_L`, then the corner dual and its
marked phase are exactly

```text
xi_s=P_H E,
w_s=<E,(I-P_H)D>_*=<D,(I-P_H)E>_*.                (514.1)
```

Writing `(I-P_H)D=n_*/Q` and
`R_*=Q-(z-s)n_*` gives the scalar interpolation form

```text
deg R_*<=L,  R_*(s)=Q(s)=(s!)^s,
w_s=R_*(s-1)/((s-1)!)^(s+1).                       (514.2)
```

There is also an exact bordered-Gram determinant formula.  After clearing
denominators it is a ratio of integer determinants.  Its denominator is a
positive Gram determinant, but its numerator is a signed mixed-minor sum;
positive definiteness alone does not determine its sign.  Thus the rational
model has reduced the phase gate to one moving-polynomial value, but has not
yet proved the required lower bound.

```text
RATIONAL_MODEL_MARKED_ENDPOINT_PHASE                 PROVED
MOVING_POLYNOMIAL_PHASE_FORMULA                       PROVED
INTEGER_BORDERED_GRAM_FORMULA                         PROVED
PHASE_SIGN_OR_EXP_MINUS_o_S2_LOWER_BOUND              OPEN
```

## 515. The global Christoffel bridge is leading-order critical

For the growing-confluence Gram matrix, the evaluation kernel has the
positive partition-ratio identity

```text
K_s=b^tG^(-1)b=det(G+bb^t)/det(G)-1=Z_ext/Z,         (515.1)
```

where `Z` and `Z_ext` are sums of squares of confluent minors.  In the
initial-derivative-segment submodel, a multiplicity vector `m` contributes

```text
D_s(m)^2=product_j product_(r<m_j)(r!)^2
         product_(i<j)(j-i)^(2m_i m_j),
```

and forcing the external node multiplies this by
`product_j(s-j)^(2m_j)`.  Its continuous saddle is the same constrained
equilibrium problem that produced

```text
G_*=(3/4)log(3)-log(2)=0.1308120359411369... .
```

The resulting candidate is

```text
log sqrt(K_s(s,s))=G_* s^2+o(s^2).                  (515.2)
```

Numerics through `s=20` are consistent with this value.  This is not yet an
all-minor large-deviation theorem: arbitrary derivative subsets introduce
generalized Schur factors.  Nevertheless it changes the route assessment.
The multiplicity-polynomial decay and the global Cauchy loss appear to meet
at the same leading constant, so a proof based only on strict leading-order
separation is unlikely.  One needs a favorable subleading term or a signed
off-diagonal identity that avoids global Cauchy--Schwarz.

```text
CHRISTOFFEL_POSITIVE_PARTITION_RATIO                  PROVED
INITIAL_SEGMENT_EQUILIBRIUM_EXPONENT_G_STAR           DERIVED
FULL_CONFLUENT_MINOR_LDP_WITH_SCHUR_FACTORS           OPEN
GLOBAL_CAUCHY_STRICT_LEADING_MARGIN                   NOT_SUPPORTED
SUBLEADING_OR_SIGNED_TRANSFER                         OPEN_PRIMARY_PHASE_GATE
```

## 516. Prime-full layers close the `k=1` finite-place obstruction for all `s`

For the endpoint-normalized `k=1` row at layer `q`, let `g_(s,q)` be its
integer content after the natural fraction-free clearing.  If
`p^a<=q<p^(a+1)` and `p^a|q`, then the local coefficient formula and

```text
v_p binom(q,h)>=a-v_p(q-h)
```

show that every cleared coefficient is `p`-integral before the final content
is removed.  Indeed a coefficient of degree `m=s-j-1` loses at most `am`
from reciprocal distances, while its constant supply is at least
`a(s-1)` and `v_p(j!)<=j`; hence

```text
am+v_p(j!)<=a(s-1-j)+j<=a(s-1).
```

For each prime `p<=s-1`, choose `d=p^a` maximal with `d<=s-1` and

```text
q_p=floor((s-1)/d)d.
```

Then `floor(s/2)<=q_p<s`, `d<=q_p<pd`, and `p` does not divide
`g_(s,q_p)`.  Since no prime greater than `s-1` can occur,

```text
gcd_(floor(s/2)<=q<s) g_(s,q)=1                    (516.1)
```

for every `s>=3` (with `s=2` immediate).  Conversely, for every prime
`s/2<p<s`, all layers except `q=p` are divisible by `p`; therefore any
grade-one layer set must contain every such prime layer.  The number of
mandatory layers is asymptotic to `s/(2 log s)`.  This proves that bounded-
layer Bezout constructions cannot work, while leaving open whether the
structured many-layer Bezout vector has `o(s^2)` logarithmic height.
The support lower bound is not itself a height obstruction: the product of
the mandatory primes has logarithm
`theta(s)-theta(s/2)=(1/2+o(1))s=o(s^2)`.  The quadratic loss comes from
small-prime powers and whole-row amplification, not from the count of large
prime layers.

```text
K1_CROSS_LAYER_GCD_ONE_ALL_S                         PROVED
BOUNDED_LAYER_BEZOUT                                 IMPOSSIBLE_ASYMPTOTICALLY
SHORT_SIMULTANEOUS_MANY_LAYER_BEZOUT                 OPEN
FINITE_PLACE_GRADE_ONE_OBSTRUCTION                   CLOSED
SCHANUEL_PROVED                                      FALSE
```

## 517. Pascal transport gives an `s`-dimensional Schur gate, not total positivity

Applying node differences to the jet blocks gives

```text
C_(k,r)=Delta^k A_(0,r),
EGF(C_(k,r))=z^r(e^z-1)^k,
C_(k,r)[h]=k! S(h-r,k)/(h-r)! >=0.                 (517.1)
```

If `P` is the Pascal matrix, then

```text
A=C(P tensor I),
G=C(H tensor I)C^t,  H=PP^t,
Q=H^(-1),  Q_(k,l)=(-1)^(k+l) binom(k+l,k).        (517.2)
```

After the checkerboard sign change, `Q` is the symmetric Pascal kernel
`binom(k+l,k)=LL^t`; every leading Schur pivot equals one.  Reflection is an
explicit triangular involution preserving `Q`.  Separating the last node,
with `W=sum_(j<s-1)A_jA_j^t` and `U=A_(s-1)`, yields

```text
R=I+U^tW^(-1)U,  f=U^tW^(-1)b,
last-node control=R^(-1)f,
w_s=e_last^t R^(-1)f.                              (517.3)
```

Thus the phase question reduces exactly to an `s`-dimensional scalar Schur
comparison; the observed central-binomial inequality is equivalent to a
specific numerator-versus-Schur-denominator bound.

The tempting classical oscillation proof is false as stated.  The difference
matrix has a negative `2 x 2` minor, and already at `s=4` the Riccati inverse
violates checkerboard signs.  The transported metric and difference columns
cannot simultaneously be placed in one totally positive cone.

```text
SHIFT_PASCAL_EXACT_METRIC                            PROVED
TRIANGULAR_REFLECTION_ISOMETRY                       PROVED
S_DIMENSIONAL_RICCATI_SCHUR_REDUCTION                PROVED
DIFFERENCE_MATRIX_TOTAL_NONNEGATIVITY                 FALSE
RICCATI_INVERSE_CHECKERBOARD_SIGNS                    FALSE
CENTRAL_BINOMIAL_SCHUR_COMPARISON                     OPEN
```

## 518. Local valuation envelopes reach the quadratic threshold but not below it

The explicit local coordinates give, with `a=floor(log_p q)` and
`m=s-j-1`, the all-`s` bounds

```text
v_p(g_(s,q))<=B_p(s,q)<=U_p(s,q),                   (518.1)
B_p=max_(h,j)[a m+v_p(j!)-s v_p binom(q,h)
             -(s-1)v_p(q-h)]_+,
U_p=max_j[a(s-1-j)+v_p(j!)].
```

On every prime-full layer the sharper envelope `B_p` vanishes term by term.
The estimate can be sharp away from those layers: for example
`v_5(g_(12,6))=B_5=U_5=11`.  Summing over primes yields

```text
log g_(s,q)<=(s-1)psi(q)+log((s-1)!),
log lcm_(floor(s/2)<=q<s) g_(s,q)
 <=(s-1)psi(s-1)+log((s-1)!)=(1+o(1))s^2.          (518.2)
```

Thus the local-coordinate method improves separate transition clearing from
`Theta(s^2 log s)` to the critical quadratic scale, but does not prove the
required little-`o(s^2)` bound.  A balanced product tree changes algorithmic
depth, not the set of Bezout solutions.  Gcd one alone cannot force short
coefficients, as the coprime pair `(2^A+1,2^(A+1))` already forces a Bezout
coefficient of size at least `2^(A-1)`.

More importantly, short scalar coefficients would still not control the
whole primitive rows, whose nonendpoint coordinates may themselves have
quadratic height.  The needed theorem is a **prime-full convolution Bezout
lemma**: combine the unnormalized adjacent-layer arrays fraction-free and
prove directly that the endpoint-one vector has whole-row logarithmic norm
`o(s^2)`.

```text
K1_LOCAL_VALUATION_ENVELOPE                          PROVED
SCALAR_CRT_LOG_MODULUS_O_S2                          PROVED
SCALAR_CRT_LOG_MODULUS_LITTLE_O_S2                   NOT_PROVED
PRODUCT_TREE_ALONE_IMPLIES_SHORT_BEZOUT               FALSE
WHOLE_ROW_PRIME_FULL_CONVOLUTION_BEZOUT               OPEN_PRIMARY_GATE
```

## 519. Arbitrary derivative sectors require an energy--entropy theorem

Fix node multiplicities `m` and let `D_m^0` be the initial-segment
confluent determinant.  For every derivative-order pattern `R` with those
multiplicities, put `Phi_R=D_R/D_m^0` and
`Q_m=sum_R Phi_R^2`.  Then the full and initial-sector partition functions
satisfy exactly

```text
Z_s=sum_m (D_m^0)^2 Q_m,       Z_s^0=sum_m(D_m^0)^2,
1<=Z_s/Z_s^0<=max_m Q_m,                                  (519.1)
-log max_m Q_m <= log(K_s/K_s^0)
                 <= log max_m Q_(m,ext).                   (519.2)
```

Sunko's arbitrary Vandermonde-derivative decoding gives finite signed
Laplace/Schur expansions, but not the required uniform estimate.  If
`e(R)=sum_(j,a)(r_(j,a)-a)`, then

```text
Phi_R(t x)=t^(-e(R)) Phi_R(x),                            (519.3)
```

so these collision quotients are generally rational of negative degree,
not positive Schur polynomials.  Exact `s=3` enumeration finds negative and
nonintegral factors and `max|Phi|=12` in the base sector.  Hence neither
Schur positivity nor `|Phi|<=1` is available.

There are
`binom(s^2,floor(s^2/2))=exp((log 2)s^2+O(log s))`
derivative subsets.  Even a pointwise `exp(o(s^2))` factor bound would not
beat this entropy.  Proving the candidate Christoffel exponent therefore
requires a gap-excess energy penalty, an exact squared-factor generating
identity, or a joint large-deviation theorem for multiplicities and
derivative patterns.

```text
FULL_TO_INITIAL_SECTOR_PARTITION_COMPARISON           PROVED
ARBITRARY_COLLISION_FACTORS_POSITIVE_SCHUR             FALSE
POINTWISE_SUBQUADRATIC_FACTOR_BOUND_SUFFICES            FALSE
GAP_EXCESS_ENERGY_VERSUS_ENTROPY                       OPEN
FULL_CHRISTOFFEL_EXPONENT_EQUALS_G_STAR                CANDIDATE_NOT_PROVED
```

## 520. The height gate is a monic-contact problem on the exponential formal curve

**Status correction (Section 529).** The exact reformulation below remains
valid, but its final open gate is now resolved negatively: the full square
has a proved `0.1s^2-O(s log s)` normalized-height lower bound.

Put `y=e^z-1` and `P_s=1`.  The inverse integral binomial transforms

```text
B_k=sum_(j=k)^s binom(j,k)P_j,
P_j=sum_(k=j)^s (-1)^(k-j)binom(k,j)B_k             (520.1)
```

identify the anchored type-I target exactly with

```text
F(z,y)=y^s+sum_(k<s)B_k(z)y^k,
F(z,e^z-1)=O(z^N),  N=floor(s^2/2),  deg B_k<s.      (520.2)
```

Both directions preserve integrality and monicity and distort logarithmic
height by at most `s log 2+O(log s)`.  Thus they preserve the required
`o(s^2)` class.  The contact matrix in the basis `z^r y^k` is integral:

```text
d^h/dz^h [z^r(e^z-1)^k]_(z=0)=(h)_r k! S(h-r,k).    (520.3)
```

This is the common framework for Pascal transport, finite differences,
Kawashima layers, and local Newton coordinates.

```text
INTEGRAL_MONIC_FORMAL_GROUP_REFORMULATION             PROVED
LOG_HEIGHT_EQUIVALENCE_AT_o_S2                        PROVED
SHORT_MONIC_HIGH_CONTACT_POLYNOMIAL                   IMPOSSIBLE_IN_THIS_SQUARE
```

## 521. p-typical Witt--Newton coordinates close the local jet conversion

For `p|q`, the strict coordinate pair

```text
T_q=(exp(qD)-1)/q=sum_(n>=1)q^(n-1)D^n/n!,
D=log(1+qT_q)/q=sum_(n>=1)(-1)^(n+1)q^(n-1)T_q^n/n  (521.1)
```

has coefficients in `Z_p` in both directions.  Every finite derivative-jet
module is therefore unitriangularly isomorphic over `Z_p` to the divided
`q`-difference-jet module.  This consumes no local Smith content.

It is not a global height theorem: inverse coefficients can have logarithmic
size `Theta(s log s)`, and different primes require different steps.  The
remaining theorem must combine the local coordinates inside one
fraction-free recurrence before Archimedean expansion.

```text
P_TYPICAL_DERIVATIVE_DIFFERENCE_AUTOMORPHISM          PROVED
FINITE_JET_ZP_UNIMODULARITY                           PROVED
PRIME_ADAPTIVE_ARCHIMEDEAN_GLUE                       OPEN
```

## 522. Natural q-layer convolution does not lower the whole-row top band

The last Kawashima channel has

```text
[t^(s-1)]S_(s,q,s-1)=-q^s/(s-1)!.                   (522.1)
```

Hence no available pure forward difference in `q` lowers every nonendpoint
channel.  Although the new-root skeleton satisfies
`tB_(q+1)-(1+t)B_q=0`, its whole-row residual retains

```text
[t^s]R_(s,q,s-1)=-((q+1)^s-q^s)/(s-1)! !=0.         (522.2)
```

Exact full-rank scans through `s=12` show that arbitrary rational affine
weights on the admissible layers cannot cancel even one common top band;
binomial extrapolation is also taller than the best single row.  The all-`s`
affine claim reduces to strict positivity of a nested complete-homogeneous
determinant and remains conjectural.  A viable recurrence must therefore use
channel-dependent matrix weights or nonlinear fraction-free reductions.

```text
PURE_Q_DIFFERENCE_WHOLE_ROW_DEGREE_DROP               IMPOSSIBLE_ALL_S
AFFINE_COMMON_TOP_BAND_CANCELLATION_S3_TO_S12         FALSE_EXACTLY
AFFINE_OBSTRUCTION_ALL_S                              CONJECTURAL_REDUCTION
MATRIX_WEIGHTED_MARKED_RECURRENCE                     OPEN
```

## 523. The Riccati numerator is an oriented-minor pairing

Writing `R=[[M,c],[c^t,d]]`, `f=(g,gamma)` and
`B=[[M,g],[c^t,gamma]]`, one has

```text
n_s=gamma-c^tM^(-1)g=det(B)/det(M),
w_s=det(B)/det(R),                                    (523.1)
det(W)det(B)=sum_(|J|=N-1)det[A_J,b]det[A_J,a_*].    (523.2)
```

The final identity is a mixed Plucker pairing, not an unsigned LGV sum: its
full census has negative terms already at `s=3`.  Natural reflection gives
no opposite pairs through `s=4`, and `B` has negative proper contiguous
minors throughout `3<=s<=10`; ordinary total-positive Dodgson induction is
therefore unavailable.  Positivity and the central-binomial bound remain
finite exact evidence through `s=10`, not an all-`s` theorem.

```text
RICCATI_SCALAR_DETERMINANT_RATIO                      PROVED
MIXED_PLUCKER_PAIRING                                 PROVED
UNSIGNED_LGV_OR_TOTAL_POSITIVITY                      FALSE_AS_STATED
ALL_S_SCALAR_NUMERATOR_POSITIVITY                     OPEN
```

## 524. The corrected critical Cauchy bridge opens in the wrong direction

For `C_K=log sqrt(K_s)-G_*s^2`, full Christoffel calculations through `s=20`
give bounded-looking negative oscillations.  A corrected no-hole equilibrium
quantization gives `C_rho=-log rho_s-G_*s^2<0` for every tested `8<=s<=24`
and three sub-grid phases.  On common even sizes,
`C_K-C_rho=log(sqrt(K_s)rho_s)` is positive and appears to grow on an
`s log s` scale.  Thus this particular critical Cauchy bridge numerically
fails rather than closes.

Rigour currently gives only an unsigned `O(s log s)` jet window, including
an explicit saturated-edge factorial term.  A full-minor boundary free-energy
expansion and signed jet expansion are open, so this is not yet an asymptotic
impossibility theorem.

```text
CORRECTED_CRITICAL_PROFILE_BRIDGE_S8_TO_S24           FAILS_NUMERICALLY
UNSIGNED_JET_SUBLEADING_WINDOW                        O_S_LOG_S
FULL_MINOR_BOUNDARY_FREE_ENERGY                       OPEN
CRITICAL_CAUCHY_BRIDGE_CLOSURE                        NOT_SUPPORTED
SCHANUEL_PROVED                                       FALSE
```
