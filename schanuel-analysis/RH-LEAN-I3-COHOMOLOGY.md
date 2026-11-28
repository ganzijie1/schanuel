# RH Lean audit: cohomological inputs to `CountV`

## Scope and status

This ledger covers the six cohomological fields passed to
`countV_of_finiteness_duality_euler_host` through `hH.litN.coh`:

| field | proposition | constructor used in the top route | status |
|---|---|---|---|
| `lf` | `LocalFiniteness` | `GlobalTheory.Laid.locfin_holds` | source proof chain closed |
| `lt` | `LocalTateDuality` | `GlobalTheory.LocalDualityAll.localTateDuality` | source proof chain closed |
| `le` | `LocalEulerChar` | `GlobalTheory.Laid.loceuler_holds` | source proof chain closed |
| `gf` | `GlobalFiniteness` | `PositivityTheory.Lit1.GF.globalFiniteness` | source proof chain closed |
| `ge` | `GlobalEulerChar` | `PositivityTheory.Lit1.GEN.globalEulerChar_full` | source proof chain closed |
| `pt` | `PoitouTateNormalised` | `PositivityTheory.Lit1.PTN.poitouTateNormalised_holds` | source proof chain closed |

Although these propositions are transported as record projections, their
record is constructed by `literature_cohomology` from named Lean proofs.  None
of the six is a projection of the three-field `OpenLiteratureStatements`
record.  Record transport and open assumptions must therefore be tracked
separately.

The indexed local import closures have the following source sizes.  They
overlap substantially and are not counts of distinct load-bearing proof-term
constants:

| root | modules | lines |
|---|---:|---:|
| global Euler characteristic | 945 | 179,360 |
| global finiteness | 633 | 117,607 |
| local Euler characteristic | 883 | 155,952 |
| local finiteness | 803 | 143,215 |
| local Tate duality | 797 | 142,457 |
| normalised Poitou--Tate | 1,915 | 348,418 |

## Direct proof routes

### Local Tate duality

`LocalDualityAll.localTateDuality` chooses a rational prime below the given
number-field place, constructs a finite extension of `Q_p` inside
`PadicAlgCl p`, and gives a bicontinuous group equivalence between the local
decomposition group and its absolute Galois group.  It proves that the two
cyclotomic characters agree by evaluating them on a primitive root of unity.
The theorem `tate_p` obtains all four cup-product bijectivity clauses from the
local Tate core for roots of unity.  Finally
`dualityClauses_of_mulEquiv` transports those clauses back across the group
equivalence.

Open descendants: the local-field bridge and bicontinuity, finiteness of local
cohomology, the roots-of-unity model, the local Tate core, and the transport
theorem.

The decomposition-group/local-field bridge has now been read one layer
deeper.  The two top-level `Statement` theorems are aliases of proved
theorems, not new hypotheses.  `PlaceBridge.exists_embedding` first embeds an
algebraic closure of the number field into `PadicAlgCl p` and conjugates the
induced valuation subring to the selected place.  The proof identifies the
prime below both valuations and uses equivalence of valuation subrings over
that place.  `denseRange_embedding` approximates the minimal polynomial of an
arbitrary p-adic algebraic element by a rational polynomial and then
approximates one of its roots.

`PlaceBridge.exists_mulEquiv` restricts local Galois automorphisms across this
dense embedding, proves injectivity by equality on a dense range, and proves
surjectivity by extending norm-preserving embeddings to `PadicAlgCl p`.
Continuity is checked at the identity with Krull-topology stabilizers; compact
source and Hausdorff target then give continuity of the inverse.
`fixingSubgroupEquiv_bicontinuous` independently verifies that the usual
fixing-subgroup equivalence is bicontinuous by comparing finite intermediate
fields in the two Krull neighborhood bases.

`DecInertia.inertiaK_iff_mem_Ine` proves the inertia correspondence rather
than postulating it.  In one direction it maps the pointwise unit-ball
condition into the closure defining local inertia.  In the other it uses
density to approximate an arbitrary unit-ball element and ultrametric bounds
to transfer the global inertia condition.  Finally,
`DecLocal.exists_mulEquiv_cyc` proves compatibility of global and local
cyclotomic characters by evaluating both on the same primitive root of unity
and using injectivity of its powers.

Still open below this bridge: the valuation-subring conjugacy theorem,
extension/restriction facts for algebraic closures, Krull-topology library
lemmas, and the local Tate core itself.  Thus the local Tate row remains open.

The valuation-subring conjugacy input has subsequently been closed to its
Mathlib construction.  `ReciprocityTheory.Gal.exists_smul_eq_of_over` encodes
a valuation subring by the prime ideal below it in the integral closure,
applies transitivity on primes with the same contraction, and recovers
equality of valuation subrings from the strict-valuation test on integral
elements.  Its denominator lemma is proved with an invertible fractional
ideal, not assumed.

The transitivity theorem
`Algebra.IsInvariant.exists_smul_of_under_eq_of_profinite` first solves the
problem in every finite quotient by an open normal subgroup.  It then obtains
a compatible section of the resulting finite cofiltered system and uses the
inverse-limit presentation of a profinite group to reconstruct the desired
global element.  Existence of a valuation subring dominating a local subring
is likewise proved in Mathlib: Zorn's lemma produces a maximal local subring,
and maximal local subrings are shown to be valuation rings.  These are
classical choice/Zorn and profinite inverse-limit dependencies, but not
unproved axioms specific to the RH development.

Remaining bridge-level descendants are now the algebraic-closure
extension/restriction and Krull-topology library lemmas; the main unresolved
mathematical descendant remains the local Tate core.

The local Tate core has now also been opened through its principal duality
argument.  `Gcoh.tate_core` replaces a finite `Z/n` representation by the
categorical discrete integer representation, constructs its Cartier-style
dual twice, and reduces all four cup-product bijectivity clauses to a general
`DualityHypotheses` pairing.  The comparison lemmas in `GcohTateB` check the
cochain formulas in degrees `(0,2)`, `(1,1)`, and `(2,0)` explicitly.
`CohTransport.dualityClauses_of_mulEquiv` similarly builds concrete
precomposition equivalences on `H0`, `H1`, and `H2` and verifies that each cup
product square commutes.

`DualityHypotheses.bijective_dualityMap_of_group` is obtained by first proving
duality on every open subgroup and then transporting from the top open
subgroup.  Compatibility with smaller open subgroups is proved using
corestriction and Shapiro maps.  The local-field instance packages roots of
unity, finite cohomology, degree-three vanishing, the local invariant map,
corestriction compatibility, and a perfect `(1,1)` pairing.

