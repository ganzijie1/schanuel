# RH book Part VIII audit: HypsAlt as a same-object common witness

Date: 2026-11-27

## Scope and status

This audit reads Part VIII, Chapters 33--38, of the local readable book
(`sources/rh-lean-roadmap/docs/src/book/main.tex`, lines 15240--24635), the
HypsAlt section of the reading guide, and only these directly named Lean
interfaces:

- `ThirdPlaceSeries/Hyps.lean`;
- `ThirdPlaceSeries/NonemptyHypsOfAllRows.lean`;
- `ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean`.

It does not sequentially survey the Lean archive.  It is a dependency and
transfer audit, not an independent verification of RH or Part VIII, and it
does not prove Schanuel's conjecture.

## 1. The central invariant: one bundle, not 46 witnesses

Definition B8.02 has 46 numbered items, but its first structural choice is
decisive.  Item 1 chooses one family class A.  Item 2 chooses one selection

    sigma(F_m, membership, x, point index) = beta

of a bundle beta.  That bundle already contains the recursion realization,
a compatible symmetric column system, its spectral realization, the
arithmetic row family identified with the recursion, the scale integers, the
square-integrable columns, and the indefinite realization.  The book then
states that every later condition at the point uses this same selected
bundle and that the same choice supplies both row sides and all columns.

This is reflected literally in `HypsAlt`: the structure first stores the
family class and a single `RawSel BundleCondition`; pointwise fields such as
`hRB`, `hTw`, `hPA`, `hLamP`, `hDivG`, `hDcPtG`, `selJ`, and the later closed
rows are all typed through `selectionBundleOfRawSelection sigma ...` or the
corresponding base-level choice.  The 46 fields are compatibility proofs
about projections of beta.  They are not licenses to choose a different
object for each estimate.

## 2. Minimal dependency graph

The following graph suppresses long internal proofs but preserves every
owner change needed by the final constructor.

```text
host/frame/rank data (B8.57--B8.59)
              |
              v
member + linked-bundle supply on one extension (B8.07)
              |
              +--------------------------+
              |                          |
              v                          v
theta matching/local tests          local reciprocity/kernel
B8.11--B8.18, B8.21--B8.23          B8.41--B8.43, B8.55--B8.56
              |                          |
              v                          v
evaluation, periods, lattices        definite/local-error rows
B8.09 and functional row B8.23       B8.35--B8.40
              |                          |
              +-------------+------------+
                            |
covolume geometry           |       analytic counts/masses
B8.24 -> B8.25 -> B8.33     |       B8.44--B8.54
       -> linked B8.34      |              |
              +-------------+--------------+
                            v
26 member rows (B8.06) + 12 open conditions (B8.08)
                            |
                            v
common family and one selection (B8.05)
                            |
                            v
fill all 46 fields from all rows (B8.04)
                            |
                            v
assembly on augmented extension (B8.03)
                            |
                            v
common choice / third input (B8.01)
                            |
                            v
nonempty_hyps_of_allRows_alt -> HypsAlt
```

The top-level `nonempty_hyps_definite_side_of_closed_bound` first obtains
separating functionals, compatible evaluation grids, the functional row and
the linked covolume row; only then does it call the common-witness
constructor.  This ordering prevents threshold or coefficient-field choices
made for one row from invalidating another row.

## 3. How the same object binds the six kinds of data

### 3.1 Local data and the frame

The frame fixes the finite group, its distinguished element and characters,
the two type primes, coefficient embeddings, places, and rank parameters.
The member is enlarged without changing that frame.  B8.07 chooses twists
before the coefficient enlargement, then matches kernel and spectral data
in the common frames to produce a linked bundle.  Consequently local
characters, Galois tests, type idempotents and theta inputs refer to the same
labels rather than merely isomorphic unlabeled spaces.

### 3.2 Lattices and metrics

Items 10 and 27--30 of B8.02 are the typed bridge.  The comparison identifies
the two integral RR lattices with their indefinite lattices including their
metrics.  It identifies projected theta maps, local ideals and corrections,
and the post-division column pairing on rational inputs.  Coefficient
integrality must preserve every M-tilde lattice.  Item 30 requires one
constant C to serve simultaneously for nine indefinite assertions and the
definite-side predicate on the same beta.

The functional construction strengthens this: a fitted grid returns one
Hermitian evaluation lattice M and one map Psi satisfying

    Psi iota_t P_t = r_t^(-1) V_t,
    ker V_reference = ker P_reference,

for the reference and every used twist.  Its finite denominator budget,
archimedean operator height and maximum lattice slope are proved together.

### 3.3 Evaluation and periods

