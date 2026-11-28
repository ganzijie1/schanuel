# RH short proof: 803-module methodology coverage audit

## 0. Verdict and authority

The authoritative inventory is `RH-SHORT-MODULE-MANIFEST.json`.  It records exactly **803 modules**
and **477,124 physical lines**, and all 803 modules lie in the import closure of `Main`.

This total audit partitions that inventory into seven methodology packages.  Membership is not
guessed from an informal filename keyword:

* every `New`/entrypoint package is assigned by an explicit manifest `zone` set;
* every `Lib` package is assigned by the explicit `domain` field in
  `RH-SHORT-LIB-SUPPLIER-MAP.json`;
* the arithmetic and geometric domain sets are disjoint and exhaust the 495 `Lib` records;
* each package's existing checker or machine audit is required to agree with the same manifest
  records.

The resulting partition has no missing or duplicated module.

## 1. Exact package ledger

| Package | Authoritative zones/domains | Modules | Lines | Semantic audit | Machine evidence |
|---|---|---:|---:|---|---|
| `reduction` | zone `New/Reduction` | 17 | 6,153 | `RH-SHORT-REDUCTION-METHODOLOGY.md` | `check_rh_short_reduction_methodology.py` |
| `derivative-upper` | zones `New/Derivatives`, `New/UpperBound` | 78 | 47,709 | `RH-SHORT-DERIVATIVE-UPPER-METHODOLOGY.md` | `check_rh_short_derivative_upper_methodology.py` |
| `determinant-congruence` | zones `New/Determinant`, `New/OneLift`, `New/Congruences` | 110 | 73,841 | `RH-SHORT-DETERMINANT-CONGRUENCE-METHODOLOGY.md` | `check_rh_short_determinant_congruence_methodology.py` |
| `spanning` | zone `New/Spanning` | 91 | 59,251 | `RH-SHORT-SPANNING-METHODOLOGY.md` | `check_rh_short_spanning_methodology.py` |
| `appendix-entrypoint` | zones `New/Appendix`, `New/Main.lean`, `Main.lean`, `Statements.lean` | 12 | 5,082 | `RH-SHORT-APPENDIX-ENTRYPOINT-METHODOLOGY.md` | `check_rh_short_appendix_entrypoint_methodology.py` |
| `lib-arithmetic` | domains `Analytic`, `ClassField`, `CM`, `Cyclotomic`, `GaloisRep`, `PadicComparison`, `PadicHodge`, `Shimura` | 189 | 117,104 | `RH-SHORT-LIB-ARITHMETIC-METHODOLOGY.md` | `RH-SHORT-LIB-SUPPLIER-MAP.json`; `check_rh_short_lib_arithmetic_methodology.py` |
| `lib-geometric` | domains `Adelic`, `Base`, `Cohomology`, `DiscreteSeries`, `General`, `GLn`, `LocalGL`, `SiegelWeil`, `Speed`, `Weil` | 306 | 167,984 | `RH-SHORT-LIB-GEOMETRIC-METHODOLOGY.md` | `RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json`; total checker validates all records |
| **Total** | disjoint union | **803** | **477,124** | seven audits | manifest equality plus all subchecks |

Independent namespace totals from the same records are:

| Namespace class | Modules | Lines |
|---|---:|---:|
| `New/*` | **306** | 191,998 |
| `Lib/*` | **495** | 285,088 |
| root `Main.lean` + `Statements.lean` | **2** | 38 |
| **Total** | **803** | **477,124** |

Thus `New = 306`, `Lib = 495`, and `Main + Statements = 2` are recomputed record counts, not
numbers inferred by subtracting one estimate from another.

## 2. End-to-end methodology graph

```text
Lib arithmetic suppliers                    Lib geometric/representation suppliers
  analytic witnesses, reciprocity,            adeles, unitary groups, Weil/theta,
  CM integrality, Galois/p-adic transport      Rallis/seesaw, linear and measure tools
                    \                         /
                     +---- typed suppliers --+
                                  |
                Appendix stationary-period certificate
                                  |
        +-------------------------+--------------------------+
        |                         |                          |
 derivative/upper          determinant/congruence          spanning
 jet multiplicity,         determinant line, lifts,        Bessel unfolding,
 theta-chain costs,        congruence/divisibility,        second moment,
 local upper bounds        height and norm budgets         multiplicity/few forms
        |                         |                          |
        +-------------------------+--------------------------+
                                  |
                              reduction
                  main inequality + zero criterion
                                  |
                      New/Main and public Main
                  half-plane theorem -> critical line
```

The graph is a dependency summary, not a claim that every declaration in a supplier is used.  The
two Lib audits distinguish definition, direct import, textual consumption, and independent
mathematical validation.

## 3. Package methodology synthesis

### 3.1 Reduction: contradiction and public analytic target

The 17 reduction modules define admissible data, assemble the determinant/upper/spanning inputs
into the main inequality, translate that inequality into a one-sided prime-remainder bound, and use
the zero criterion to prove `New.grh : DirichletLNonvanishingRightOfHalf`.  This is the terminal
consumer of the preceding machinery; it does not independently supply its determinant or
multiplicity inputs.