The perfect-pairing proof itself is constructive at the theorem level.  For
the left kernel it converts vanishing of all cup products to norm conditions,
uses an open commutator-containing character kernel and the local norm
theorem, and forces the character to vanish.  For the right kernel, an
element that is not an `n`-th power is detected by a `Z/n` character, again
contradicting the norm condition.  Finiteness and cardinality inequalities
then upgrade both injections to bijections.  The degree-two invariant is
built from the Kummer exact sequence and local class formation; its image is
identified with the image of `Z/n -> Q/Z`, yielding an actual equivalence
with `Z/n`, and its corestriction law is proved by naturality.

Still open under this core: the local norm-character theorem, Kummer cup
formula, the construction and proof of local class formation, the Poincare
duality devissage, and the finite-cohomology/vanishing descendants.

The norm-character and Kummer-cup branches have now been followed further.
The former detects a non-`n`-th-power class in the finite group
`F^x/(F^x)^n` by a `Z/n` homomorphism and transports it through local
reciprocity to an open-kernel Galois character.  The local norm theorem used
in the opposite direction reduces a commutator-containing open subgroup to a
finite abelian extension and uses the equality between norm-group index and
extension degree.  The latter equality comes from an explicit local
reciprocity equivalence.

The Kummer-cup file proves compatibility between the Bockstein and Kummer
short exact sequences at the representation level, passes this identity to
cohomology, and identifies cup-product vanishing with membership in a norm
group.  The degree-two local invariant is not simply declared: Brauer classes
are moved to unramified levels of matching degree, injectivity is reduced to
the unramified invariant, and surjectivity uses torsion of `Q/Z` and the exact
image of the unramified invariant.

The local class-field existence theorem has also been read through its main
construction.  A Lubin--Tate layer controls the unit-filtration part of an
open subgroup, while an unramified layer controls the valuation part.  Their
compositum has norm group contained in the prescribed open subgroup; the
abstract norm-group correspondence then upgrades containment to equality.
The local Artin map is proved injective by showing that an element in every
norm group has zero valuation component and lies in every unit filtration,
hence is one.  Remaining inputs at this depth are the proof of the abstract
class-field axiom, Lubin--Tate reciprocity/action, and the lower formal-group
and ramification calculations.

The abstract class-field axiom and Poincare devissage have now been audited.
For a cyclic finite local extension, Hilbert 90 proves Tate `H^{-1}` of the
unit group is trivial.  A normal integral basis defines a complete separated
unit filtration; explicit normal-lattice coordinate calculations make Tate
`H^0` and `H^{-1}` vanish on every graded piece.  Complete-filtration
devissage gives a Tate-trivial open unit subgroup, so the integer-unit
Herbrand quotient is one.  The exact sequence from integer units to the
valuation group then makes the full unit Herbrand quotient equal the
extension degree.  These two cardinalities supply the `ClassFieldAxiom` used
by the norm-group correspondence.

For general Poincare duality, a finite `n`-torsion representation is embedded
in a finite biproduct of coinduced `Z/n` representations.  Shapiro and the
open-subgroup perfect pairing prove duality for that injective object.
Connecting morphisms for the resulting short exact sequence then establish
injectivity and surjectivity in degrees zero and one; degree two follows from
the double-dual map plus finiteness.  Every degree pair summing to two is thus
covered.  Remaining descendants here are the construction of the coinduced
embedding, the long exact cohomology sequence and Shapiro foundations, while
the local arithmetic branch still includes Lubin--Tate reciprocity and its
formal-group calculations.

The finite-cohomology and high-degree-vanishing route has now been read at
its main inductive layer.  On a subgroup fixing the relevant roots of unity,
finiteness is proved by strong induction on the cardinality of the finite
module: a nonzero element yields an embedded `Z/p` root-of-unity
subrepresentation, and the cokernel has smaller cardinality, so the long
exact sequence completes the step.  General finite cohomology is obtained by
passing to the roots-of-unity fixing subgroup and devissage.

For degrees at least three, the module is split into prime-primary
components.  A pro-`p` Sylow subgroup is used to prove `cd_p <= 2`; its test
module is the `p`-th roots of unity, on which the pro-`p` subgroup acts
trivially.  Degree-three vanishing for that module comes from local class
formation, and cohomological-dimension transport gives vanishing on open
subgroups and all higher degrees.  The remaining foundations under this
branch are the general cohomological-dimension theorems, pro-Sylow transfer,
and the categorical long exact sequence/Shapiro machinery.

The remaining Poincare and norm-group interfaces have now been closed.  The
coinduced injective object is concrete: choose the open subgroup fixing the
finite module, enumerate the finite dual `Hom(M,Z/n)`, send every character
through the restriction--coinduction adjunction, and take their finite
biproduct.  Any nonzero difference is detected by one `Z/n` character, so
the resulting map is injective.  The long exact sequence and Shapiro
machinery used in the subsequent devissage were audited in the local Euler
chain below.

The abstract local norm correspondence is also proved rather than assumed.
The class-field axiom supplies reciprocity into Tate `H0`; Sylow restriction
proves surjectivity and identifies its kernel with the commutator subgroup.
It is therefore an equivalence on every finite abelian quotient.  A proposed
intermediate norm subgroup is pulled back across this equivalence and then
converted by Galois correspondence into an open subgroup; this proves both
existence and uniqueness of the corresponding abelian extension.  The norm-
group index formula follows by taking cardinalities of that equivalence.
Together with the already audited Brauer invariant construction, local
Kummer formulas, class-field axiom, finite-cohomology devissage, and the
decomposition-group bridge, this closes the local Tate row at its actual
source-proof interfaces.  Deeper generic Mathlib algebraic-closure and Krull-
topology lemmas remain part of the later all-declaration ledger, not an open
arithmetic theorem in this row.

### Local Euler characteristic and local finiteness

`loceuler_holds` and `locfin_holds` are thin exports of
`LocalEuler.localEulerChar_holds` and the local finiteness theorem,
respectively.  They are not assumptions, but their imported proof chains must
be read before either row can be marked complete.

The chain has now been followed through its principal middle layer.
`gcRep` forgets the finite coefficient ring and regards the same finite module
as a discrete integer representation.  `gc0`, `gc1`, `gc2`, and `gcn`
construct explicit equivalences between the elementary continuous cochain
complex and the categorical `cohomology` objects, including compatibility
with coboundaries.  `gcField` equips the finite extension of `Q_p` with its
local-field structure and computes the cardinality of its integer-ring
quotients by passing through `Z_p` and a free integral basis.

