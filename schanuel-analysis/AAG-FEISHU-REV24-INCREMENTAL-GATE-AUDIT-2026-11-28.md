# AAG Feishu revision-24 incremental gate audit

Date: 2026-11-28

Source audited: Feishu document `XIyxd9hcPoYqpBxPBfYcEELdnIg`, revision 24,
the arithmetic-algebraic-geometry frontier-tool catalogue.

## 0. Verdict

The revised catalogue is a useful taxonomy, not a theorem supplier.  Relative
to the existing arithmetic-algebraic-geometry routing, it does not close an
active Schanuel gate.  Its genuine increment is that it separates three
possible object-level interfaces more precisely:

```text
BKF/FF MODIFICATION OWNING THE LITERAL SMITH POLYGON: NOT CONSTRUCTED
DERIVED DEFORMATION COMPLEX OWNING ROY TRANSVERSALITY: NOT CONSTRUCTED
SELMER LOCALIZATION OWNING THE ACTUAL RETURN MAP:     NOT CONSTRUCTED
NEW INTEGER-HEIGHT INEQUALITY FROM THE CATALOGUE:     NONE
NEW ROY/T2 ARCHIMEDEAN METRIC COMPARISON:             NONE
SCHANUEL PROVED:                                      FALSE
```

The first interface is the only new high-priority candidate.  It refines the
older generic instruction "try prismatic/Nygaard theory" into the exact task
of building a Breuil--Kisin--Fargues modification whose integral elementary
divisors are the elementary divisors of the literal Roy-selected cone.  This
would give a canonical finite-place Harder--Narasimhan polygon.  It would
still not supply the Archimedean Roy/T2 metric comparison.

## 1. Baseline used for the delta

The existing routing already records:

1. the same-object Arakelov saturation identity and exact product-formula
   cancellation of fixed scalar content;
2. the open Roy/T2 comparison with the literal transported Schur metric;
3. the equivalence between bounded residual homotopy and bounded Smith depth;
4. the absence of a prismatic realization of the literal selected cone;
5. the absence of a Taylor--Wiles deformation ring, Hecke action, level tower,
   or control theorem;
6. the fact that condensed/solid completion preserves finite Smith data;
7. the fact that Ax--Schanuel, o-minimality, Langlands and Chabauty do not by
   themselves produce the required primitive integer-height inequality.

Accordingly, a catalogue item counts as an increment only when it specifies
a new object and a comparison map to the literal lattice, rather than merely
providing another language for slopes, torsion, or exactness.

## 2. Genuine increment: BKF modification rather than a generic prism

The revision distinguishes Breuil--Kisin modules, Breuil--Kisin--Fargues
modules, `A_inf` cohomology, the Fargues--Fontaine curve and local p-adic
Shtukas.  This permits a sharper proposed interface.

### `LiteralRoyBKFModification`

For every active packet and labelled prime `p`, construct a finite free BKF
module `M_(N,p)` and a modification

```text
M_(N,p)[1/mu]  --u_(N,p)-->  M'_(N,p)[1/mu]
```

with fixed integral bases such that:

1. a specified integral specialization of `u_(N,p)` is the primitive
   residual Roy map `Phi_q|X_Roy`, not merely a rationally equivalent map;
2. the lengths of the modification at the distinguished point equal the
   Smith exponents of that literal matrix;
3. the Frobenius and Nygaard filtrations have a packet-uniform width or slope
   gap strong enough to imply `max Smith exponent=o(N)` (or the exact required
   subcritical bound);
4. comparison maps preserve the selected row labels, source plane,
   saturation, and determinant line.

If these clauses were proved, Fargues--Fontaine HN theory could turn the local
Smith-depth problem into a geometric slope problem.  This is more precise
than the previous generic prismatic proposal because a BKF modification
simultaneously remembers an integral lattice, Frobenius, and a modification
divisor.

There are two hard mismatches:

* the literal exponential jet matrix has no canonical semilinear Frobenius or
  geometric `A_inf` owner;
* a BKF/FF polygon is p-adic and supplies no real Euclidean norm.  Even a
  successful construction would leave the Roy/T2 Schur-metric bridge open.

Almost mathematics cannot repair the first mismatch.  "Almost zero" torsion
does not bound ordinary valuation depth in the selected integral lattice and
can erase exactly the finite index that the proof must retain.

## 3. Genuine increment in formulation: derived deformation ownership

The revised list separates pseudorepresentations, universal deformation
rings, derived deformation theory and Taylor--Wiles--Kisin patching.  This
suggests a precise obstruction-complex test rather than a generic invocation
of patching.

### `RoyTransversalityDeformationProblem`

One would need a deformation functor `Def_Roy` and a perfect cotangent complex
`L_Roy` for which

