# RH Lean audit III.4: smooth-vector and multiplicity-one inputs

## Scope

This ledger follows the directory-external inputs passed by
`JacquetShalikaRigidity.lean` to `rsPole_of_inputs`. It is intentionally kept
separate from the now-complete 67-file Rankin--Selberg implementation audit.

All 41 Lean files in the `SmoothVectorEstimates` directory have now been
read in full.  This closes the directory-local audit only; imported targets
outside the directory remain subject to the open-input rules below.

## Aggregator

`ConvergenceEntriesGeneralLinearHolds.lean` has been read in full. It is a
dependency assembler: every `S*` and `G*` contract supplied to the pole
theorem is assigned from a named theorem imported from the
`SmoothVectorEstimates` directory. It contains no axiom declaration and no
placeholder proof.

The assembler exposes the exact chain from Lie-algebra smoothness, local
averaging, mirabolic induction, and lattice control through Whittaker
factorization, local uniqueness, finite-part extraction, and normalized
multiplicity one. Its thin assignments must not be counted as audits of the
imported theorem bodies.

## Implementations read

`LieAlgebraAction.lean` proves the Lie-algebra smoothness contract rather
than postulating it.  Matrix left multiplication is packaged as a continuous
linear map, its inverse is constructed on the unit chart, and the derivative
at the identity is transported to every invertible chart point.  The
derivative is expanded in a finite matrix basis; induction on the
differentiability order then proves that every orbit map is `C^infinity`.

`AdelicCharacterCondition.lean` constructs the standard adelic additive
character. It obtains a standard character, proves the almost-all finite
conductor condition, then uses a local uniformizer to produce a witness of
nontriviality at each relevant place. This is a proof of the
`StandardCharacterExists` contract, not an assumed character.

`InductionG11.lean` proves mirabolic Fourier uniqueness. At each rank it
regards the next unipotent column as a compact adelic vector quotient. The
zero coefficient vanishes by cuspidality; every nonzero coefficient is moved
to the last row by a rational mirabolic matrix and vanishes by the inductive
hypothesis. Fourier uniqueness then kills the function on that column, and
the rank induction terminates at `m = 0`.

`WhittakerFunctional.lean` constructs the `G5` Whittaker functional.  It
first bounds compact-quotient averages by a uniform sup norm, propagates the
bound through the recursive column transforms, and makes the good-function
space into a normed subspace stable under addition, scalar multiplication,
and right translation.  A continuous functional on that subspace is then
extended without increasing its norm; recursive Whittaker nonvanishing and
the last-coordinate character identity supply the required covariance and
nonzero clauses.

`PositiveMatrixBlocks.lean` proves the mirabolic-column block contract by
explicit finite-matrix algebra.  It calculates the sparse positive matrix
entries and left/right products, performs the elementary block elimination,
and proves subgroup closure and the conjugation formula entry by entry.

`CornerGLContinuity.lean` proves the basic adelic `GL` setup used as `G0`.
It establishes extensionality through all finite local projections, proves
that factors supported at distinct finite places commute, reconstructs a
finite-support element as an infinite factor times a finite product, and
checks the required infinite, finite, and corner embeddings are continuous.

`AveragingProjection.lean` defines the desired automorphic/good-function
subspace directly.  Additivity, scalar closure, and right-translation
stability follow from normalized compact-quotient averages.  Closedness is
proved by expressing rational invariance, character covariance, and all
cuspidal vanishing equations as intersections of closed equalizers.

`HeckeOperatorOfAutomorphic.lean` is a bridge, but its target
`HeckeEigenfunctionsClosed.lean` has also been read.  That proof realizes
each Hecke operator as a finite coset sum of right translations, constructs
the simultaneous fixed-vector/Satake-eigenvalue space as a common kernel of
continuous operators, proves that common kernel closed, and establishes its
stability from commutation with the relevant right translations.

`CharacterNondegenerate.lean` restricts the standard adelic character to
the infinite adeles and proves nondegeneracy using its rational annihilator
description plus a finite-place projection contradiction.  It then combines
the archimedean mirabolic step with Whittaker covariance and invariant closed
subspaces to implement the infinite-place induction contract `G6`.

`InfiniteFiniteFactorization.lean` iterates `G6` from rank zero through the
infinite rank parameter, iterates `G7` at each finite place by function
updates, and uses finite-set induction to combine these into the full
placewise Fourier-induction contract.

`FiniteInfinitePlaceProduct.lean` proves Hecke-character rigidity.  Outside
a finite exceptional set local triviality follows from the uniformizer
value; weak approximation makes the rational units dense in the product of
the remaining finite and all infinite components.  Continuity extends the
global product rule to every component, forcing the character to be one.

