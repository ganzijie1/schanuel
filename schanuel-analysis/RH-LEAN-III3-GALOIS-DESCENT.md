# RH/GRH Lean audit: III3 Galois and base-change descent

## Status

This is a source-level ledger in progress.  It does not certify the full
proof-term closure and it does not close III3.  Schanuel work remains gated on
completion of the RH/GRH audit.

## Closed Frobenius data

The complete directory
`Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality`
has been read: 35 files, 3,174 lines.  `IntBasisAlt.lean` contains 27 named
`Prop` interfaces; the actual proofs occur in the associated `...Holds` and
supporting files.  The terminal constructor is

```text
ClosedTr_holds + powTr_holds
  -> congPhi_of_closedTr
  -> GlobalTheory.CongPhi.ClosedPhi
```

The mathematical route checked is joint trace approximation, integral
Breuil--Kisin coordinates, Frobenius-compatible matrices in `Acris/Bcris`,
arbitrarily high divisibility of the operator defect, a trace-limit identity,
power traces, and recovery of Frobenius characteristic data.

## Base-change descent

Immediate constructor files read:

- `BaseChangeDescent/BcBackOffT.lean`;
- `BaseChangeDescent/Strong.lean`;
- `SaturatedBaseChange/BcBackOffTOfSat.lean`;
- `SaturatedBaseChange/SpehSingleFactorEquiv.lean`.

`weakAll_of` eliminates the bad trace-formula branch by split rigidity.
`match_of` forces every Speh length to one by the strict Jacquet--Shalika
bound, collapses the resulting factors by split rigidity, and uses cuspidal
multiplicity one to identify the remaining factor.  `partNorm` proves the
normalizing absolute-value twist is zero: infinity-type integrality makes it
half-integral and the strict Satake bounds put it in `(-1/2,1/2)`.

`compUnique` and `oneFactor` have concrete proofs through intertwining maps,
irreducibility, and the one-factor product representation; they are not
external assumptions.

## Split rigidity

The following immediate proof files have been read:

- `SplitRigidAlt.lean`, `SplitRigid.lean`, `ListOfMultiset.lean`;
- `ShareBd.lean`, `AbsShare.lean`, `AntiTw.lean`;
- `NormLterm.lean`, `LogTwo.lean`, `CrossUp.lean`, `PartCS.lean`;
- `LandauL.lean`, `EulerProductLogBound.lean`,
  `ConvergenceOfLandauEuler.lean`;
- `JacquetShalikaRigidityOfBound.lean`,
  `RankinSelbergUnitaryOfPole.lean`.

This Landau argument is distinct from audit item I1.  It propagates convergence
of a nonnegative exponential Dirichlet series across an analytic half-plane.
The Euler-product logarithm is independently established for `Re(s) > 2`.
Rankin--Selberg supplies the diagonal logarithmic singularity, mixed terms are
controlled by Cauchy--Schwarz, and an infinite injective twist family amplifies
the diagonal.  No call back to split rigidity was found in these immediate
descendants.

## Trace-formula alternative

Assembly and direct proof files read include:

- `DescWeakOfPi.lean`, `DescWeakOfGalStep.lean`,
  `DescWeakOfRunTh.lean`, `DescWeakOfGalWeak.lean`;
- `PPiAdm.lean`, `PTwTrSum.lean`,
  `PiTermEqTraceSumOfDegreeFourTest.lean`, `GrowthPiJHolds.lean`;
- `StableBlockG.lean`, `USide.lean`, `MatchSplit.lean`;
- `AsmThOf.lean`, `EndoS.lean`, `StableS.lean`, `SmallTendsto.lean`;
- `ConstantTermParabolicAverage.lean`, `RChoice.lean`, `RFamMatch.lean`.

`rSep` constructs its separating test explicitly from elementary symmetric
Satake coordinates.  `stableS` and `endoS` add places that annihilate every
unwanted datum.  `asmTh_of` compares a nonzero stable main-term limit with
vanishing proper constant-term limits; the exact trace identity then gives a
nonzero integer multiple of the main term equal to zero.