```text
H^0(L_Roy^vee) = allowed literal Roy source motions,
H^1(L_Roy^vee) = failure of RoyKernelTransversality,
```

and whose localization differential is the actual primitive residual map.
Auxiliary labelled primes would then have to give regular parameters whose
Koszul complex kills this same `H^1`, while the patched integral module stays
finite free and its specialization preserves the literal source plane and
metric determinant line.

This interface would target the right obstruction.  Nothing in revision 24
constructs it.  Pseudorepresentations only reduce representation data to
traces after a Galois representation/deformation problem exists; the Roy
Krylov moments are not presently traces of such a representation.  Likewise,
Taylor--Wiles numerical criteria do not apply without a deformation ring,
dual Selmer group, Hecke module and control theorem.  Therefore this is a
medium-priority invention target, not a current inequality supplier.

## 4. Lower-priority increment: Selmer localization as a same-object test

The revised list makes the Chabauty chain more explicit:

```text
unipotent fundamental group
 -> Selmer variety
 -> localization map
 -> Coleman iterated integrals
 -> residue-class sieve.
```

This is structurally closer to the same-object return problem than the broad
label "nonabelian Chabauty" suggests.  A potentially useful interface would
be:

### `KummerSelmerRoyLocalization`

Construct a Kummer/one-motive or unipotent object attached to the same
exponential packet such that the differential of global-to-local Selmer
localization is integrally identified with `Phi_q|X_Roy`, and prove an
integral regulator-height estimate for its cokernel.

The construction would combine global compatibility with several local
conditions and could in principle certify that the selected plane is not
deep in the local kernel.  At present every decisive clause is missing:

* no algebraic curve or motive has the literal Roy packet as its localization
  differential;
* Chabauty dimension inequalities give finiteness/cutting, not uniform Smith
  depth or a bound for every primitive exterior class;
* Coleman and iterated-integral formulae are p-adic and do not identify the
  actual real Roy/T2 norm;
* a Mordell--Weil sieve combines residue exclusions but does not create the
  required short integral lift.

This is therefore exploratory and lower priority than the BKF interface.

## 5. Items whose refined descriptions do not change routing

| revision-24 family | delta assessment | reason at the active gate |
|---|---|---|
| Hermitian vector bundles, adelic line bundles, arithmetic intersection | already active | They correctly type the common determinant line and product formula, but average degree does not bound the last/adjacent quotient minimum. |
| Arithmetic Riemann--Roch, heights, equidistribution | already audited | They control total or asymptotic height.  The gate is a finite, selected primitive quotient and a strict adjacent Pluecker/metric comparison. |
| Prismatic cohomology, Nygaard, syntomic | refined by the BKF interface above | Without a literal geometric realization they only rename factorial divisibility; rational comparison can erase the required torsion. |
| Fargues--Fontaine curve, local Shtuka, `Bun_G` | new precision, no direct theorem | Their HN slopes require an actual Frobenius/modification object and remain non-Archimedean. |
| Spectral action and geometric Satake | no direct increment | They organize parameters/Hecke modifications after a Langlands object exists; no literal lattice- and metric-preserving realization is known. |
| Condensed/solid modules and analytic rings | already audited | For a finite free matrix they preserve Fitting ideals and Smith exponents; exact completion is not quantitative transversality. |
| Cotangent complexes and derived intersections | already active as typing | They expose Tor/obstruction groups, but do not make their lengths subcritical without a transverse construction. |
| Motives, motivic cohomology, motivic local Langlands | downstream | Compatible realizations would be valuable only after a common geometric owner has been built. |
| Ax--Schanuel, Pila--Zannier, o-minimality | already audited | They can exclude characteristic-zero special loci but do not produce a primitive unit minor or integer-height bound. |
| Quadratic/nonabelian Chabauty | refined by the Selmer interface above | It cuts rational points under geometric and dimension hypotheses, not all primitive quotient directions. |
| Anabelian geometry, Frobenioids, IUT | no usable increment | No accepted theorem here supplies the literal integer-height or metric comparison; IUT must not be used as an established abc/Szpiro input. |

## 6. Recommended order

```text
1. LITERAL ROY/T2 SCHUR METRIC COMPARISON
2. LiteralRoyBKFModification at one selected prime and one emitted Roy plane
3. test whether its FF/BKF polygon exactly reproduces the computed Smith polygon
4. only after (2)-(3), seek a uniform Nygaard/Frobenius slope bound
5. pursue derived deformation or Selmer localization only if an actual
   Galois/motivic owner of the literal packet is constructed
```

The catalogue optimization therefore improves the naming of two possible
owners, but does not alter proof status.  The immediate work remains concrete:
emit the actual Roy source matrix, compute its adjacent Smith data, and make
the Roy/T2 norm comparison on the same saturated determinant line.