For the Euler formula, `eulerChar_galois_of_card_eq` performs strong induction
on the cardinality of the finite module.  A proper invariant submodule gives a
short exact sequence; both Euler characteristic and the integer-quotient
cardinality split multiplicatively.  In the simple case, the proof separates
the residue-characteristic and prime-to-residue-characteristic cases using
ramification subgroups.  It applies coprime descent, Shapiro/ coinduction, and
local class formation.  `MainCoind` proves the restriction power formula by
putting a nilpotent filtration on a coinduced module using `T = shift - 1`;
cardinality equality forces every successive kernel intersection to be full,
and short-exact multiplicativity iterates the Euler characteristic.

For finiteness, `finCd2_GK` transports degrees 0, 1, and 2 to the categorical
complex, applies local-field cohomology finiteness, and transports high-degree
subsingleton results through `gcn`.  The number-field statements choose a
rational prime below the place, identify the decomposition group with the
absolute Galois group of a finite `Q_p` extension, and transport `H0`, `H1`,
and `H2` across the resulting continuous group equivalence.  The equivalences
are explicit precomposition maps on cocycles and quotients.

Still open below this layer: every imported ramification-group theorem, the
local class-formation and Poincare-duality bases, and Shapiro and long exact
sequence foundations.  The construction of the decomposition-group/local-
Galois equivalence has been read as described above, although its deeper
valuation and algebraic-closure library inputs remain open.  Therefore these
rows remain in progress rather than being marked complete.

These remaining source interfaces have now been audited.  In the simple-
module branch, irreducibility first forces the entire module to be killed by
one prime `l`.  An open normal subgroup is chosen which fixes both the module
and the `l`-th roots of unity.  If `l` is the residue characteristic, the
proof uses the wild ramification filtration, a cyclic tame quotient, and the
coinduction power formula.  Otherwise it splits according to whether the
relevant inertia-fixed submodule is zero: the zero case makes `H0`, `H1`, and
`H2` trivial, while the nonzero case makes the required subgroup act
trivially and applies coprime descent.

The ramification facts are proved from the unit filtration.  The tame
inertia quotient embeds in the finite residue-field unit group, hence is
cyclic and prime to the residue characteristic.  For wild inertia, taking a
residue-characteristic power moves an element down one ramification level;
the finite filtration eventually reaches the trivial group, proving the
group is a `p`-group.  The root-of-unity fixed-field statements then follow
by comparing the power order of the automorphism with the prime order of the
root.

The finite-cohomology devissage is also explicit.  A finite discrete module
is embedded by the coinduction unit after shrinking to an open subgroup on
which it is trivial.  Shapiro identifies the coinduced cohomology with that
of the smaller subgroup, and the long exact sequence transfers finiteness to
the cokernel while induction advances the degree.  For a trivial module, a
nonzero element supplies an embedded `Z/p` root-of-unity submodule and the
strictly smaller quotient supplies induction on cardinality.  Kummer and
local class formation handle the root-of-unity base module.

High-degree vanishing is not assumed.  A pro-`p` Sylow subgroup is used to
make the `p`-th-root representation explicitly equivalent to the trivial
`Z/p` representation.  Local class formation and the finite-group Tate
theorem give `H3 = 0`, yielding `cd_p <= 2`; primary decomposition then kills
all torsion cohomology in degrees at least three.  Finally, the continuous
cochain functor is proved degreewise exact, producing the long exact
sequence, and Shapiro is proved by induction on degree using its naturality
with those connecting maps.  Thus both local rows are closed at their actual
source-proof interfaces.

### Global finiteness

`GF.globalFiniteness` transports a representation to a cohomological
dictionary, proves finiteness of `H0` by injection into the finite module,
uses the unramified-outside theorem for `H1`, the torsion theorem for `H2`, and
proves higher cohomology subsingleton.  The dictionary equivalences transport
all four conclusions back to the original representation.

The alternative top-level implementation in `NSEqFixingSubgroup` has also
been read.  It first identifies the quotient by `NS` with the Galois group of
the maximal extension unramified outside `S`, using restriction to the fixed
field and compact-to-Hausdorff continuity.  It then converts the finite
coefficient representation to an integer discrete representation with
`gcRep`, applies the same `H1` and `H2` finiteness inputs, and transports the
answers back by explicit degree-one and degree-two cohomology equivalences.

The complete immediate `H1` route is now audited.  A locally constant crossed
homomorphism `f` is assigned the subgroup on which both the representation
and `f` are trivial.  This subgroup is open.  Its coset space injects into
`A.V x (A.V -> A.V)`, giving a uniform index bound depending only on the
finite module.  There are only finitely many open subgroups at that bounded
index, and for each such subgroup only finitely many right-invariant maps;
hence the set of continuous crossed homomorphisms is finite.  Degree-one
cocycles inject into that finite set, and the epimorphism from cycles to
cohomology proves finiteness of `H1`.

The arithmetic input to the bounded-open-subgroup statement is an explicit
Hermite--Minkowski chain.  Open subgroups are injected into their fixed
fields, with subgroup index equal to field degree.  For extensions unramified
outside `S`, every prime dividing the different lies over either the base
field discriminant or a prime in `S`.  Unique factorisation of ideals and a
prime-power estimate then bound the different by a power of this fixed
integer, so taking ideal norms bounds the absolute discriminant.  Mathlib's
`NumberField.finite_of_discr_bdd` supplies finiteness of number fields with
that bound, and restriction-of-scalars injectivity returns finiteness of the
intermediate fields.

The prime-power estimate itself has been checked rather than treated as a
black box.  A coprime decomposition produces an element idempotent modulo
`p^d`.  Its multiplication matrix over `Z/p^d` is idempotent; over this local
ring its trace is the rank of its projective image.  Divisibility of the
trace by `p^d`, together with the strict rank bound, forces rank zero and then
forces the element itself to be divisible by `p^d`, contradicting the chosen
ideal multiplicity.  This closes the nontrivial algebra beneath the global
`H1` finiteness input without using an open-literature assumption.

For `H2`, the top reduction has been read: the finite torsion module has
prime-power cardinality; the restricted-ramification group is descended to a
finite number field with the relevant primes retained in `S'`; and
`finite_cohomology_gs` is applied after restriction along the resulting
topological equivalence.  The proof of `finite_cohomology_gs`, its finite-open
and roots-of-unity inputs, and the descent theorem are the next open layers,
so global finiteness remains in progress.

The descent theorem is now audited.  An arbitrary number field and algebraic
closure are embedded into a chosen finite subfield of the fixed algebraic
closure of `Q`; the embedding transports height-one places and formal
unramifiedness.  It therefore transports maximal unramified-outside fields
and conjugates their Galois groups.  Continuity is proved directly from the
Krull neighbourhood basis, and the image of `S` under the place equivalence
still contains every place over the coefficient prime.