The Rankin--Selberg pole assembler contains the historically alarming name
`crystalline_clause_of_admitted`.  Its defining file
`CubicPeriodConstant.lean` has been read in full.  The theorem has an ordinary
proof term: lower-unipotent matrices are shown closed under multiplication,
one column of the Whittaker transform preserves the required proportionality,
and induction over the number of columns starts from the identity matrix.
There is no `admit`, `sorry`, axiom, or unfilled parameter in this theorem.
This resolves the occurrence on the current load-bearing chain; a corpus-wide
audit of similarly historical declaration names remains separate.

The local `PublishedTheorems/JacquetShalikaRigidity` boundary contains 67
files and 12,503 lines.  Its three eight-line bridge files have been checked:
`KatoClassHeckeEulerFactorRelation.lean`, `LastRowCutoffOf.lean`, and
`OneMoreColumnOf.lean` merely re-export proved theorems from, respectively,
`LintegralVecSmul.lean` (237 lines), `HasCompactSupportEtaOf.lean` (574
lines), and `MeasurableInnerIBlkU.lean` (243 lines).  Those target files
contain ordinary proof bodies; the bridges are not evidence that the
descendant mathematics can be skipped.

### Rankin--Selberg interface ledger

`ColumnConjugationMeasure.lean` (407 lines) has now been read in full.  It is
an interface ledger rather than an assumption file.  It exposes the exact
dependency layers used by `RsPoleOfInputs.lean`:

- `Q1--Q2`, `D0--D1`, and `N0--N3`: quotient integration, determinant
  modulus, unipotent/parabolic measures, and column-conjugation Jacobians;
- `P0--P3`, `U0--U2`: Fourier/Whittaker column expansion and repeated
  unfolding of the automorphic inner product;
- `H0`, `K1--K9`, `KIR`, `KSec`: height control, cusp decay, preparation of
  globally normalized Whittaker vectors, and local Satake sections;
- `M0--M1`, `C0--C2`, `E1--E2`: Mellin unfolding, Euler factorization, and
  the analytic continuation/vanishing alternative;
- `KLt1--KLt2`, `KEq1--KEq2`, `ORT`, `KY`: the unequal-rank and equal-rank
  branches, including orthogonality of distinct cusp representations.

This makes the logical shape explicit: the terminal pole theorem is assembled
from named, separately proved geometric, representation-theoretic, and
analytic contracts.  The individual implementations still have to be audited
before this descendant is closed.

### Last-row cutoff implementation

`HasCompactSupportEtaOf.lean` (574 lines) has been read in full, closing the
implementation behind the eight-line `LastRowCutoffOf.lean` bridge.  The proof
does all of the following explicitly:

1. proves continuity of `rowGL` near the standard last row and constructs
   sufficiently small open additive subgroups at each finite place;
2. glues the archimedean and finitely many local components while proving the
   required component identities and representation invariance;
3. defines `etaOf` as an archimedean smooth bump times the indicator of a
   finite-adelic lattice box;
4. proves its compact support as the continuous image of the product of the
   bump support with the compact lattice box;
5. derives the Fourier bound by factoring the adelic vector integral into
   infinite and finite parts, applying smooth Fourier decay at infinity and
   the compact annihilator bound at finite places;
6. chooses the bump radius and local subgroups so that the resulting section
   lies in the prescribed neighborhood and satisfies every field of `Cut`.

Thus `LastRowCutoff` is constructed from topology, local invariance, and
Fourier analysis; it is not passed through as an unproved cutoff hypothesis.

Its eight immediate support implementations have also been read.  In
particular, `AnnihilatorAdelicLatticeCompact.lean` chooses one nonzero integer
ring element controlling all exceptional valuations and embeds the
annihilator in a scaled copy of the compact integral finite adeles.
`BoxFourierIntegralBound.lean` derives character triviality from translation
invariance of a nonzero integral.  `AdelicVectorIntegralProduct.lean` uses the
measurable product equivalence and product integration, while
`ArchimedeanCharacterRealPairing.lean` obtains a nondegenerate real bilinear
pairing from the archimedean additive character.  These are concrete proofs,
not restatements of the desired cutoff.

### Geometric decay and orthogonality inputs

The following additional files have been read in full:

- `SepSum.lean`, `RowsCompactSum.lean`, `ThetaDecayingFunction.lean`;
- `DeterminantHeight.lean`, `HeightDropSingle.lean`;
- `SameSatakeOfProjection.lean`, `LApply.lean`;
- `QuadraticTransferFirst.lean`, `QuadraticTransferReal.lean`,
  `AdmissibleVectors.lean`;