### 3.2 Derivative and upper bound: effective multiplicity with cost control

The 78 modules organize derivative jets, formal-group resolutions, lift chains, divisibility and
elementary-divisor upper bounds.  Their reusable paradigm is a typed multilevel amplifier:

```text
nonzero seed -> legal lift edge -> independently certified jet/valuation gain
             -> preserved endpoint label -> accumulated gain versus norm/height cost.
```

Repeated theta lifting without the independent gain and endpoint-identity clauses is not a
multiplicity theorem.

### 3.3 Determinant and congruence: one active determinant line

The 110 modules construct auxiliary forms and theta/exchange chains, compare determinant and Gram
lines, and turn congruences into lower bounds while tracking norms and covolumes.  The transferable
method is to keep algebraic determinant, local divisibility, Archimedean norm, and the final active
consumer on one typed line.  An auxiliary nonzero determinant in a quotient does not prove the
actual endpoint determinant is nonzero.

### 3.4 Spanning: model subtraction and certified frames

The 91 modules build Bessel systems, unfold Poincare coefficients exactly, split model and
remaining terms, prove a global second-moment bound, transport Hecke multiplicities, and derive
`enough_forms` by a spread/few-translates theorem.  The strongest portable component is the
positive-type bad-minor sieve combined with model-operator subtraction.  It proves that bad minors
have small mass under stabilizer hypotheses; it does not manufacture a nonzero actual-orbit seed.

### 3.5 Appendix and entrypoints: period seed and theorem packaging

The nine Appendix modules give a dimension-free projected-minor expansion, Gaussian local shape,
global localization, an explicit stationary position, and a Laplace period lower bound.  The other
three modules define the public RH/GRH propositions, apply functional-equation symmetry, and export
the final theorem names.  The short entrypoint proof inherits the entire imported proof of
`New.grh`.

### 3.6 Arithmetic Lib: transport across arithmetic realizations

The 189 modules cover analytic prime suppliers, class-field synchronization, CM integral theta
expansions, cyclotomic annihilators, Galois representations, p-adic comparison/Hodge theory, and
Shimura integral geometry.  Their joint paradigm is typed transport with explicit nonvanishing,
integrality, identity, uniformity, height, and consumer contracts.  Arbitrary complex exponential
tuples do not automatically carry these arithmetic realizations.

### 3.7 Geometric Lib: theta, seesaw, Rallis, positivity and linear infrastructure

The 306 modules supply adelic/unitary geometry, discrete series, Weil representations, theta jets,
Rallis inner products, seesaw transport, spherical Hecke chains, determinant/lattice tools and
measure disintegration.  Rallis preserves nonvanishing and supplies norm identities; seesaw aligns
consumers; neither creates a seed or a new multiplicity increment.  Gain enters only when a
separate jet, valuation, or congruence theorem is attached at each level.

## 4. Cross-package invariants

The complete methodology exposes six invariants that must survive any migration to Schanuel:

| Invariant | Meaning | Principal owners |
|---|---|---|
| Seed | a period, section, minor or jet is already nonzero | Appendix; geometric Lib; spanning local models |
| Gain | every level adds a new independent vanishing/divisibility condition | derivative-upper; congruence modules |
| Identity | all transported gains belong to the same endpoint witness | determinant-congruence; arithmetic Galois/Hecke suppliers |
| Metric | determinant, Gram, covolume and height use compatible normalizations | determinant-congruence; spanning; general/adelic Lib |
| Uniformity | constants remain valid throughout the chosen scale/tower | all package contracts, especially arithmetic and upper bound |
| Consumer | the amplified quantity occurs in the final contradiction | reduction and public entrypoint chain |

Dropping any one invariant yields a formally interesting construction that need not advance the
actual conjecture.

## 5. Automated completion contract

`computations/check_rh_short_803_methodology_coverage.py` performs the following checks:

1. validates manifest metadata, unique module names/paths, source-path existence, import-closure
   membership, and sums of all 803 line counts;
2. recomputes `New = 306`, `Lib = 495`, and root entrypoints `= 2`;
3. assigns every manifest record to the seven explicit zone/domain packages and proves exactly one
   assignment per record;
4. validates the package counts and line totals in this ledger;
5. proves `RH-SHORT-LIB-SUPPLIER-MAP.json` covers the same 495 Lib modules and that its domain/line
   data match the manifest;
6. proves the geometric JSON records equal exactly the 306 geometric-domain modules;
7. executes every existing package subchecker and requires a successful `PASS:` result;
8. checks that all seven semantic methodology documents exist and retain their non-overclaim
   boundaries.

## 6. Schanuel boundary

This 803-module audit establishes complete methodology coverage of the readable short RH
repository.  It does not establish an embedding of an arbitrary tuple `(z_i, exp z_i)` into the
automorphic/CM/Galois data used by the proof.  It also does not prove the actual Schanuel orbit's
central or bottom Plucker coordinate is nonzero.  Consequently the audit supplies a complete tool
inventory and sharper migration contracts, but it does **not** prove Schanuel's conjecture. It does not change CRC-1 or Gate I.