The main proof of `finite_cohomology_gs` has also been read.  A finite discrete
module admits an open subgroup fixing all its elements, while another open
subgroup fixes the roots of unity of order equal to the module cardinality.
After passing to their intersections, devissage reduces the module to cyclic
trivial modules.  Such a module is additively equivalent to the roots of
unity of the same cardinality, so finiteness in degrees at most two reduces
to the roots-of-unity representation over a finite extension.

That roots-of-unity calculation has been followed through its immediate
arithmetic layer.  In degree one, the Kummer long exact sequence gives a map
to the `S`-ideal class group: its kernel is exactly the image of `S`-units
modulo `n`, and its image is exactly the `n`-torsion of the `S`-class group.
The `S`-unit group is finitely generated because explicit place units give a
full-rank valuation lattice and the kernel is the ordinary unit group.  The
`S`-class group is finitely generated from the ordinary finite class group
and is killed by the class number.  Thus both kernel and image are finite.

In degree two, the Kummer long exact sequence reduces finiteness to the
`n`-torsion in `H2` of the `S`-unit representation.  Its Brauer map is
injective on each relevant primary component: exact sequences first remove
the quotient by `S`-units, local restriction vanishes outside `S`, and global
Brauer localization identifies the class with a finitely supported tuple of
local invariants whose sum is zero.  An `n`-torsion class is therefore
determined by values in the finite `n`-torsion of `Q/Z`, at the finitely many
infinite places and places in `S`.  This proves the finiteness used by the
global `H2` theorem.

Still open below this newly read layer are the implementations of the global
Brauer localization/injectivity and sum-of-invariants theorem, the divisor
and splitting modules used by it, plus the general long-exact-sequence and
devissage foundations.  Consequently the row remains in progress rather
than complete.

The principal Albert--Brauer--Hasse--Noether assembly beneath that boundary
has now been read.  A finite cyclic layer is chosen whose local degrees kill
all finitely supported local classes.  For that layer, inflation--restriction
identifies the kernel of restriction on degree-two idele-class cohomology
with degree-two cohomology of the finite quotient.  In the cyclic case this
kernel has cardinality exactly the global extension degree.  Constructing
that many distinct classes with prescribed invariant `k/n` therefore makes
the map onto the kernel bijective; the zero sum of local invariants forces
the selected coefficient to be zero and yields a global preimage.

The kernel cardinality proof is explicit.  For a cyclic quotient, Tate
periodicity identifies `H2` with degree-zero Tate cohomology.  The idele-class
class-field axiom computes its cardinality as the extension degree and makes
degree-one cohomology trivial.  For a general finite Galois group, restriction
to Sylow subgroups detects zero by restriction--corestriction.  The `p`-group
case is proved by strong induction on the extension degree: a noncyclic
finite `p`-group supplies a proper nontrivial normal subgroup, and
inflation--restriction multiplies the two smaller divisibility bounds along
the corresponding field tower.  Multiplying the Sylow prime-power bounds
gives the general divisibility result.

The Bezout relation among local degrees used to manufacture the class of
invariant `1/n` is also proved internally.  Stabilizer cardinalities equal
local degrees.  The first inequality implies that all decomposition-group
stabilizers generate the full cyclic Galois group, forcing the gcd of the
quotients `n/localDegree(v)` to be one; an integer Bezout combination then
has finite support.  The idele-class class-field axiom itself is derived by
combining the first and second inequalities with the cyclic Herbrand quotient,
not declared as an axiom.

Remaining open under this branch are the complete proofs of the global first
and second inequalities, their Herbrand-class and Kummer/existence-theorem
inputs, the detailed idele restriction/splitting construction, and the
Brauer divisor/local-value modules.  These are now the arithmetic frontier
for closing global `H2` finiteness.

The top proofs of both inequalities and their first arithmetic reductions
have since been read.  For the first inequality, a sufficiently large finite
set of places gives an exact sequence from `S`-units through `S`-ideles to
the idele class group.  Multiplicativity of the cyclic Herbrand quotient,
together with the explicit `S`-unit and placewise `S`-idele values, cancels
the products of finite and infinite local degrees and leaves the global field
degree.  This yields the lower bound on the idele-class norm index.

For the second inequality with prime degree and the required roots of unity,
Kummer theory writes the extension as `K(a^(1/p))`.  A finite set `S`
contains the primes over `p` and the support of `a`; the first inequality's
local-power detection produces a disjoint finite set `T`.  The power
subgroup has an explicitly computed relative index, its intersection with
diagonal `S`-units is exactly the global `p`-th powers, and the resulting
image in the idele class group has index `p`.  Every element of that subgroup
is a local norm: at `S` and infinite places by the degree power formula, at
`T` by complete splitting, and elsewhere by unramified integral norm
surjectivity.  This gives the upper bound on the norm index.

The roots-of-unity hypothesis is removed by adjoining a primitive `p`-th
root, whose degree is strictly below and hence coprime to `p`; norm and
base-change identities descend the bound.  Composite cyclic degree is then
handled by strong induction through a prime-degree intermediate extension,
and norm-index bounds multiply along the tower.

The immediate Herbrand computations are also checked.  `S`-unit cohomology
is compared through the exact sequence ordinary units -> `S`-units -> a
permutation lattice of places; explicit place units make the valuation
lattice quotient finite.  `S`-idele cohomology splits into local factors:
unramified integer-unit factors have trivial degree-zero and degree-minus-one
Tate groups, while the remaining local factors contribute precisely their
completion degrees.  Still open are the deeper proofs of the unit Herbrand
value, local factor calculations, the first-inequality local-power detection,
the Kummer index sublemmas, and the global existence theorem they use.

The unit Herbrand value and local-power detection are now read at their main
implementation layer.  The Dirichlet full-log map identifies ordinary units
modulo finite torsion with an integral log lattice.  Adding one trivial rank-
one lattice and extending scalars to `R` gives an explicit equivariant
isomorphism to the permutation representation on infinite places.  Invariance
of the Herbrand quotient under a surjection with finite kernel and under real
equivariant lattice equivalence yields the stated product of infinite-place
stabilizer orders divided by the global degree.

For the local-power principle, if a global unit is an `n`-th power in all
specified finite and infinite completions, the cyclic Kummer extension
generated by an `n`-th root is completely split at those places and
unramified elsewhere.  Hence every `S`-idele is a global idele norm.  The
first inequality then forces the Kummer extension degree to be one, so the
unit is already a global `n`-th power.  The prime-index construction adds
places one at a time: every failed containment of the common local-power
kernel contributes a new local quotient of cardinality `p`, multiplying the
relative index by `p`.  Since the global `S`-unit group modulo `p`-th powers
has finite index, this iteration must terminate.  A finite cardinality
comparison then makes the combined local-class map surjective.