`WeilJacquetShalikaLaw.lean` constructs a local Whittaker model from
functions satisfying upper-unipotent covariance, transports the global
Whittaker law to a finite place, and proves local vanishing by placing the
global function in that model and invoking the imported local uniqueness
contracts.  Those local uniqueness implementations are deeper dependencies
and remain open below this ledger level.

`SameSatTwist.lean` identifies a central character value with the product of
Satake parameters using the top Hecke operator.  Almost-everywhere equal
Satake data therefore forces equal central characters; a common normalizing
twist reduces the general multiplicity-one statement to the normalized one.

`BoundedInvariantL2.lean` sends bounded continuous left-invariant functions
to the finite-volume quotient `L2` space and bounds the `L2` distance by the
sup-norm distance times the quotient-volume factor.  This makes the inverse
image of a closed invariant `L2` subspace a closed, right-translation-stable
subspace of bounded continuous functions.

`GeneralLinearEntryConvergence.lean` proves the restricted-product
convergence needed to pass from finitely many local corrections to a global
adelic matrix.  It corrects one finite place at a time while preserving a
zero, then proves convergence of both the matrix and inverse entries; the
continuity of the target function transfers the zero to the limiting global
element.

`SmoothVectorOrbit.lean` combines local Whittaker uniqueness with the
placewise-to-outside-a-finite-set convergence theorem.  A right translate
with nonzero Whittaker value is normalized to value one; scalar stability
preserves both smoothness and spherical properties, producing the vector
required by `G8`.

`PSmoNorm.lean` reduces normalized multiplicity one to intersection theory
for irreducible closed invariant `L2` subspaces.  Nontrivial intersection
and irreducibility force both subspaces to equal their meet, after which the
uniqueness of the finite-part realization identifies the cusp subspaces.

`MeetOf.lean` is a thin bridge, and its target `MeetOfSteps.lean` has now
been read.  The target intersects the closed good-function, automorphic,
`L2`, and Satake conditions; chooses common almost-everywhere Satake data;
normalizes nonzero Whittaker vectors on both sides; and applies the full
infinite/finite Fourier induction.  Equality of the resulting Whittaker
functions, followed by Whittaker-vanishing injectivity, produces one common
nonzero `L2` vector and hence a nontrivial meet.

`FinitePartOfMeet.lean` is also a bridge, and its target
`MemOfToL2MemIrreducible.lean` has been read.  It extracts an irreducible
subrepresentation from the closed cuspidal `L2` realization, proves Lie and
finite-compact stability, and combines compact-open averaging, finite
dimensional archimedean `K`-types, orthogonal projection, and smooth-module
irreducibility to lift `L2` membership back to the original cusp module.
The two irreducible smooth modules then coincide, yielding the finite-part
realization required by `CuspidalIrreducibleSubrep`.

`GoodInverseDenseRange.lean` proves adelic weak approximation for general
linear groups.  It first shows matrix inversion is continuous on the unit
locus of finite products of local fields, upgrades dense scalar maps to
dense maps on `GL`, builds explicit projection/section maps between adeles
and a selected finite-place-plus-infinite product, and finally corrects an
arbitrary adelic matrix by a rational matrix while fixing the prescribed
local components.

`SmoothVectorsIntertwiner.lean` proves `S2`.  It works on the open unit
matrix chart, identifies translated orbit maps with linear left/right
multiplication, and uses the chain rule to preserve smoothness under the
representation and every equivariant continuous linear map.  Differentiating
the translated orbit identity also constructs the derived action and proves
that each derivative vector is smooth.

`FourierIntegralBound.lean` proves `S4`.  Nondegeneracy embeds the finite
dimensional space anti-Lipschitzly into finitely many pairing coordinates;
standard iterated-derivative Fourier estimates give coordinatewise rapid
decay, and elementary norm/power inequalities convert those estimates into
uniform polynomial decay in the original norm.

`HaarPairing.lean` proves `S5`.  A nondegenerate real bilinear pairing is
factored through two continuous linear equivalences with Euclidean space.
Both transported Haar measures differ from Euclidean volume by nonzero
scalars, so Euclidean Fourier inversion supplies the desired inversion
formula with their product as normalization constant.

`ExistsLogarithmLinear.lean` proves `S8`.  A nowhere-zero continuous additive
character is lifted uniquely through the exponential covering map.  Covering
uniqueness forces the lift to be additive; continuity makes it real-linear,
and the unit-norm hypothesis kills its real part, leaving the required
imaginary linear phase.

