# RH infinite-determinant transfer audit

## Question

`FINITE-RANK-SELECTOR-AMORTIZATION-BARRIER.md` leaves a possible escape through
an infinite-dimensional determinant or a slope construction that aggregates
many Roy jets while paying arithmetic normalization only once.  This audit
asks whether the RH Lean corpus already contains that interface.

## Source slice inspected

The following six source files were read in full (443 lines total):

```text
Development/AbelianVarietyTheory/Proofs/DivisorProofs/
  AdjointDetTraceClassFunction.lean                         88
Development/AutomorphicArithmetic/Foundations/Convolution/
  PowerSumTraces/DecayTraceClass.lean                      63
  PowerSumTraces/DecayTraceClassAlt.lean                   53
Formalism/LogSumExpBounds/
  NuclearBound.lean                                        42
  CharacterSumPhase/NuclearNormBoundHolds.lean             55
Development/AbelianVarietyTheory/Proofs/TwistedOperators/
  HilbertTensorTraceClassHasTraceProd.lean                142
```

The already completed 69-file Harder--Narasimhan audit in
`RH-LEAN-TOP-CHAIN.md` was used for the finite-lattice side.  A focused source
search found no definition or theorem for a Fredholm determinant, a
regularized determinant, or an arithmetic determinant of a trace-class
operator.

## What the corpus really supplies

### Trace-class factorization

`DecayTraceClass.lean` proves that a cuspidal convolution composite is trace
class by writing it as the product of two Hilbert--Schmidt operators.  This is
an analytic summability result.  It does not construct

```text
det(I+T)=sum_k tr(exteriorPower^k T)
```

or control the arithmetic nature of its coefficients.

`DecayTraceClassAlt.lean` packages trace-class hypotheses, spectral bands, and
trace sums.  Again its output is a trace estimate, not a nonzero integral
determinant.

### Finite matrix determinants

`AdjointDetTraceClassFunction.lean` has a misleading filename for the present
purpose.  Its determinant is the ordinary finite determinant of a physical
matrix, and its separate trace statement is for a finite-dimensional
representation.  There is no trace-class Fredholm determinant in that file.

### Nuclear and tensor estimates

`NuclearBound.lean` and `NuclearNormBoundHolds.lean` prove the finite Hermitian
matrix inequality

```text
sum_j |lambda_j| <= sqrt(rank Y) * HilbertSchmidtNorm(Y).
```

This can bound spectral mass but contains no lattice, denominator, or
distinguished-place input.

`HilbertTensorTraceClassHasTraceProd.lean` proves trace-class summability for a
finite tensor construction and the expected product formula for its trace.
It multiplies the factor data; it does not compress their arithmetic
normalizations.  Its behavior is therefore consistent with, rather than an
escape from, the tensor-denominator barrier.

### Harder--Narasimhan slopes

The RH slope library does supply real reusable mathematics: saturation,
covolume degree, supermodularity, canonical HN filtrations, quotient slopes,
and duality.  Its objects are finite-rank arithmetic lattices.  No existing
module joins those lattices to a trace-class Roy-jet evaluation operator or
proves sublinear denominator growth for exterior powers.

## Missing interface

The required bridge can now be stated precisely as an
`ArithmeticNuclearSlopeDeterminant` theorem.  For a Roy coefficient lattice
`L_N` and its simultaneous jet-evaluation map it must provide:

1. a compact/nuclear completion whose finite sections recover the confluent
   Roy matrices;
2. a nonzero exterior/Fredholm coefficient forced by the Khovanskii
   certificate and the assumed algebraic locus;
3. a distinguished-place upper bound accumulating many independent Roy-small
   singular directions;
4. an integral lattice for that coefficient at every finite place;
5. a global height or denominator cost of maximum type, or genuinely
   sublinear in the number of accumulated small directions.

Items 4 and 5 are the essential new content.  Analytic trace class by itself
addresses only item 1 and part of item 3.

## Refined finite-rank target from the curve module

`CURVE-CERTIFICATE-QUOTIENT-LATTICE.md` now supplies the concrete finite object
that was missing when this audit was first written.  For the curve Macaulay
map `Phi_E`, let

```text
Q_E=Phi_E^(-1)(Z*1)/ker(Phi_E).
```

This is a rank-one certificate quotient.  The many translated jets enlarge
the syzygy lattice `ker(Phi_E)`; they do not automatically shorten a nonzero
class in `Q_E`.  The closing estimate is an adelic first-minimum bound for
this quotient under the distinguished evaluation norm.

A second focused inspection found a genuine partial transfer in the RH
`ReciprocityTheory/DualLattices` tree.  `UpSmith.lean` supplies Smith data,
`HasLenCokerDet.lean` identifies local cokernel length with determinant
valuation, and `hasLen_ext'` propagates this invariant through a short exact
sequence.  These theorems can encode the finite-place saturation index of the
constant line in `Q_E`.  They neither attach the evaluation norm at
`(log 2,log 3)` nor bound the shortest archimedean representative modulo
syzygies.  Thus they solve the algebraic bookkeeping part of item 4, but not
the maximum-type height statement in item 5.

The `Formalism/LatticeSlopes` files sharpen the remaining interface.
`DegQuot` proves degree additivity for saturated orthogonal quotients, and
`ShortVector` gives a nonzero vector bounded by covolume.  With the Euclidean
coefficient metric, evaluation of degree-`E` multipliers costs only
`O_G(E+log s)` in logarithmic norm.  Since `E=O(N^1.2)` and `u=1.3`, it is
enough to establish the single estimate

```text
log covol(Q_E)=O_G(N^kappa polylog N),  kappa<u.
```

No inspected HN theorem proves this estimate.  Additivity expresses its left
side as the difference of the certificate-lattice and syzygy-lattice log
covolumes, but does not bound their cancellation.  This quotient-covolume
estimate, rather than a new abstract HN filtration, is the minimal missing
lemma.

Smith normal form plus Cauchy--Binet identifies that difference exactly.  For
the constant-row extension `A=[B;c]`,

```text
covol(Q_E)=||pl_prim(B)||_2/||pl_prim(A)||_2.
```

The existing `BlockMinorSumExplicit` theorem does not directly bound this
ratio.  Its indexed minors come from scalar block-end compositions and its
conclusion bounds a sum of inverse number-field weights.  The curve Macaulay
matrix is a large rectangular coefficient matrix with adjacent maximal-minor
vectors.  The norm-product and fibre-counting ideas may be reusable, but
applying that theorem verbatim changes both the matrix class and the direction
of the required inequality.

There is also an exact dual check.  If `e_(x,y)` is the output evaluation
vector, then projection of `A^T e_(x,y)` to `ker B` is the projection of the
constant row.  Roy smallness therefore forces

```text
log covol(Q_E) >= N^u-O_G(E+log s).
```

Any imported slope or minor theorem that appears to give a relation-free
subcritical upper bound contradicts this identity and has been misapplied.
The hypothetical curve `G` must be used essentially in the opposite upper
bound.

This refinement also supplies a regression test: a theorem about the full
kernel, a convenient determinant minor, or local cokernel length alone is not
an `ArithmeticNuclearSlopeDeterminant` theorem until it descends to the
rank-one quotient and controls its distinguished-place first minimum.

## Verdict

The RH corpus contains useful components for an infinite-dimensional route,
but not the closing theorem.  Importing its trace-class result verbatim would
lose precisely the arithmetic information needed for `D1-EAAC`.  Further RH
work is now demand-driven by the explicit quotient `Q_E`: the next reusable
lemma must combine its Smith saturation data with an archimedean quotient
norm, rather than extending the trace-class inventory.