Local power-subgroup indices are computed rather than assumed.  At a finite
place the index of the `n`-th-power map times the local norm of `n` is `n^2`;
the analogous real/complex formula uses the multiplicity of the infinite
place.  The global product formula cancels the norms and gives the exact
power-subgroup index used in the Kummer argument.  The open descendants here
are now the Kummer splitting and ramification results, local unit norm
surjectivity, the detailed local Herbrand computations, and the lattice
invariance infrastructure.

The Kummer splitting, ramification, and local unit-norm descendants have now
been read.  Complete splitting is converted, through the completion tensor-
product decomposition, to every local factor having degree one.  An algebra
map from the Kummer extension lands in a local field precisely when each
defining radical has an `n`-th root there; roots differ only by powers of a
primitive root of unity.  This proves both finite- and infinite-place
splitting criteria.

For ramification away from `n`, a uniformizer power first adjusts the Kummer
generator to an integral unit at the chosen prime.  Its minimal polynomial
divides `X^n-b`.  Evaluating the derivative identity shows that the minimal-
polynomial derivative cannot lie in a prime above the chosen prime: otherwise
primality would force either `n` or the unit generator into that prime.  The
different-ideal criterion then proves formal unramifiedness and ramification
index one.

Finally, integer-unit norm surjectivity for an unramified local extension is
proved by a complete separated unit-filtration argument.  Finite-field norm
surjectivity handles the residue-unit quotient.  On every positive graded
piece, trace surjectivity and the expansion
`N(1 + r*a) = 1 + r*Tr(a) + r^2*c` correct a target modulo the next
filtration level.  Graded surjectivity plus completeness upgrades these
successive corrections to surjectivity on all integer units.  The global
completion theorem embeds this local preimage in one selected factor, proving
the exact integer-unit norm statement used by the idele argument.

This closes the immediate Kummer/local-norm subchain.  Its remaining library
foundations are the generic complete-filtration lifting theorem, finite-field
norm and trace surjectivity, and completion/tensor-product infrastructure;
these stay on the global dependency ledger rather than being silently marked
complete.

The `S`-idele Herbrand assembly has also been checked through its local
transport layer.  Places above a fixed base place are presented as a Galois
orbit, and the Tate groups and Herbrand quotient of the corresponding product
are reduced to one stabilizer (the decomposition group).  At finite places,
the decomposition action on the completed field and its integer ring is
identified with the local Galois action through `decompositionMulEquiv`; the
result is then exactly the already audited local unit Herbrand theorem.  In
the unramified case, the degree-zero and degree-minus-one Tate groups reduce
to the previously checked norm-surjectivity and fixed-point statements.

At infinite places the same pattern is implemented with isometric extension
to the completions.  The map from the global decomposition stabilizer to the
local completion Galois group is injective and becomes bijective by an exact
cardinality calculation.  Thus `LocalHerbrandInfinite` contributes no new
arithmetic assumption: it transports the local infinite-place computation to
the global orbit factor.  The remaining arithmetic leaf on this branch is
`InfinitePlace.cyclicHerbrand_unitsRep_eq_finrank` in
`InfiniteNormIndex.LocalSymbol`, together with the generic orbit-product Tate
equivalences in `SIdeleHerbrand.Product`.

Those two leaves are now closed.  The infinite local-symbol file explicitly
classifies the completion extension: it has degree two exactly for a real
place becoming complex, and degree one otherwise.  In the degree-two case,
complex conjugation is the unique nonidentity automorphism.  The norm image
inside the real units is exactly the positive subgroup, so the local symbol is
the sign map.  On the additive unit representation, the degree-zero cyclic
Tate quotient has the two sign classes represented by `1` and `-1`; the
degree-minus-one quotient is trivial, using the explicit elementary solution
of `conj u = z*u` when `z*conj z = 1`.  The Herbrand quotient is therefore
`2/1 = 2`.  In the degree-one case the Galois group is subsingleton and both
quotients are trivial, giving value one.  This proves the required equality
with the completion degree without invoking local class field theory as an
opaque theorem.

The orbit-product equivalences are likewise constructive.  A transitive
permutation representation is reduced to its stabilizer by choosing orbit
representatives, decomposing the group as stabilizer times orbit, and defining
an orbit corestriction sum.  For both Tate degrees the map is proved
surjective and its kernel is identified exactly with the relevant norm or
cyclic-difference range; quotient-group equivalences then preserve cardinality.
Finite products split kernel-mod-range componentwise.  Consequently this
branch contains no unrecorded finiteness premise: finiteness of the orbit is
derived from finiteness of the acting group and transitivity.

The final `S`-idele assembly is now closed as well.  Outside the finite set
`S`, unramified integer-unit factors have trivial cyclic Tate groups in both
degrees, including over the infinite product.  The explicit product
decomposition of `S`-ideles then multiplies the finite-place and infinite-place
completion degrees.  Positivity of each finite rank proves the resulting
Herbrand quotient is nonzero, supplying the required finiteness property.

The complete reduction from the prime-degree second inequality to arbitrary
cyclic degree has also been checked.  For prime degree `p`, adjoining a
primitive `p`-th root of unity has degree strictly below and coprime to `p`;
the compositum still has relative degree `p`.  A Bezout argument for the two
coprime powers descends membership in the norm range.  For general degree, a
prime divisor supplies a prime-order subgroup of the cyclic Galois group.
Its fixed field splits the extension into a smaller cyclic layer and a prime
layer; functoriality of idele-class norms and the subgroup index-of-map bound
multiply the two inductive estimates.  Together with the first inequality,
this gives equality of the cyclic idele-class norm index with the extension
degree and both parts of the idele-class field axiom.

The existence-theorem branch has now been read through its final norm-group
correspondence.  For an open subgroup containing all `n`-th powers, a modulus
is chosen inside its preimage in the ideles.  After enlarging a finite set of
places, every element of the corresponding power subgroup is corrected by
finitely many local components into that congruence subgroup.  The `S`-unit
Kummer extension has degree equal to the computed power-subgroup index; local
symbols vanish on that power subgroup, so equality of indices upgrades norm
containment to equality.  A fixed field then realizes the requested subgroup
exactly as an idele-class norm group.

For a general open finite-index subgroup, the proof first adjoins roots of
unity of order its index and applies the Kummer construction there.  Norm
transitivity descends the containment to the base field.  Passing to a normal
closure and then to the fixed field of the commutator replaces an arbitrary
extension by its maximal abelian subextension without changing the norm
range: one index divides the cardinality of the Galois abelianization, while
the cyclic class-field index equality gives the reverse exact value.  Taking
composita and fixed fields proves injectivity and surjectivity of the
order-reversing correspondence between finite abelian subfields and open
finite-index idele-class subgroups.  The remaining dependency to verify on
this route is that `GlobalReciprocity.General` is downstream of the already
proved inequalities rather than a hidden circular premise.