`UnitChartOperator.lean` proves the analytic `S1 -> S3` step.  It obtains a
uniform inverse bound on a small unit-matrix ball from a geometric series,
shows polynomially bounded representation operators preserve rapid decay,
and closes rapid families under polynomial weights.  For the parameterized
Haar integral it constructs the pointwise Frechet derivative in a finite
matrix basis, derives one integrable dominating function uniformly on the
unit ball, and applies differentiation under the integral.  The resulting
derivatives remain in the generated rapid family, so the integral vector is
smooth by `S1`.

`ConjugationOnUnits.lean` proves `S2 + S4 -> S6`.  Compactly supported
cutoffs extend unit-chart smoothness by zero outside the chart.  The proof
differentiates conjugated orbit maps, expands the conjugated derivative in a
finite Lie-algebra basis, and differentiates the parameterized Fourier
integral through a convolution theorem.  Rapid decay from `S4` controls the
result, and span induction packages the Fourier generators into a rapid
family closed under all derived directions.

`InverseDerivativeContinuity.lean` proves `S1 -> G1`.  It bounds first and
second Lie derivatives of a normalized cusp form, controls matrix inversion
near the identity, and derives a uniform first-order remainder estimate for
the adelic chart.  This establishes the Frechet derivative of the bounded
continuous orbit map in sup norm; `S1` then upgrades it to a smooth vector,
while the original open stabilizer supplies every requested finite level.

`LatticeLastEntry.lean` proves `MirabolicColumnBlock -> S9`.  It constructs
compact open valuation lattices and their finite quotients, bounds the
annihilator of a nontrivial additive character, and proves cancellation of a
nontrivial character over the finite quotient.  An explicit row-replacement
matrix reduces a block element to the mirabolic subgroup.  The resulting
finite averaging operator either lies in the annihilator case and factors
through that reduction, or vanishes by finite-character cancellation (with
a separate stabilizer argument for the remaining case).

`CornerBlockIndex.lean` assembles `S7` from `S2`, `S3`, `S5`, `S6`, `S8`,
and the block algebra.  A smooth compactly supported cutoff in explicit
corner coordinates is Fourier transformed; Haar-pairing inversion recovers
the required functional value.  The unit-chart integration theorem supplies
a smooth reconstructed vector, and the conjugation/Fourier rapid family
keeps it inside every relevant closed invariant subspace.

`UnipotentCharacter.lean` proves the finite-place induction `G7`.  It embeds
the local additive character into the adeles, applies the `S9` finite
averaging operator simultaneously to both vectors, and checks smoothness,
level, and subspace membership term by term.  Local block decomposition and
Whittaker covariance reduce the next-rank identity to the previous rank,
with the zero multiplier handled separately.

`MirrorMap.lean` proves Whittaker-vanishing injectivity from the local
uniqueness and weak-approximation inputs.  Vanishing is first propagated to
all finite-place corrections, then mirabolic Fourier uniqueness turns
Whittaker vanishing into function vanishing on the mirabolic locus.  Rational
left invariance and density of rationally corrected mirabolic elements let
continuity extend that zero to the whole adelic general linear group.

`PsiDeterminantFlag.lean` is the final short conversion from `Smo` to the
published cuspidal multiplicity-one statement.  It uses an external theorem
that local components are eventually Satake and converts equality of the
cusp subspaces into equality of their underlying modules.  The external
eventual-Satake theorem remains a downstream audit target.

The eventual-Satake target has now been followed through
`CuspidalGLLocalComponentsEventuallySatakeStatement.lean`,
`CuspidalGLLocalComponentsEventuallySatake.lean`, and
`ExistsHasSatGLLocRep.lean` into
`HasSatakeGLOfIsSatVecGL.lean`.  The chain first obtains a spherical,
admissible irreducible local component.  On its nonzero finite-dimensional
`K_v`-fixed space the commuting Hecke algebra acts by scalars; the `T_j`
scalar values determine a multiset of Satake parameters, independently of
the chosen uniformizer.  Equality of all spherical Hecke eigenvalues then
realizes the representation as a subquotient of the matching principal
series and transports the parameters back to the original local component.
The deepest Cartan, Hecke-commutativity, and Satake-transform theorems invoked
there remain cross-directory audit targets.

The three immediate theorem bridges used by that construction have now been
followed into their implementations rather than merely checked at their
`Statement` files.  `CommutativeHeckeActsByScalarOnFixedVectors.lean` first
chooses an eigenvector for one Hecke operator on the nonzero finite-dimensional
fixed space.  Commutativity with the double-coset operators propagates the
same eigenvalue to the idempotent projections of every group translate; the
cyclicity supplied by irreducibility then propagates it to every fixed vector.
The zero fixed-space case is handled separately.  Thus this step assumes, but
does not hide, compactness, commensuration, finite dimensionality, smooth
irreducibility, and commutativity of convolution.

