# RH Readable Book Pivot and Schanuel Transfer Audit

Date: 2026-11-26

## 1. Source and status

The new primary reading source is the local clone at
E:/schanuel/sources/rh-lean-roadmap, commit dd9c165.  Its generated book has
1582 PDF pages: a 495-page main text, a long proof appendix ending at page
1459, and a Lean declaration index and bibliography.  The cover credits the
organization name rh-lean-roadmap.  The commit author is also an organization
placeholder, so no Polish, Norwegian, or other national attribution is
verified.

The book is a reading of the Alpoge-Claude archive, not Alpoge's own paper.
It explicitly says that no human expert has reviewed it.  Sixty-three proofs
in Part VIII are outlines whose complete formal proofs remain in Lean.  The
book is therefore a high-quality dependency map and mathematical exposition,
not an independent replacement for the formal artifact.

Three similarly described public artifacts must not be conflated:

- Luke Sernau's Anthropic repository is the actual code compression: about
  300000 lines in its readable edition and 76000 lines in its compact edition.
  It explicitly says that no mathematician has read it through and that no
  paper accompanies it.  The public record does not identify Sernau as a
  Polish or Norwegian mathematician.
- `rh-lean-roadmap/docs/book.pdf` is the 1582-page readable book used here.
  Its public attribution is only to an independent director and several AI
  models; the director is not named.
- Alessandro Maria Masullo's 940-page *The Music of the Primes* is an
  independent GRH claim, not a compression or exposition of the
  Alpoge-Claude Lean proof.  It is classified as a false-proof route for
  this project and is permanently excluded from the research corpus: no
  download, audit, transfer claim or methodology extraction will use it.

SOURCE_IDENTITY_SEPARATION: VERIFIED

MASULLO_940_PAGE_ROUTE: EXCLUDED_FALSE_PROOF

## 2. Research protocol change

The 803-module, 477124-line readable Lean repository is no longer read in
lexicographic batches.  The order is now:

1. the 22-page reading guide and the book introduction;
2. the 495-page main text in proof-dependency order;
3. the appendix only for a disputed or transfer-critical proof;
4. the Lean declaration index and source only for exact statement, hypothesis,
   ownership, or dependency checks.

The already audited 94 modules and 56885 lines remain valid local evidence.
They are no longer interpreted as 11.7 percent progress toward understanding
the proof.  Progress is measured by closed mathematical interfaces.

## 3. Nine-interface map

The book organizes the route into nine mathematical interfaces:

1. critical-line reduction and a one-sided windowed Landau criterion;
2. Frobenius-class prime sums and finite-character projectors;
3. a local theta kernel and a weight-directed differential operator;
4. factorial valuation minus formal-group denominator cancellation;
5. Hecke-compatible accumulation along a chain of about square-root length;
6. division of column lattices with a common glued row dual;
7. lower finite-place slope gain versus upper archimedean period-map slope;
8. the VWin bound for extra Tate-Shafarevich-type divisibility;
9. synchronized production of Green, VWin, and the 46-field HypsAlt witness.

The conceptual core is not theta lifting alone.  It is a same-object pipeline:

local multiplicity -> whole-lattice divisibility -> once-paid division ->
common dual pairing -> exact slope change -> archimedean upper bound.

## 4. Transfer candidates for Schanuel

The strongest reusable tools are:

- window localization: a sparse sequence of whole windows and a one-sided
  bound can suffice when a positive residue or obstruction cannot cancel;
- finite character isolation: average over a subgroup to retain the target
  family and place all unwanted terms in explicitly controlled companion
  families;
- multilevel multiplicity: accumulate small local valuation gains across a
  long compatible chain instead of demanding one enormous auxiliary
  determinant;
- denominator accounting: subtract formal-group denominators locally and
  divide the actual lattice only once globally;
- common-dual gluing: different character rows must pair with the same divided
  column object, preventing denominator budgets from being paid per row;
- slope sandwich: identify the finite valuation gain and the archimedean size
  bound as lower and upper estimates for one metrized lattice invariant;
- common-window control: extra torsion not produced by the theta chain is a
  separate budget and needs a uniform window theorem, not an informal error
  term;
- synchronized witnesses: all local, automorphic, Galois, and metric data must
  be produced by one witness satisfying the whole condition structure.

## 5. Exact Schanuel gap

None of these interfaces yet proves Schanuel.  The transfer still lacks:

1. a label-sensitive arithmetic object attached functorially to arbitrary
   algebraic exponential labels and their logarithms;
2. a local valuation theorem whose gain detects the rank of a putative
   algebraic relation rather than an automorphic prime-sum target;
3. a common integral row/column pairing that returns to the actual CommonRoy
   endpoint with no repeated denominator charge;
4. an archimedean height bound on that same object strong enough to contradict
   the finite gain;
5. a VWin analogue controlling residual torsion uniformly in the chosen
   algebraic points.

Accordingly Gate I remains open.  The next reading priority is Parts III-VI,
with declaration-index checks concentrated on applyD, the single-step entry
bounds, Hecke commutation, divided-column integrality, exact slope change,
slope_inequality_mean, and the three VWin length bounds.

## 6. Audit verdict

READABLE_BOOK_SOURCE: VERIFIED

AUTHOR_NATIONALITY: UNVERIFIED

SOURCE_SCAN_POLICY: PIVOTED_TO_DEPENDENCY_GUIDED

SCHANUEL_TRANSFER: PROMISING_BUT_OPEN

GATE_I: OPEN