- `PsiDeterminantFlag.lean`, `SphericalIntegralStep.lean`.

`sep_sum` is a genuine packing argument: disjoint radius-`epsilon/2` balls
are integrated against an integrable polynomial-decay kernel.  The theta and
row-sum files then combine this with compact projections, `dmin`, determinant
height, and Minkowski reduction to produce a negative power of `Dt(g)`.
`HeightDropSingle` proves the required rank-drop identity by deleting a zero
coordinate and comparing a matrix minor's determinant and adelic norm.

`same_satake_of_projection` proves that orthogonal projection onto a closed
invariant subrepresentation intertwines every local right action.  A nonzero
projected spherical vector therefore has the same unramified Satake
eigenvalues, by local uniqueness.  `ky_of` packages the common kernel of the
band inner-product functionals as a closed translation-stable submodule; this
is the functional-analytic input to the later cusp orthogonality branch.

The two quadratic-transfer files independently verify the nonnegative and
complex-valued quotient integral transfers using Tonelli/Fubini, Haar
invariance, positive/negative parts, and real/imaginary decomposition.
`mean_convergence_of` then unfolds the Whittaker product into its Euler factors
and constructs the nonvanishing analytic prefactor used by the pole argument.

### Column recursion and equal-rank kernel

Further implementations read in full include `BaseRankDimension.lean`,
`ColumnBlockEquiv.lean`, `BlockInfGL.lean`, `BlockMirrorMap.lean`,
`LocalAlgebraPowers.lean`, `MeasureInverseInduction.lean`,
`PrimePairSetFirst.lean`, `PrimePairSetSecond.lean`,
`KernelEqualityFirstOf.lean`, and `KernelEqualitySecondOf.lean`.

`MeasureInverseInduction` constructs the mirabolic and block quotient measures
as countable sums of translated, recursively built unipotent measures.  It
proves sigma-finiteness, inversion invariance, almost-everywhere rational
matrix times unipotent decomposition, and nonzeroness by induction.  The two
`PrimePairSet` files explicitly remove one unipotent column at a time; the
identity for the simple-root character is proved by a matrix calculation, and
the recursion terminates when the upper-unitriangular matrix is the identity.

`LocalAlgebraPowers` reduces the local Euler identity to formulas for padded
coweights, `rhoPair`, half-moduli, Schur functions, and powers of the residue
cardinality.  All powers are normalized by explicit exponential identities;
the vanishing outside the dominant nonnegative cone is proved separately.

For equal ranks, `KernelEqualityFirstOf` builds the cutoff kernel `fC`, proves
its Whittaker coefficient, square-summability, positivity on a determinant
band, local Hecke law, spherical invariance, support, and nonzero value at the
identity.  `KernelEqualitySecondOf` applies the Poisson cutoff formula and
splits the result into zero and nonzero frequencies.  Theta decay controls the
zero frequency, while Fourier cutoff decay applied at `invT(g)` controls the
nonzero frequencies.  This supplies every field of the `Grow` contract used
in the equal-rank pole branch.

### Poisson, weighted L2, and quotient-volume implementations

The following ledger implementations have now also been read in full:
`LastRowIntegral.lean`, `SmoothVectorHyp.lean`, `NormAverageBound.lean`,
`TorusPowerExponential.lean`, `CuspOrthogonalityOf.lean`,
`VolumeShellOf.lean`, `SquareIntegralBound.lean`, and
`PoissonCutoffAlgebra.lean`.

`LastRowIntegral` constructs the required compact last-row container from a
compact local cutoff and the compact integral finite adeles. Its membership
proof uses Iwasawa decomposition place by place, proves integrality of the
last row outside the exceptional set, and uses the global reduction element
to identify the infinite component. `SmoothVectorHyp` conjugates right
translation by the positive weight `min 1 dmin ^ M`; the explicit
intertwiner is injective and transfers smooth vectors to the original
representation. `NormAverageBound` then derives the Fourier-column square
sum from Parseval, an injective coefficient lift, and the vanishing of every
coefficient outside its classified range.