`ExistsMultisetSatakeEigenvalueEq.lean` is an explicit algebraic-closure
argument.  It builds the monic polynomial whose coefficients are the requested
normalized elementary symmetric functions, takes its multiset of complex
roots, proves the roots are nonzero from the nonzero constant term, and turns
them into units.  Vieta's formula and cancellation of the nonzero residue-field
cardinality power then give the desired `satEig` values.  This closes the
parameter-reconstruction step without an additional representation-theoretic
existence assumption.

`IsSubquotientOfSameSphericalHeckeEigenvalues.lean` has also been read in full.
It rewrites double-coset Hecke action as a nonzero coset count times the compact
idempotent projection, extends the paired projection identities from group
elements to the full monoid algebra, and uses irreducibility to show that the
common projection kernel subrepresentation is bottom.  This yields an explicit
kernel inclusion between the two orbit maps and hence a surjective intertwiner
from the target orbit subrepresentation onto the irreducible source.  The
principal-series application is therefore backed by a concrete subquotient
construction; the remaining burden is in the spherical Hecke eigenvalue
formula, convolution commutativity, compact idempotent machinery, and the
local structural theorems that supply their hypotheses.

The general-linear convolution-commutativity branch has now been followed
through `KpqSubgroupCompact.lean` and `Ecompose.lean` into `Heckecomm.lean`
and `Cartan.lean`.  `Heckecomm.lean` proves a Gelfand-pair criterion from an
involutive anti-automorphism preserving the compact subgroup and each double
coset.  For `GL_n` that anti-automorphism is transpose.  Cartan decomposition
makes the transpose of every element lie in its original integral double
coset, so a change of right-coset variables reverses convolution.  Thus
`Final.HeckeCommGL` is not primitive: it is the transpose/Gelfand argument
applied to the formalized Cartan theorem.

`Cartan.lean` itself has been read in full.  Its existence proof derives Smith
normal form for an injective matrix over the principal ideal ring of integers,
separates unit diagonal factors by valuation, sorts the exponent tuple with
integral permutation matrices, and clears a common denominator.  Its
uniqueness proof compares matrix entries by valuation and uses a determinant
pigeonhole argument to rule out the first unequal exponent.  The adic theorem
then instantiates these generic lemmas with the completed valuation ring and a
uniformizer.  The remaining foundational load here lies in Mathlib's Smith
normal form, the local ring/PID instances, and the denominator lemma, not in an
opaque Cartan assumption inside this project.

The spherical-function existence used to realize the reconstructed parameters
has also been followed through `Spherical.lean` and `SphericalA.lean`.  The
proof performs explicit integral column operations, chosen by maximal
valuation pivots, to obtain an upper-triangular-times-integral Iwasawa
factorization.  It defines the spherical function from the upper-triangular
diagonal character, proves independence of the factorization by showing the
transition factor is both upper triangular and integral, proves right
integral invariance and the prescribed Borel character law, normalizes at the
identity, and proves uniqueness from Iwasawa decomposition.  Consequently
`Final.SphericalExists` is likewise a proved construction rather than a bare
existence postulate.

The compact averaging idempotent has now been traced to
`NonemptyEquivOfRangeEq.lean` and its use in
`IsIdempotentElemCharIdem.lean`.  For a smooth vector, its stabilizer inside a
compact subgroup is open; compactness makes the quotient finite, and passing
to the normal core supplies a finite-index normal stabilizer.  Finite coset
averaging then proves that the fixed subspace is complementary to the span of
the differences `pi(h)v - v`.  The map `idem` is the resulting algebraic
projection.  The file proves that it lands in the fixed space, is the identity
there, is invariant under translating its input by the compact subgroup, and
equals the normalized finite coset sum whenever the input has a finite-index
stabilizer.  Hence the idempotent identities used in the Hecke arguments are
fully reduced to smoothness, compactness, finite quotient reindexing, and
linear-complement projection.

The `T_j` generation and eigenvalue branch has now been followed through
`SphericalHeckeValuesSameParameters.lean` and
`ElementaryDivisorsMulMinusculeTopTerm.lean`.  Cartan double cosets are
classified by antitone integer exponent tuples.  The proof generates every
nonnegative tuple from the minuscule `T_j` double cosets by strong induction on
the tuple's sum and then on its sum of squares.  In a convolution with a
minuscule coset, valuation bounds on every matrix minor imply that the new
Cartan tuple either is the required top term or has the same sum and strictly
smaller square sum.  The strict alternative is obtained from tail-sum
majorization and an Abel-summation inequality.  Central uniform shifts then
extend generation from nonnegative tuples to all integer tuples.  This is the
precise reason the finitely many `T_j` eigenvalues determine the whole
spherical Hecke character.