Items 11 and 31--36 use the same word-to-column assignment.  Definite point
evaluation equals the arithmetic column period after the fixed coefficient
embedding.  The reference and twisted evaluations are integral rational
maps; one common stabilizer denominator bounds representatives of all
reference periods and, away from declared twist primes, all twisted periods.
The scaling and type-prime estimates then apply to those same representatives.

This is stronger than two numerical inequalities with equal constants: it is
an equality of readouts of the same rational inputs in transported
coordinates.

### 3.4 Spectral rows and finite tests

Item 8 requires finite systems of linear tests with common kernel zero on the
row and every layer space.  The values on rational theta images lie in the
distinguished coefficient field.  Hecke actions, finite-group actions,
orthogonal type decompositions, adjoints and positive scalars all intertwine
these maps.  B8.18 obtains the tests from theta separation, and B8.52 counts
the good indices inside the very same selected label system.

Thus separation, arithmetic rationality and counting are not three unrelated
models.  They share the selected spectral realization and label injection.

### 3.5 Covolume and the good sublattice

B8.24 is a family covolume inequality for admissible points already carrying
the theta maps, frames, Hecke decompositions, global row lattices and
comparisons above.  B8.25 supplies it using unitary arithmetic geometry;
B8.29 transfers component averages to the core lattice; B8.30 removes the
bad spectral part; B8.31 controls slope loss; B8.32 proves a layer bound;
B8.33 chooses one family constant; B8.34 transports it to the selected
indefinite realization.  It therefore bounds the covolume of the actual good
lattice used by the period/evaluation rows, not an auxiliary lattice of the
same rank.

### 3.6 Thresholds and closed quantifiers

`Closed` is part of the mathematical contract.  Threshold records are chosen
in order: outer data, middle data depending on the outer list, then last data
depending on both.  Point cutoffs are uniform in the point index.  B8.05
intersects bundle and row conditions to select A and sigma; B8.04 fills the
record only after all row thresholds have been intersected.  This blocks the
invalid inference

    for each condition eventually exists a witness
      => eventually exists one witness for all conditions.

Part VIII proves the latter by its selection and closure machinery.

## 4. The 46 fields grouped by actual role

The archive field index in B8.02 maps the items exactly.  A smaller useful
partition is:

1. Selection and family closure: `A`, `sigma`, `cT`, `hEx`, `hduty`.
2. Same-bundle structural ties: `hRB`, `hTw`, `hPA`, `hLamP`, `hDivG`,
   `hDcPtG`, `selJ`, `jOn`, `hMt`, `rRows`.
3. Spectral and count rows: `hTu`, `hn4`, `hLit`, `hWu`, `hRF`, `hTF`,
   `c30`, `hc30`, `sTy`, `sNG`, `sM`, `sLp`, `sO`, `h30`, `irrC`, `zL`.
4. Evaluation and period rows: `aPt0`, `aPtTw`, `aPer0`, `aPerTw`, `aP10`,
   `aAtG`, `tie`.
5. Local service and complement control: `aC2`, `hServ`, `cIc`, `hcI`.
6. Mass/volume and final predicate: `hInstR`, `hU`, `hG`, `nRest`.

The source constructor `nonempty_hyps_of_allRows_alt` first combines these as
one nested `RowL` conjunction, calls one class/selection theorem, and only
then fills the `HypsAlt` record.  This confirms that simultaneous selection,
not field-by-field existence, is the operative proof pattern.

## 5. Transfer classification for CommonRoy

### Directly portable interface shapes

The following do not intrinsically mention unitary groups and should be
required of a CommonRoy common witness:

- one selected object owning recursion, spectral realization, row and column
  maps, finite labels, rational coordinates and both reference/twisted data;
- finite linear tests with zero common kernel on every retained layer;
- exact intertwining of lowering, finite-character action, evaluation and
  the rational row/column pairing;
- an integral lattice comparison preserving the metric, not only rank or
  determinant;
- one common denominator owner for reference and twisted periods, with an
  explicit exceptional-place list;
- coefficient-ring stability and rationality of all selected evaluations;
- one label injection used by both spectral counting and the retained
  finite-character eigenspaces;
- a single threshold ledger and one final selection after every open and
  closed condition has been imposed;
- the same constant in the definite finite model and the analytic/height
  realization;
- parameterized rank and chain-length selection proved before consumption.

These shapes can be instantiated using the existing CommonRoy finite group,
ten active characters, PeriodFinite map, lowering operator, glue map and
integral metric only after they are assembled into one typed record.  Current
separate audit identities are necessary suppliers, not yet a common witness.

### Portable only after replacing the supplier theorem