`TorusPowerExponential` partitions the adelic group by finitely supported
local Iwasawa exponents. The pieces are closed, disjoint, and exhaustive;
translation by a local torus changes exactly one exponent. Summing the
resulting one-place integral recurrence gives the Euler-type exponential
decomposition. `VolumeShellOf` separately partitions determinant height
into integer shells, transports each shell to a fixed band by the split
centre, and proves integrability by comparison with a two-sided geometric
series.

`CuspOrthogonalityOf` realizes each cuspidal representation as a closed
right-invariant L2 subspace. If distinct representations were not
orthogonal, projection and local uniqueness would force equal Satake data;
the band integral is then identified with the ordinary fundamental-domain
inner product. Thus the orthogonality contract is proved from Hilbert-space
orthogonality and quotient integration, rather than assumed.

`PoissonCutoffAlgebra` explicitly constructs the adelic bilinear pairing,
identifies its annihilator with the rational vector lattice, proves
self-duality and the determinant Jacobian under row multiplication, and
checks summability using the theta estimate. Poisson summation is then split
into its zero frequency and nonzero frequencies. `SquareIntegralBound`
combines the small- and large-determinant estimates into an integrable
two-sided `min(D,D^-1)` majorant and uses it to justify the weighted L2
unfolding. No additional theorem assumption appears in either passage.

### Structural foundations now closed

Further full reads cover `CornerEmbeddingGL.lean`,
`TransformEmbeddingBlocks.lean`, `UnipotentMeasureProperties.lean`,
`UnipotentBlockMeasure.lean`, `TableDegreeThreeBase.lean`,
`CuspDecayShortRow.lean`, `HeightBoundSetup.lean`,
`HeightParamNonneg.lean`, `WeightCoefficients.lean`,
`WeightInverseContinuity.lean`, and `UnipotentZeroOfLevel.lean`.

The corner-embedding pair starts from block-matrix identities and proves
multiplicativity, determinant preservation, closed embedding, local Iwasawa
compatibility, and Whittaker-character compatibility entry by entry. The
unipotent files construct rational coset representatives explicitly and
build the recursive unipotent measures from a Dirac base by one-column
convolution, proving support, inversion, translation, and conjugation
Jacobian properties inductively.

`TableDegreeThreeBase` constructs the character basis on the compact adelic
vector quotient. Character separation plus Stone--Weierstrass gives density,
which yields the Hilbert Parseval identity and finite Fourier inversion.
`WeightCoefficients` uses this identity one column at a time to obtain the
geometric-side recursion, while `WeightInverseContinuity` supplies explicit
first- and second-derivative bounds for the inverse-weight intertwiner.

The height and cusp-decay files normalize a Siegel decomposition by its
central idele, compare all diagonal coordinates using the Siegel chain, and
combine rapid decay with polynomial height distortion. `HeightBoundSetup`
derives its Mellin identity by cutting a central band into arbitrarily small
equal bands and controlling the exponential linearization error. The
unequal-rank kernel then combines these bounds with the short-row embedding,
local Hecke law, and an explicit positivity band. These contracts are
implemented rather than postulated.

With the final reads of `CubicPeriodConstant.lean`,
`JacquetShalikaRigidity.lean`, and `RsPoleOfInputs.lean`, all 67 Lean files in
the published `JacquetShalikaRigidity` directory have now been read in full.
The historically named `crystalline_clause_of_admitted` is an ordinary
proved theorem: it propagates a unipotent transformation identity through
the recursive Whittaker-column construction. The terminal file simply
instantiates `rsPole_of_inputs` with separately published inputs and derives
rigidity from the resulting pole theorem.

## Open descendants

1. Complete the geometric-side and stable-block files imported by
   `PiTermEqTraceSumOfDegreeFourTest.lean` and `StableBlockG.lean`.
2. Audit the directory-external published inputs supplied to
   `JacquetShalikaRigidity.lean`; the 67-file Rankin--Selberg implementation
   directory itself is now fully read.
3. Complete all descendants of the published Jacquet--Shalika bound and
   cuspidal multiplicity-one packages.
4. Add every used declaration to the exact proof-term ledger after `Main`
   finishes compiling.
5. Reconcile this chain with the exact axiom output and independent kernel
   replay.
6. Complete a corpus-wide declaration-name audit for labels such as
   `admitted` or `assumed`; full-table searches currently contend with the
   running build and have not completed.