That dependency is not circular.  `GlobalReciprocity.General` builds the
reciprocity map by descending the global idele symbol through the diagonal.
Its kernel is proved directly to be the idele-class norm range, and
surjectivity is inherited from the separately constructed global symbol.
The norm-index equality is then just the cardinality of the resulting quotient
equivalence with the finite Galois group.  Its imports are the finite/real
local-symbol product formula, symbol surjectivity, and adele topology, not the
second inequality or the existence theorem.  Thus the latter legitimately
uses global reciprocity as an earlier theorem and does not feed itself.

The restricted-ramification Brauer module is now audited through its main
implementation and divisor/local-value descendants.  Two explicit short
exact sequences are used.  First, vanishing of all local restrictions outside
`S` forces a degree-two unit class to lift from the `S`-unit representation;
the obstruction in the divisor/Picard quotient is killed by an integer
coprime to the coefficient prime.  Second, the `S`-unit Brauer map is
injective on the prime-primary component.  This gives a concrete equivalence
between that primary component and the finite-support local tuples which
vanish outside `S` and whose local invariants sum to zero.

The coprime annihilator of the infinite Picard/divisor representation is
constructed, not assumed.  A locally constant divisor function is decomposed
into single-place functions.  At one place, the class number is written as
`ell^a * N` with `N` coprime to `ell`; a place unit has the required valuation
divisor, and Kummer extraction of an `ell^a`-th root is shown to stay inside
the maximal extension unramified outside `S`.  Galois translates and finite
orbit sums then make `N` times the divisor principal.

The local comparison is also chain-level.  Every continuous two-cocycle is
factored through a finite normal Galois level containing both a basis and all
cocycle values.  At an unramified place, the local multiplicative cocycle is
a coboundary exactly when its valuation cocycle is a coboundary.  This proves
that local restriction vanishes exactly when the divisor-evaluation class
vanishes, which is the implication needed by the lifting argument.

Finally, an `ell`-primary global Brauer class is split over a finite
cyclotomic layer whose local degrees at its finite support are divisible by
the annihilating power of `ell`.  The layer is embedded into a sufficiently
large roots-of-unity field, hence remains unramified outside `S`; an
inflation--restriction argument then descends the resulting preimage to the
restricted-ramification group.  The deeper open inputs on this branch are now
the unramified integer-unit cohomology vanishing beneath the finite-level
cocycle theorem, the stabilizer/degree-component input beneath the cyclotomic
local-degree construction, and the base global-class-formation modules,
rather than the Brauer assembly itself.

The finite-level cocycle theorem itself has since been read.  Given a
valuation coboundary, a uniformizer from the base field splits off the exact
integer valuation of the multiplicative cocycle.  The residual cocycle takes
values in the integer units; unramified integer-unit `H^2` vanishing makes it
a coboundary, and reattaching the uniformizer powers produces the desired
multiplicative cochain.  Conversely, a multiplicative coboundary over the
algebraic closure is first descended to the finite completed subfield by
Brauer-inflation injectivity; applying the invariant valuation then produces
the integer coboundary.  Surjectivity of the local decomposition map and
finite image of a locally constant integer cochain justify descent from the
absolute local Galois group to the finite decomposition group.

The two remaining leaves named above have now been opened.  Positive-degree
cohomology of unramified integer units is reduced by cyclic Tate periodicity
to the already checked triviality of `TateZero` and `TateNegOne`; the global
decomposition-group version is transported through the decomposition-group/
local-Galois equivalence.  For the cyclotomic local-degree input, a prime
above the rational prime under the chosen place is selected, a uniform power
puts every absolute automorphism into the base-field fixing subgroup, and a
stabilizer automorphism with nonzero `q`-adic degree component is constructed
from the cyclotomic character.  Taking a sufficiently high cyclotomic layer
then forces the required prime powers to divide every selected local degree.

The abstract finiteness devissage used by `finite_cohomology_gs` is also now
closed.  A finite discrete module is made trivial on a smaller open subgroup,
embedded into its coinduced module, and the cokernel remains finite and killed
by the same integer.  Shapiro identifies the cohomology of the coinduced term
with the trivial-action case, while the long exact sequence lowers the degree
for the cokernel.  Induction therefore propagates finite cohomology through
all degrees requested by the caller.  For roots of unity, degree one is the
finite kernel/range calculation from `S`-units and `S`-Picard; degree two is
the finite `n`-torsion subset of `S`-unit `H^2`, injected into the finite tuple
of local `Q/Z` torsion values at infinite places and places in `S`.

This closes the global-finiteness `H1`/`H2` arithmetic route at its declared
interfaces.  The eventual whole-proof audit must still reconcile these
interfaces with compiled constants and revisit shared foundational modules,
but no named descendant on the global-finiteness path remains merely assumed.

### Global Euler characteristic

`globalEulerChar_full` reduces the result to `ratioOne_of_lemmaX`, then applies
`globalEulerCharAt_of_ratioOne`.  The arithmetic content is therefore in the
coprime/cyclic reduction `X.lemmaX`, the ratio-one assembly, and its conversion
to the global Euler formula.

The high-level reduction has now been read through the final dictionary.
For modules killed by a prime power, multiplication by the prime supplies the
range/kernel/cokernel short exact sequences, and multiplicativity of the
Galois-cohomology ratio performs induction on the exponent.  A finite normal
splitting level is chosen inside the action kernel and enlarged to contain a
primitive root; at the prime two the construction adjoins a fourth root and
proves the level totally complex.  The finite quotient is reduced to cyclic
subgroups by separating its prime-to-`ell` and `ell`-power parts.  Restriction,
coinduction in stages, and the coinduced Euler-ratio power formula turn the
induction hypothesis into an `ell`-power equation; positivity makes that
equation force ratio one.  The final `dict_A`/`ratio_F` layer transports a
`ZMod (ell^r)` representation to an `ULift Z` representation while preserving
the relevant `H0`, `H1`, `H2`, and fixed-subgroup cardinalities, then rearranges
the exact rational ratio identity into `GlobalEulerCharAt`.  Thus this part is
not an appeal to the unrelated long `UpperTheory.V.X.lemmaX` module.

The arithmetic lemma used at the cyclic base is the short published
`GaloisCohomologyRatios.LemmaX`: `ratio_eq_one_of_altSum` turns finite
`ZMod ell` dimensions into cardinalities and a pure exponent identity, while
`altSum` proves that exponent is zero.  Its `H0` and `H1` formulas come from
the restricted-ramification Kummer short exact sequence.  After identifying
roots of unity with a one-dimensional `ZMod ell` representation, the Kummer
boundary gives respectively the torsion in `S`-units and the sum of the
`S`-unit quotient and `S`-class-group torsion.  Cohomology over the open
splitting subgroup is compared with invariants of the finite quotient; the
coprime quotient order makes the averaging operator valid.

