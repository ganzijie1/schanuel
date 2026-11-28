# III1 uniform Selmer bound: methodology, uniformity, and remaining evidence boundary

Date: 2026-11-25

## 0. Scope and evidence labels

This note audits the whole `CountV` method, not merely the final bound.  It
separates four outputs for every component:

1. **proof role**: what input is consumed and what output is produced;
2. **reusable mechanism**: the argument pattern independent of the RH object;
3. **migration tool**: a concrete interface that can be reused elsewhere;
4. **failure boundary**: the precise hypothesis whose loss breaks the method.

Evidence labels are the same as in the main methodology ledger:

- **M**: the relevant source definitions and the main mathematical proof have
  been read and reconciled;
- **L**: an interface or dependency has been located, but its full descendant
  proof-term ledger has not been closed;
- **V**: exact kernel-checked build evidence is available;
- **H**: a proposed transfer, not a theorem of the RH source.

No item below is marked `V`.  The local reproduction build is not presently
available, so source-level closure must remain distinct from compiled closure.

## 1. Correct statement of the uniform phenomenon

The phrase "uniform Selmer bound" is potentially misleading.  The source does
**not** prove a family-independent absolute bound on

```text
dim Selmer(j), dim Ob(j), or dim of the deformation ring.
```

It proves a uniform *relative* identity

```text
dim Selmer(j) - dim Ob(j) = defect(j),
```

where `defect(j)` is the fixed finite table

```text
j = -1       : -1
j = 1 or 2   :  1
otherwise    :  0.
```

The potentially large Selmer and obstruction dimensions are then used on
opposite sides of the weighted presentation:

```text
Selmer dimension  -> enough tangent variables,
Ob dimension      -> at most that many independent relations.
```

Their common bulk cancels.  What is uniform is the residual defect, the finite
weight window, and the outer numerical exponent.  This is the exact sense in
which the method separates the bound from moduli bulk.  Evidence: **M**.

## 2. The deformation complex before counting

### 2.1 Weightwise tangent space

For each matrix weight `j`, the residual adjoint representation is restricted
to the concrete weight piece `Gb(k,j)`.  The source proves that the transpose-
involution preserves this piece, so `gbar j` and every local restriction
`gloc j v` are honest representations rather than projected bookkeeping.

The local condition `ZL(j,v)` is also concrete:

- away from the distinguished place, cocycles vanish on the prescribed
  unramified kernel;
- at the distinguished place, negative weights are coboundaries;
- at weight zero, cocycles vanish on inertia.

The global Selmer tangent space is

```text
selmerCocycles(j)
  = Z1(gbar j) intersect all res_v^{-1}(ZL(j,v)),

Selmer(j)
  = selmerCocycles(j) / B1(gbar j).
```

**Proof role (M).** It identifies actual first-order deformations satisfying
all local conditions and divides out infinitesimal global conjugation.

**Reusable mechanism (M).** Put local conditions inside a subcomplex before
taking cohomology.  Do not estimate an unrestricted tangent space and subtract
local conditions afterward.

**Migration tool (H).** A `LocalConditionSubcomplex` interface containing
restriction maps, local tangent submodules, and functoriality under base
change.  This is the correct input for a mapping-cone count in another problem.

**Failure boundary (M).** If the local condition is not stable under
first-order gauge change or restriction, the intersection above is not the
tangent space of the intended deformation functor.

### 2.2 Framing and the obstruction quotient

The framed two-cocycle space consists of pairs

```text
(global multiplication defect, local comparison one-cochains)
```

such that the global component lies in `Z2`, every local component is
continuous, and its local coboundary equals the restricted global defect.
Framed coboundaries combine:

1. one global continuous one-cochain, mapped to its global coboundary and all
   local restrictions; and
2. arbitrary local members of `ZL`, inserted only in the local component.

`Ob(j)` is the quotient of these framed cocycles by framed coboundaries.

The marking and normalization remove stack-like automorphisms.  At the final
lifting step, `normalised_unique` shows that two normalizations differ by one
torus scalar; a lifted scalar gauge restores the marked normalization.

**Proof role (M).** `Ob(j)` is the exact recipient of the failure of a global
set lift to multiply while matching the chosen local lifts.

**Reusable mechanism (M).** Frame first, then record a *relative obstruction
pair*.  This retains both the global multiplication defect and the local
comparison defect, so correction of one cannot silently destroy the other.

**Migration tool (H).** A `FramedObstructionPair` record with global `Z2`,
local comparison cochains, local-condition coboundaries, and a normalization
gauge.  This is stronger than a bare `H2` dimension.