These fields have abstractly useful conclusions, but Part VIII proves them
with specialized machinery:

- finite-dimensional projected row spaces (`hRF`);
- finite separating rational tests (part of item 8);
- a covolume or maximum-slope bound for the actual good lattice;
- finite spectral counts and bad-part rank bounds;
- local-error closure, paired-place estimates and coefficient service;
- surjectivity onto the selected good subspace (`jOn`, `zL`);
- reference/twisted period valuation rows.

CommonRoy needs independent finite-dimensional, adelic, determinant, or
height proofs of these conclusions.  Reusing their names does not transfer
their proofs.

### Essentially unitary/Siegel--Weil in this construction

The following suppliers cannot be imported into CommonRoy without an actual
unitary automorphic realization:

- matching and proportionality of theta integrals, Howe duality and seesaw
  transfer (B8.11, B8.15, B8.16);
- the definite and convergent unitary Siegel--Weil formulas and the Rallis
  inner-product/doubling identities (B8.12--B8.13);
- discrete-series formal degrees, Petersson norms, cusp rapid decay and
  Casselman--Wallach globalization;
- unitary genus masses, adjacent-rank mass formulas and hyperplane quotient
  volumes (`hInstR`, `hU`, `hG`; B8.48--B8.50);
- arithmetic geometry of unitary/Siegel moduli spaces, toroidal boundaries,
  Hodge bundles, theta constants and arithmetic Hilbert--Samuel estimates
  used to prove B8.25;
- the CM sigma-series and reciprocity realization of the local theta kernel
  in B8.55--B8.56.

The conclusions may inspire analogues, but their present proofs are tied to
the unitary/Siegel--Weil owner.

## 6. Proposed CommonRoy common-witness contract

Call the target record `CommonRoyHypsAltLite`.  It should contain:

1. `object`: one finite/adelic object carrying the 12-dimensional source,
   retained 10-dimensional quotient, endpoint group, coefficient field,
   integral lattices and metric;
2. `selection`: one thresholded selection of that object for every relation
   packet, fixed before all estimates;
3. `maps`: PeriodFinite, lowering, glue, character action, evaluation and
   dual pairing, with commuting diagrams on the same rational inputs;
4. `tests`: the ten active tests with common kernel exactly the declared
   rank-two false kernel, plus a proved quotient separation statement;
5. `lattices`: source, quotient and evaluation lattices, exact index maps,
   metric compatibility and a once-paid denominator ideal;
6. `reference_twist`: reference and every twist represented in the same
   coordinates, with declared exceptional primes and no relabelling;
7. `height`: a height/covolume bound for this exact quotient lattice and
   exact evaluation map;
8. `counts`: retained-label and bad-part counts on the same spectral index
   set;
9. `closed`: one dependency-ordered threshold record proving all fields
   simultaneously;
10. `consumer`: the CommonRoy compression/height theorem accepts only this
   record, rather than separately supplied matrices and inequalities.

The record remains OPEN.  In particular the existing finite character line
has no theta/Petersson realization, no B8.25-type covolume supplier for its
actual quotient lattice, and no same-object adelic height map.  Part VIII
therefore raises the entry standard for Gate I but does not close it.

## 7. Gate assessment

    HYPSALT 46-FIELD INDEX AND DIRECT SOURCE SHAPE          CLOSED
    MINIMAL COMMON-WITNESS DEPENDENCY GRAPH                 CLOSED
    SAME-BUNDLE ROW/COLUMN/PERIOD/LATTICE PRINCIPLE         CLOSED
    PORTABLE VS UNITARY/SIEGEL--WEIL FIELD SPLIT            CLOSED
    COMMONROY TYPED SINGLE-OBJECT RECORD                    OPEN
    COMMONROY EXACT EVALUATION/PERIOD INTERTWINING          OPEN
    COMMONROY ACTUAL QUOTIENT COVOLUME/HEIGHT SUPPLIER      OPEN
    COMMONROY ONE-SELECTION CLOSED THRESHOLD LEDGER         OPEN
    GATE I / SCHANUEL                                       OPEN

## Source anchors

- `sources/rh-lean-roadmap/docs/src/book/main.tex`, Ch.33--38, lines
  15240--24635; especially B8.01--B8.10, B8.11--B8.23, B8.24--B8.34,
  B8.35--B8.43, B8.44--B8.56 and B8.57--B8.59.
- `sources/rh-lean-roadmap/docs/src/reading-guide-en.tex`, the HypsAlt map.
- `anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/
  ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Hyps.lean`.
- The sibling files `NonemptyHypsOfAllRows.lean` and
  `SiegelEisensteinSecondTermHypotheses.lean` in that directory.