For `H2`, the code first applies the global Poitou--Tate cardinality identity
and converts every finite `ZMod ell` cardinality to a power of `ell`.  This
expresses its dimension as the Sha dimension plus the sum of local dual
invariant dimensions, minus the global dual invariant dimension.  The Sha
term is not silently postulated to be a class-group term.  The Kummer boundary
map is made `ZMod`-linear and equivariant, Sha membership is proved equivalent
to membership in its range using the Mackey family, and the range is then
identified with finite-quotient invariants of the `S`-class group modulo
`ell`, tensored with the dual representation.  The local dual terms are
transported through decomposition groups and assembled by the permutation
representation on places above `S`; the global dual term is similarly reduced
to invariants of the finite quotient.  These are exactly `dPlaces dN` and
`dN.one` in `finrank_H2_euler_formula`.

The remaining terms in `altSum` have also been checked at their immediate
implementation layer.  The additive-function identity for `S`-units is the
equivariant Dirichlet `S`-unit formula, giving
`dMod - dTors = dPlaces + dInf - d.one`; finiteness of the `S`-class group
makes its mod-`ell` and `ell`-torsion contributions equal.  The infinite-place
permutation representation splits into real decomposition-group invariants
and complex-place copies of the coefficient module.  At a real place,
complex conjugation is an involution.  For odd `ell`, its `+1` and `-1`
eigenspace dimensions add to the full dimension, and the roots-of-unity twist
changes the second invariant term into the opposite eigenspace.  The `ell=2`
case is excluded by total complexity plus the coprime degree assumption.
After these substitutions, `altSum` is a verified linear cancellation, not a
new arithmetic assertion.

This closes the Global Euler assembly and its finite-quotient/devissage
machinery at the stated interfaces.  The substantive open descendant on this
route is now the global Poitou--Tate cardinality/nine-term theorem used by the
`H2` formula; its normalised construction is audited next rather than counted
as closed here.

### Normalised Poitou--Tate

`nineAddFS_V` chooses `FoundData` for every admissible input and applies
`nineAdd_core`; `poitouTateNormalised_holds` converts this additive nine-term
exactness to the comparison form and then to `PoitouTateNormalised`.  These
declarations live in the WeilBound published-theorem route.  The separate
AbelianVariety `PoitouTateNormalised.lean` file only defines the target
proposition and consumers may carry it as a hypothesis; it is not the proof
file and must not be confused with this route.

The top of the normalised conversion has now been read.  `FoundData` records
an isomorphism from the paper's quotient Galois group to the restricted-
ramification Galois group, compatible local decomposition-group isomorphisms,
an integral representation model for the finite `ZMod (l^r)` module, and a
compatible identification of its twisted dual with the roots-of-unity dual.
`foundData_nonempty` constructs every field using `gsEquiv_toGS'`, `localCmp2'`,
`repCmp`, and `dualCmp'`; no existence field of the structure is left as an
extra hypothesis.

`nineAdd_core` invokes the already closed `poitouTate_nineTerm_gs` for that
integral model.  Six global/local cohomology comparisons identify degrees
zero, one, and two for the module and its dual.  Three local cup-product
comparisons identify the paper transgressions with the Q/Z-valued local
pairings.  `nineAdd_of_found2` reindexes the finite set of paper places to the
set-indexed local family and transports each arrow; its only correction
factors are the unit signs `[+,-,+,+,+,-]`.  `NineAdd` explicitly stores the
nine additive-group equivalences, the six commuting-up-to-unit squares, and
the injection/eight exactness-or-surjection assertions.  `nine_of_addTransfer`
then transports exactness back and supplies the two formerly unspecified
connecting maps.  Thus the target `NineTermExact` is obtained by equivalence
transport, not by cardinality comparison.

The Sha half is independent of the nine-arrow transport.  `shaIso_of_rep`
uses the degree-one and degree-two restriction comparison squares to restrict
the global cohomology equivalences to the intersections of local kernels.
`shaDictFS` constructs four such identifications, including a bidual model for
the original module.  Both target pairs are thereby identified with the
`ptSha` pairs of the already audited restricted-ramification theorem.
`poitouTate_sha_gs` supplies finite perfect Q/Z pairings; injectivity and
surjectivity in both variables survive the additive equivalences, and the
torsion Q/Z pairing is converted explicitly to a `ZMod (l^r)`-linear perfect
pairing using `zmodOfQZ`/`zmodToQZ`.

The six cohomology comparisons have now been followed through their shared
implementation `PtfsCohCharPf`.  Degree zero compares invariant submodules
directly.  In degrees one and two, `resH1_bijective_of_inverse` and
`resH2_bijective_of_inverse` construct inverse restriction maps by
precomposing explicit continuous cocycles with the inverse group
isomorphism.  They check coboundaries and the degree-two differential term by
term.  The resulting equivalences are then composed with the explicit
continuous-cochain comparison `gc0/gc1/gc2`.  Crucially, the files retain
representative-level formulas and prove that localization commutes with the
comparison; this is stronger than an equality-of-dimensions argument and is
exactly the naturality needed by the cup-product squares.

The three local cup-product compatibilities are also closed.  For degrees
`(0,2)`, `(1,1)`, and `(2,0)`, the code expands the concrete cup cocycle and
identifies it with the derived `cupPairing` cocycle after transporting the
coefficient evaluation pairing.  The `(1,1)` case proves graded
anti-commutativity explicitly and uses it to cancel one sign.  Hence the
normalised comparisons have signs `-`, `+`, `-` in those three degree pairs;
they are not inserted by a later cardinality argument.

Their common arithmetic input `invCmp` has also been traced through its
normalisation proof.  It chooses a valuation-one uniformizer, an `l^r`-th
root, the resulting Kummer cocycle, and an unramified character sending
Frobenius to one.  Their cup product gives a concrete local `H2` generator.
The local Hasse calculation evaluates this generator as
`- zmodToQZ (l^r) 1`.  Since `InvNormalised` makes the chosen invariant map
bijective, every local `H2` class is uniquely a scalar multiple of this
generator; `invMatch_nsmul_B` transports that scalar identity through the
cochain comparison.  Thus `invCmp` applies to all classes, rather than only
to the selected generator.

Finally, `ptfsHyp_of_cmp` combines the nine-term and Sha comparison outputs.
`Bridge.poitouTateNormalised_of` transports the result from a finite subfield
model to an arbitrary number field/algebraic closure, constructs a normalised
local invariant family, and appends `VanishAll` for cohomology in degrees at
least three.  The remaining descendants to audit in this presentation are
now only the field/local-model construction underlying `FoundData` and the
final `VanishAll` import.