**Failure boundary (M).** Without a rigid marking or a controlled residual
gauge group, equal deformations can have positive-dimensional stabilizers.
Then relation counts mix genuine equations with orbit directions.  Likewise,
an unframed global `H2` does not encode preservation of local conditions.

## 3. Six-term mapping cone and bulk cancellation

`selmerComplex_finite_and_euler_characteristic` constructs an explicit
six-term linear sequence from:

```text
global continuous C1
  -> global Z1
  -> product of local Z1/ZL
  -> framed Ob
  -> global H2
  -> product of local H2.
```

The arrows are restriction, insertion of a purely local framed cocycle,
forgetting the local component, and degree-two global-to-local restriction.
The kernel-image identities are proved from the definitions.  Final
surjectivity is the normalized Poitou--Tate lifting of arbitrary local `H2`
classes by one global `H2` class.  The resulting Euler identity is

```text
dim Selmer - dim Ob
  = dim H1_global - dim H2_global
    + sum_v (dim H2_v - dim Z1_v + dim ZL_v).
```

**Proof role (M).** It removes all cochain dimensions shared by the tangent
and obstruction problems before any numerical estimate is made.

**Reusable mechanism (M).** Mapping-cone Euler cancellation: common ambient
cochains are allowed to be huge because they occur with opposite signs.  Only
the boundary conditions and cohomology of the cone survive.

**Migration tool (M/H).** The source supplies a concrete six-term cone ledger
at **M** level.  Its abstract migration is a **H**-level tool: require explicit
maps and kernel-image proofs, then expose only the residual Euler terms to the
counting layer.

**Failure boundary (M).** A dimension formula without an exact sequence is
not sufficient.  Failure of degree-two global-to-local surjectivity adds a
dual Selmer correction.  Misaligned local shifts or a nonfunctorial `ZL`
produces a false cancellation.

## 4. Arithmetic specialization to a fixed defect

`hostFrame_count` supplies finiteness, global and local Euler characteristic,
and normalized Poitou--Tate inputs.  `hc_count` then evaluates every surviving
term:

- at tame places, restriction to inertia plus an explicit averaging argument
  cancels the local correction;
- at the distinguished place, negative weights give `ZL=B1`, positive
  weights give `ZL=Z1` with local `H2=0`, and weight zero is computed from
  inertia and complex-conjugation invariants;
- `Gb(j)` has dimension `(3-|j|).toNat`;
- the complex-conjugation fixed subspace has dimension one exactly for
  `j=-1,0,1` and zero otherwise.

This yields the fixed defect table in Section 1.

**Proof role (M).** It turns the abstract cone Euler characteristic into a
bounded boundary correction independent of the size of the global moduli
space.

**Reusable mechanism (M).** Split local terms by geometric role: unramified
places cancel by inflation/restriction; exceptional places are evaluated by a
finite weight table; archimedean involutions contribute fixed eigenspaces.

**Migration tool (H).** A `DefectTable` certificate containing a finite weight
support, local cancellation lemmas, exceptional local tables, and the real-
place involution calculation.

**Failure boundary (M).** This is not dimension-free in arbitrary rank.  The
fixed table uses the three-dimensional adjoint matrix weights and the selected
local normal forms.  Growing representation rank, number of exceptional
places, or weight width can make the residual defect grow even though the
cochain bulk still cancels.

## 5. From obstruction dimension to relation count

The universal deformation algebra is presented by an adapted weighted formal
power-series algebra.  For each weight `j`, `exists_relations` isolates the
relation space using a finite truncation and a homogeneous auxiliary ideal.
The key inequality is proved by contradiction:

```text
too many kernel relations
  -> choose a nonzero dual functional avoiding Ob(j)
  -> realize it as an actual noninjective square-zero extension
  -> lift the residual representation locally and globally
  -> correct the framed cocycle by a coboundary
  -> obtain a strictly thicker admissible deformation
  -> universality gives a section
  -> minimal weighted coordinates force injectivity
  -> contradiction.
```

The functional is not left abstract.  Its kernel defines a quotient of the
small-extension source, and the induced residue-field embedding proves the
new extension is square-zero and genuinely noninjective.  The corrected lift
is then restored to the marked normalization by the torus gauge.

**Proof role (M).** It converts `dim Ob(j)` into a bound on the number of
weight-`j` equations of the universal deformation ring.

**Reusable mechanism (M).** Constructive obstruction counting: a violated
dimension inequality must produce a real thickening that contradicts
universality, not merely a formal dual vector.