## 7. Updated target after the derivative-orbit theta theorem

The later high-precision derivative-orbit construction makes the proposed
BKF interface more concrete.  Its input should no longer be an arbitrary
emitted Roy plane.  It should be the integral row module generated by

```text
P,DP,...,D^(2r-1)P,
T=nu-2r+1,
ell_L(X),                 L=nu+1,
Beta_(r,T,L)(Q;X).
```

For each selected prime, a useful `LiteralRoyBKFModification` must reproduce
the Smith polygon of these exact high-precision rows, including the
valuations of the common `(L-1)!`, the evaluation-node factors and the first
nonzero derivative `c=(D^nu P)(0,1)`.  It must also identify primitive
content before summing local lengths.  A rational or isogeny-level
comparison is insufficient because it erases precisely these factors.

This is a sharper possible finite-place owner for the remaining height gate:
the same-label rank `2r` is already algebraically proved for the redesigned
packet.  Revision 24 still supplies neither the modification nor the
comparison theorem, and a BKF polygon would still not identify the real
Roy/T2 conditional Gram.  Accordingly the arithmetic-geometry route is now
classified as a precise candidate for common-factor accounting, not as a
proved height inequality.

## 8. Recheck after the halo and exterior-content audits

The Feishu document still reports revision `24`; this is a re-routing of the
same catalogue, not a claim of a new source revision.  Two later exact audits
sharpen its role.

First, the hoped-for exterior-content identity
`F_L^(r-1) | Delta_r(C_L)` is false.  Large primes `L/2<q<L` admit explicit
Vandermonde unit minors, so primitive saturation does not turn the rowwise
factorial into a once-paid scalar.  Arakelov degree, arithmetic
Riemann--Roch, BKF slopes, and Nygaard filtration cannot be cited to reverse
this literal Smith computation.

Second, the relative precision extension is genuinely smaller.  With
`F_M=(M-1)!`, `L=T+2r`, and `R=F_L/F_T`, the based coefficient tables satisfy
`C_L[:,0:T]=R C_T`.  Conditional on an old `F_T^r` owner on the same based
determinant line, the new clearing cost is only
`r log R=O(r^2 log T)`.  The associated mapping cone is not acyclic: it has a
free halo cokernel, a nontrivial node-fold kernel, and a new Schur metric.

Thus the optimized arithmetic-geometry catalogue has one precise current
assignment:

```text
ARITHMETIC RIEMANN--ROCH / ADELIC LINE:
  own and compare the old F_T^r determinant line and its real metric;
BKF / NYGAARD:
  reproduce the literal finite-place Smith polygon, if a geometric owner
  can be constructed;
DERIVED / SIX-FUNCTOR FORMALISM:
  provide a halo-return augmentation and node-fold comparison on the same
  object;
NONE OF THE ABOVE:
  supplies these constructions merely from the catalogue.
```

## 9. Recheck after the single-prime confluent redesign

The Feishu source remains revision `24`.  Re-reading its complete current
text does not reveal a new theorem beyond the catalogue already audited, but
the proof design has changed enough to reroute its useful interfaces.

The high-precision packet no longer needs `r` distinct nodes.  Its Hasse
Wronskian has nonzero constant term; after clearing denominators one may
choose one prime `p>L` at which that constant is a unit.  The labels
`(p,0),...,(p,r-1)` then give the required paired rank `2r`.  On the shared
halo `Poly_<2r`, translation to Hasse jets at `p` is upper triangular with
unit diagonal and inverse given by translation by `-p`.  Consequently the
multinode Cech fold and its gcd collapse are avoidable on this redesigned
packet.

This gives the revision-24 tools a narrower assignment:

```text
BKF / NYGAARD / INTEGRAL p-ADIC HODGE:
  possible finite-place owner for the one-prime Hasse filtration, but only
  after a literal comparison with the selected T4 lattice is constructed;
ARAKELOV / HERMITIAN VECTOR BUNDLES:
  possible owner of the full determinant line and its real metric, but an
  average slope cannot replace the missing projected cross pairing;
DERIVED / CONDENSED FORMALISM:
  useful for preserving the exact cone and completion, but unnecessary as a
  substitute for the now-unimodular algebraic halo return;
GALOIS PATCHING / SHTUKA / LANGLANDS / CHABAUTY:
  unavailable until an actual representation, moduli problem, or Selmer
  localization realizing the literal Hasse packet has been constructed.
```

The exact remaining arithmetic-geometric target is therefore
`SinglePrimeWeightedHaloBridge`: emit the based old and halo maps on the same
Hasse labels, compute the actual cross block `S_0^t G_T2 S_H`, project the
halo against the old image, and book its quotient divisor and real Schur
determinant on one saturated line.  No item in revision 24 supplies that
cross block from marginal Gram, Smith, or rank data alone.