Those final descendants are now closed as well.  The global group comparison
restricts automorphisms to the maximal extension unramified outside `S`,
proves surjectivity, identifies its kernel with the defining normal subgroup
of `GS`, and obtains continuity of the inverse from compact-to-Hausdorff
topology.  The local comparison chooses, for every place, the standard
equivalence between the completed algebraic-closure Galois group and the
decomposition group and proves the local/global embedding square pointwise.
The representation model is the explicit `gcRep` continuous-cochain model
pulled back along the global group equivalence.

For the dual field of `FoundData`, the proof first shows that the selected
primitive `l^r`-th root lies in the maximal `S`-unramified extension.  It then
builds the additive equivalence `ZMod (l^r) -> rootsOfUnity` by
`c |-> zeta^c`, verifies the cyclotomic Galois action element by element, and
uses this equivalence to construct the twisted-dual representation.  The
evaluation compatibility is the exact formula
`eD(f)(eM(m)) = zeta^(f(m))`, not merely a nondegeneracy assertion.

Finally, `VanishAll` transports an arbitrary number field and its
unramified-outside-`S` Galois group to a finite-subfield model, preserving the
places above `l`.  The all-degree cohomology dictionary gives explicit
additive equivalences after this transport.  The already audited restricted-
ramification result gives `cd_l <= 2`; for an `l^r`-torsion coefficient module
and degree at least three, the proof decomposes into primary components and
kills each component by cohomological dimension.  This argument is
independent of the normalised Poitou--Tate conclusion, so there is no
circularity.  The separate normalised/additive Poitou--Tate presentation is
therefore closed at the source-proof level.

The source route actually used by the Global Euler theorem has now been
identified more precisely.  `PoitouTateDualityHypotheses.nineTerm` transports
the three defining exact sequences of compact-support cohomology across the
perfect compact duality map.  Compatibility of compact cup product with the
local-to-compact map identifies the transported middle arrow with the sum of
local duality pairings.  Compact-support `H0` is forced to be trivial using
duality against global `H3`, giving the first injection; global `H3`
triviality gives the final surjection.  The nine displayed arrows are thus
three applications of one exact-stage lemma plus these two endpoints.

The cardinality identity used in `finrank_H2_euler_formula` only consumes the
last exact stage.  It factors global `H2` into its Sha kernel and restriction
image, identifies that image with the kernel of the local-dual map, and uses
surjectivity of the latter to factor the product of local `H2` cardinalities.
Local duality then replaces each local `H2` cardinality by the cardinality of
the corresponding dual `H0`.  This is an exact finite-group count, with no
Euler-characteristic assumption hidden in it.

For general coefficient exponent `N`, compact duality is reduced prime by
prime.  The prime-power dualizing subrepresentation maps into the `N`-torsion
roots, and postcomposition gives an equivalence on dual modules killed by
that prime power.  For a module killed by a divisor of `N`, the coprime-factor
case splits it into two scalar-image subrepresentations using a Bezout
identity; compact duality for both summands recombines by additivity.  Hence
the only arithmetic base case is a prime power.

At a prime power, `exists_compactDualityHypotheses_gs` chooses an open subgroup
fixing all relevant roots of unity.  It proves compact corestriction in degree
three surjective from the coinduction trace short exact sequence and the
vanishing of compact-support `H4`.  An open subgroup is represented by a
finite number-field level.  Mackey/base-change equivalences transport the
level pairing back to that subgroup; the two trace maps can differ only by a
unit of `ZMod n`, so bijectivity is unchanged.

The degree `(1,2)` level pairing is proved nondegenerate on both sides rather
than inferred from equal cardinalities.  For the left kernel, a nonzero
one-cocycle is converted to a nontrivial continuous character, global class
field theory supplies an idele-class argument on which it is nontrivial, and
an `S`-unit datum representing a coprime multiple allows cancellation in
`ZMod (ell^k)`.  For the right kernel, compact Kummer surjectivity first writes
the class as `S`-unit data.  Vanishing against every cocycle says every
homomorphism from the idele class group to `ZMod n` kills that datum; the
quotient-by-`n` argument therefore makes it `n`-divisible.  A second coprime
`S`-unit lift and the fact that roots-of-unity compact cohomology is killed by
`n` force the original class to vanish.  The cohomological-dimension bound
`cd_p G_S <= 2` supplies global `H3` and compact `H4` vanishing; it is reduced
to the already audited `S`-unit/roots-of-unity degree-three vanishing and is
stable under open subgroups.

The passage from this `(1,2)` base pairing to every complementary degree has
now also been checked.  Degree `(0,3)` is calculated explicitly from the
cyclic `H0` generator and bijectivity of the compact invariant; `(3,0)` follows
from global `H3` and compact `H0` being subsingletons.  For `(2,1)`, vanishing
against all compact degree-one classes first forces every local restriction to
vanish by local duality.  Compact-support exactness lifts the class, and the
cup-product swap identity plus the already perfect `(1,2)` pairing kills that
lift, proving injectivity.  Surjectivity constructs prescribed local
functionals place by place, checks their sum obstruction vanishes, lifts by
the compact exact sequence, and corrects the remaining global functional with
the `(1,2)` perfect pairing.  The sign in the swap is proved at cochain level
by a reversal homotopy and is `+1` in bidegrees `(1,2)`.

`gsPoitouTateDualityHypotheses` then supplies the remaining fields directly:
global and compact cohomology finiteness, global `H3` vanishing, compatibility
of the compact invariant with the sum of local invariants, and surjectivity of
the local pairing.  Prime-power duality is assembled to exponent `N` by the
primary devissage described above.  Consequently the complete Poitou--Tate
route actually used by Global Euler, including its nine-term and cardinality
consequences, is closed at its declared source interfaces.  A separate audit
of the repository's normalised/additive presentation remains, because it may
be consumed elsewhere in the full RH dependency graph even though it is not
an open dependency of this Euler calculation.

## Completion frontier

1. [closed] Read and close the local Euler-characteristic chain.
2. [closed] Read and close the local-finiteness chain.
3. [closed] Close the immediate descendants of the local Tate proof.
4. [closed] Audit the global-finiteness dictionary and its `H1`/`H2` inputs.
5. [closed] Audit `X.lemmaX`, ratio-one assembly, and the global Euler
   conversion, including the Poitou--Tate route used by its `H2` formula.
6. [closed] Reconcile and audit the separate `foundData`, `nineAdd_core`,
   comparison, and normalisation presentation of Poitou--Tate.
7. Reconcile all six source routes with the eventual compiled constant and
   axiom closure.