**Migration tool (M/H).** At **M** level the source provides the pattern
`functional -> quotient small extension -> corrected lift -> contradiction`.
Its reusable API is **H** until reimplemented for another deformation
category.

**Failure boundary (M).** The argument fails if the obstruction functional
cannot be realized by a square-zero algebra, if local conditions are not
stable under first-order correction, or if the chosen coordinates are not
minimal enough to turn a section into injectivity.

## 6. Local lifting and correction as a separate tool

The three local branches are not hidden smoothness assumptions:

- unrestricted places use a coprime complement and preserve inertia
  triviality;
- bad diagonal places use unit eigenvalue separation and a canonical
  Hensel-lifted eigenbasis;
- the distinguished tame place lifts the torus from Frobenius and corrects
  the strict-upper-triangular multiplication defect by a one-cochain.

For the global lift, associativity makes the set-lift defect a two-cocycle.
Local genuine lifts make the comparison defects local coboundaries.  A
functional whose framed class vanishes yields a global correction cochain and
local gauge corrections.  The corrected matrices are verified against each
local condition.

**Proof role (M).** It establishes that annihilating the framed obstruction
class actually produces an admissible deformation.

**Reusable mechanism (M).** Local normal form plus defect correction: lift the
rigid semisimple part, express the nilpotent failure as a cocycle, and correct
only the weights where cohomology allows it.

**Migration tool (H).** A library of square-zero gauge identities, functorial
canonical eigenframes, and weightwise local stability lemmas.

**Failure boundary (M).** Repeated residual eigenvalues destroy the canonical
frame; unsupported weights need no correction, but a supported weight with
nonzero local `H2` can be a genuine obstruction.  A set lift without local
constancy is unusable for continuous cohomology.

## 7. Cotangent length and point counting

After variables and relations are balanced weightwise, `Abs.coord_count`
uses the adapted presentation and the finite weight window.  The `(-1)`
cotangent length `V` simultaneously controls:

- every injected Selmer-type module, through
  `length_le_cotLen_of_injective_tangent_map` / `mprime_coord`; and
- the number of selected characteristic-zero points, through an orbit-
  vanishing estimate.

It returns the exact inequality

```text
V <= 2 * e(O) * sum_i valuation(trace(r_i)-trace(r_Eis)).
```

There is no asymptotic constant depending on the deformation ring in this
step.

**Proof role (M).** It changes a cohomological deformation problem into one
scalar valuation sum while retaining an injection of the relevant Selmer
length into the same cotangent budget.

**Reusable mechanism (M).** One-budget counting: tangent modules, equations,
and point separation are all charged to a single cotangent length after bulk
cancellation.

**Migration tool (H).** An adapted weighted-presentation API with five
checkable hypotheses: finite truncation, relation budget, tangent injection,
orbit derivative control, and a nonvanishing scalar coordinate.

**Failure boundary (M).** Separate length bounds for different coordinates do
not combine automatically.  The scalar trace coordinate must be nonzero on
every rigid selected point, and its derivative must span only the controlled
orbit direction.

## 8. Noncircular uniform constants

### 8.1 Quantifier audit

The final `CountV` conclusion uses `CountShape`.  Its quantifiers are ordered
as follows:

```text
for every character psi,
  there exists C,
    for every Host h with h.chi=psi,
    for every tower cutoff t, algebraic closure, prime l,
    coefficient ring c, level exponent e, and point in the Case-V family,
      VLe <= (l * h.N * e)^C.
```

Thus `C` is chosen before the host, tower cutoff, prime, coefficient ring,
level exponent, deformation ring, and selected point family.  Evidence: **M**.

The dense-threshold source uses the stronger `HostNumber_s`:

```text
for every quadratic CM field K,
  there exists C,
    for all Omega,l,c,N,e,psi,host data,frames and point families, ...
```

`hostNumberUE_alt` obtains constants `a,b` from `NumberU3U_s` after fixing
only `K`, and chooses explicitly

```text
C_host = 2*a + 1 + b + 3.
```

`countV_of_finiteness_duality_euler_host` fixes the Gaussian quadratic field
through the quartic-character kernel, applies this host estimate, and returns

```text
C_CountV = C_host + 1.
```

The added `1` comes from the elementary conversion of
`V <= 2*e(O)*valuation-sum` into a power of `l*N*e`.  The selected auxiliary
prime satisfies an explicit polynomial bound and is absorbed in the `+3`
part of `C_host`.  Evidence: **M**.

### 8.2 Circularity audit

