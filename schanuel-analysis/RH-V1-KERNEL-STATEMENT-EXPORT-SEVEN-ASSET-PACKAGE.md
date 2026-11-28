# RH V1 kernel, statement and export verification: seven-asset package

Date: 2026-11-26

## 1. Status and scope

For the released corpus, external build, statement, axiom and multi-checker
verification are complete.  The local mirror has the pinned source/toolchain and
read-only compiled dependency indexes, but this machine has not reproduced
`Main.olean`: two broad builds ended in scheduler-driven memory/resource failures.
Those failures are not elaboration counterexamples.

V1 verifies exported proof objects.  It does not close the declaration-level
mathematical methodology or semantic-interface audit.

## 2. Asset 1: verification causality graph

```text
source commit + source-file hashes
  -> pinned Lean 4.33.1 + pinned Mathlib revision
  -> compile all released modules
  -> inert export / `.olean` corpus
  -> exact five exported statements
  -> exact axiom closure
  -> Lean reference checker
  -> independent replay/checkers
  -> export hash and byte-for-byte reproduction
```

The recorded external route reports 175,187 compiled modules, a 61.57 GB export,
zero `leanchecker` rejects, and acceptance by `nanoda`, `con-leche`, `con-ron` and
`lean4lean`.  The five exported theorems all have the exact axiom output

```text
[propext, Classical.choice, Quot.sound]
```

and their statements were separately compared with the challenge statements.
No single step substitutes for the others: a source scan does not check terms, and
kernel acceptance does not establish statement identity by name alone.

## 3. Asset 2: artifact and statement normalization

The normalized artifact key is

```text
sourceCommit
sourceTreeHash / per-file hashes
Lean version and compiler commit
Mathlib revision and package manifest
build flags/platform
export format and export hash
declaration fully-qualified name
normalized statement
axiom closure
checker name/version/result
```

For the local mirror:

```text
source commit  7cbf7a0c32fca1badf05931879a37c3f8a2b03b4
Lean           v4.33.1
Mathlib        0df444a360eaa60ab8c11dca51a86af692955474
Main.lean      sha256 79950db1ad48869e7cd8774e6f7d01add301e373b2cc58cf1d7eb63ce6a59b5b
```

The externally reported `Main.olean` SHA-256 is
`9146dfb4148e24d2252e04c50742f3e49dd126dfcc5006d10bf5f873ddf796ad`.
The source hash and object hash are different evidence and must not be interchanged.

`src/Main.lean` exports exactly the five audited declarations: RH, the equivalent
zeta-zero statement, Dirichlet nonvanishing right of one half, all Dirichlet zeros
on the line, and the primitive-character version.

## 4. Asset 3: proof-term and resource budget

The external compiled walk reports approximately:

| Quantity | Recorded scale |
|---|---:|
| five-export constant union | 1,478,243 |
| RH constant closure | 1,478,219 |
| project modules contributing a term | 146,437 / 175,187 |
| Mathlib modules contributing a term | 5,081 |
| dependency edges | about 116 million |
| longest constant chain | 462 |

The local read-only node/module indexes are compressed and streamed.  The 128.6 MB
compressed edge table is absent, so exact parent-child and minimal-slice traversal
cannot be reconstructed locally from the present files.

Resource evidence has its own ledger: jobs, peak resident memory, disk/export size,
wall time, last completed task, process exit and whether an output object exists.
The local attempts launched roughly 16 Lean children, reached over 10,000 displayed
tasks and failed without `Main.olean`.  `-Kjobs=2` did not constrain Lake scheduling.
This is a resource/scheduler outcome, not a theorem result.

## 5. Asset 4: reusable verification interfaces

```text
ReproducibleSourceCertificate
  commit; fileHashes; toolchain; packageRevisions

ExportIdentityCertificate
  exportHash; byteIdentity; declarationNames; normalizedStatements

AxiomClosureCertificate
  declaration; exactAxioms; environmentHash

MultiKernelReplayCertificate
  referenceChecker; independentCheckers; zeroRejects; matchingArtifact

ResourceFailureCertificate
  command; schedulerWidth; peakMemory; progress; exit; outputAbsent

KernelSemanticSeparation
  kernelAccepted; statementMatched
  semanticInterfaceAudited; methodologyIntegrated
```

An acceptable V1 release record must bind every certificate to one artifact key.
Results from different commits, manifests or exports cannot be combined by theorem
name.

## 6. Asset 5: false-positive and failure certificates

Reject a verification claim if it relies only on:

1. compilation without exact exported-statement comparison;
2. a `sorry`/`admit` scan without kernel checking;
3. absence of top-level `axiom` text without exact transitive axiom closure;
4. an import closure presented as a proof-term dependency closure;
5. node/module membership presented as exact parent-child edges when the edge table
   is absent;
6. one checker presented as independent multi-kernel replay;
7. matching theorem names across different commits or package revisions;
8. a source-file hash presented as an `.olean`/export hash;
9. an OOM, access violation or missing transient `.olean` read presented as a
   mathematical inconsistency;
10. an external successful build presented as a successful local reproduction;
11. a kernel-accepted degenerate or misnamed interface presented as faithful to the
    intended mathematics;
12. the verified five conclusions presented as completion of every proof mechanism.

The source scanner's former `axioms` structure-field hit is a representative parser
false positive: declaration kind and normalized environment entry must be inspected.

## 7. Asset 6: semantic boundary

Kernel verification establishes that the exported term has the exported type under
the recorded axioms in the recorded environment.  Statement comparison establishes
that this type matches the challenge statement.  Neither proves that intermediate
names, record fields, geometric instances, normalizations, constants or informal
narratives have the intended meaning.

Consequently V1 cannot supply:

- the declaration--consumer--supplier semantic ledger;
- nondegeneracy of an abstract model;
- active-use rather than wide-import reachability;
- uniqueness of budget charging or object normalization across branches;
- a human mathematical account of all 1,478,243 constants;
- maturity of the extracted tools for a Schanuel proof.

Those belong to the corpus-fidelity and seven-asset methodology ledgers.  V1 is a
necessary conclusion certificate, not a sufficient methodology certificate.

## 8. Asset 7: low-memory audit

`computations/rh_v1_kernel_export_seven_asset_audit.py` recomputes the local
`Main.lean` and three compressed-index hashes, reads the pinned toolchain/manifest,
checks the five export declarations, and verifies the recorded external axiom,
checker, export-hash and resource-boundary anchors.

It streams file hashes and does not decompress dependency indexes, run Lean or start
a build.  Passing certifies consistency of the local evidence bundle; it does not
independently rerun the external kernels or close local full-build reproduction.