`Final.SatakeTj` has now been traced through `Ecompose.lean`, `Satake.lean`,
`SatakeComb.lean`, `SatakeMat.lean`, `SatakeRes.lean`, `Tjcosets.lean`,
`TjcosetsLoc.lean`, and `TjcosetsFF.lean`.  The proof constructs explicit
upper-triangular representatives indexed by a size-`j` subset and residue
parameters, proves their right-cosets are distinct using matrix entries modulo
the uniformizer, and proves they exhaust the `T_j` double coset by matching a
finite count.  That count reduces the local stabilizer to a finite-field
parabolic and counts independent frames; a q-binomial identity converts it to
the subset sum weighted by inversion number.  Evaluating the spherical
character on these representatives and simplifying the exponent gives the
normalized elementary symmetric polynomial `satEig`.  Uniqueness of the
spherical function then promotes equality at the identity to the full Hecke
eigenfunction equation.

The local arithmetic support for this count has also been read in
`GlintPrincRelIndexNeZero.lean`: density/approximation identifies the residue
field and its cardinality with `qV`; integral matrices reduce surjectively to
the finite residue-field general linear group; denominator clearing and a
principal-congruence subgroup prove commensuration of the integral subgroup.
No project-local opaque Satake-transform or coset-count assertion remains at
this layer.

`RowS.lean`, `BlockIndexEqCornerIff.lean`, `IntegralMem.lean`, and
`BlkUInvVal.lean` form the explicit coordinate support for `S7`.  They define
the corner row and inverse row, prove the two row-replacement matrices are
mutual inverses, reduce the corrected block to a mirabolic element, establish
smoothness after compact cutoff, show closed subspaces contain the relevant
Bochner integrals, and prove nondegeneracy of the coordinate pairing.

`MirabolicColumnBlock.lean` has been read as the contract source.  It defines
the unit-chart orbit, smooth vectors, rapid families, polynomial growth,
Fourier transform, the nine `S*` interfaces, and the complete finite block
algebra interface.  Checking this file fixes the exact quantifier strength
of the implementations above; it does not itself assert any of the `S*`
contracts.

`SmoothVectorsRegularRepresentation.lean` is a thin bridge, and its target
`RtMulApply.lean` has now been read.  The target factors an adelic translate
into its infinite component and a finite-kernel component.  Commutation with
the infinite action and conjugation of local stabilizers show that right
translation preserves both archimedean smoothness and every finite level;
zero, addition, and scalar closure are checked directly.

`AlmostEverywhereSphericalOfG1.lean` is a thin bridge, and its target
`SphericalAlmostEverywhereOfBounded.lean` has now been read.  It uses `G1`
to build an intertwining linear map from the cusp module into bounded
continuous functions, then transports any supplied Satake vector through
that map at every place where the original cusp vector is `K_v`-fixed.

`EventuallyMemFixed.lean` and its target support
`ExistsFixedOfMemISup.lean` have also been read.  The former derives
almost-everywhere `K_v`-fixedness directly from the global open stabilizer.
The latter proves that integral local matrices eventually lie in that
stabilizer, shows the ranges of all local-component intertwiners span the
irreducible cusp module, and uses a finite-subsum/irreducibility argument to
extract a nonzero fixed vector in every local irreducible component.  This
closes the bridge: `AlmostEverywhereSpherical` quantifies over any `B` for
which `HasSat w B` is already supplied; it does not assert existence of such
a `B` at this point.

`IsSatVecUOfIsSphericalU.lean` has additionally been read to verify this
contract boundary.  It defines `HasSatGL` and `IsSatVecGL`, proves parameter
uniqueness and functorial transport through intertwiners, and checks the
Hecke eigenvalue formula in the principal-series spherical model.

## Open inputs

1. Continue through the remaining general-linear and unitary local structural
   inputs imported by `HasSatakeGLOfIsSatVecGL.lean`; the general-linear
   Cartan/commutativity/Iwasawa/idempotent/`T_j`/Satake-value chain is now
   closed down to Mathlib and the separately audited approximation lemma.
2. Continue the same external-input audit for the other RH branches already
   identified in the top-chain ledger; completion of this directory is not
   completion of the global import closure.
3. Reconcile every declaration with the exact axiom and proof-term output
   after `Main` completes its pinned build.