At the main-source level, the numerical loop is acyclic:

```text
NumberU3U_s constants a,b
  -> HostNumber_s trace-valuation exponent
  -> abstract_count exact cotangent/valuation inequality
  -> CountV exponent C_host+1.
```

`abstract_count` does not call `CountV` or introduce a family-dependent
exponent.  `HostNumber_s` bounds arbitrary already-selected rigid point
families and does not use the cotangent length it will later control.
The Selmer/obstruction step contributes exact dimensions, not a hidden
numerical constant.  Therefore the previously listed "final noncircular
family-uniform constants" gap is **closed at the main source-interface level
(M)**.

### 8.3 What remains open

The following evidence remains **L**, not `M` or `V`:

1. exact compiled proof-term closure of the complete `CountV` descendant
   graph in the present workspace;
2. full all-declaration audit below the `NumberU3U_s` supplier, including all
   norm, automorphy, and auxiliary-prime descendants that establish the
   constants `a,b`;
3. full all-declaration closure below the global/local finiteness, Euler
   characteristic, local Tate duality, and normalized Poitou--Tate suppliers;
4. a machine-extracted dependency check ruling out an indirect import cycle,
   beyond the source-level call graph audited here.

These are fidelity and compiled-closure gaps.  They are not a remaining gap
in the visible quantifier order or the visible formula for the uniform
exponent.

## 9. Compact methodology ledger

| Component | Proof role | Reusable mechanism/tool | Failure boundary | Evidence |
|---|---|---|---|---|
| Weightwise tangent | actual locally admissible first-order deformations | local-condition subcomplex | nonfunctorial local conditions | M |
| Framing | removes automorphisms and retains local comparison data | relative framed obstruction pair | uncontrolled stabilizer/gauge | M |
| Six-term cone | cancels common cochain bulk | exact mapping-cone Euler ledger | no exactness or no PT surjectivity | M |
| Host specialization | replaces Euler residue by a fixed defect table | tame cancellation + exceptional weight table | rank/weight/place set grows | M |
| Relation count | bounds equations by obstruction dimension | realized square-zero thickening contradiction | functional not realizable or lift unstable | M |
| Local correction | converts vanishing obstruction into a true lift | normal form + weightwise cocycle correction | repeated spectrum or surviving local H2 | M |
| Cotangent count | charges tangents, equations and points to one length | adapted weighted presentation | no common scalar separator | M |
| Uniform exponent | removes family dependence from the outer bound | quantifier-order audit + explicit exponent ledger | constants chosen after host/point data | M at main interface; L below suppliers |
| General transfer | bulk-equal/boundary-small paradigm | framed cone + one-budget counting | no replacement for arithmetic duality/rigidity | H |

## 10. Patch recommendations for the main ledgers

### `RH-LEAN-FULL-AUDIT.md`

Replace the III1 status row by:

```text
| III1 | uniform Selmer bound | source-level methodology closed through the
framed obstruction spaces, six-term mapping-cone Euler identity, host defect
table, constructive square-zero relation bound, weighted cotangent count, and
the noncircular outer exponent (`C_host=2a+1+b+3`, `C_CountV=C_host+1`) |
exact compiled closure and all-declaration audit below `NumberU3U_s`,
Poitou--Tate/Euler/local-duality, automorphy/norm, and auxiliary-prime
suppliers remain |
```

### `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md`

After the current framed mapping-cone discussion, add three corrections:

1. the theorem controls `dim Selmer - dim Ob`, not either dimension
   absolutely;
2. `Ob` bounds relations while `Selmer` supplies tangent variables, so their
   common moduli bulk cancels before point counting;
3. the visible family-uniform exponent is noncircular at source level; only
   deep supplier and compiled closure remain open.

The priority list should therefore rename III1 from "final uniform constants
to recheck" to "deep supplier and compiled closure for an already
source-audited uniform exponent".

## 11. Transfer conclusion

The genuinely new paradigm extracted from III1 is not "Selmer groups are
small."  It is:

```text
large tangent bulk and large obstruction bulk may both remain;
place them in one framed exact complex;
use Euler characteristic to cancel the common bulk;
realize any excess relation direction as an actual thickening;
then charge the surviving boundary defect to one cotangent/valuation budget.
```

This is potentially useful outside Galois deformation theory.  What does not
transfer automatically is the arithmetic energy that closes the cone:
Poitou--Tate surjectivity, Euler characteristic formulas, local cohomology
vanishing, rigidity, and the uniform trace-valuation estimate all require a
new analogue in the target theory.
