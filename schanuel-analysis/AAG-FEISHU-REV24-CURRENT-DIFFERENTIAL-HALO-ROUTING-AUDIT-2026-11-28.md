# AAG Feishu current-versus-revision-24 halo routing audit

Date: 2026-11-28

Remote source: Feishu document `XIyxd9hcPoYqpBxPBfYcEELdnIg`,
"算术代数几何前沿理论工具名录".

Local baseline:

* `AAG-FEISHU-REV24-INCREMENTAL-GATE-AUDIT-2026-11-28.md`;
* `ARITHMETIC-ALGEBRAIC-GEOMETRY-FRONTIER-ROUTING-2026-11-28.md`;
* `AAG-MATURE-THEOREM-SUPPLIER-AUDIT-2026-11-28.md`.

## 0. Source identity and verdict

The Feishu document API reports

```text
document_id: XIyxd9hcPoYqpBxPBfYcEELdnIg
revision_id: 24
title:       算术代数几何前沿理论工具名录
```

The current raw body has `16,147` characters and `197` lines.  It contains
the same named entries already routed by the local revision-24 audit,
including

```text
Taylor--Wiles--Kisin Patching
Fargues--Scholze geometrization and spectral action
Derived fiber products and derived deformation theory
Condensed cohomology and solid tensor products
Zilber--Pink, Pila--Zannier and Ax--Schanuel
```

Therefore there is no current-versus-revision-24 textual increment to route.
The user's statement that the catalogue has been optimized is compatible
with revision 24 itself being the optimized version; it is not evidence of a
revision later than 24.  In particular, none of the four families below is a
new theorem supplier relative to the existing audit.

The useful result of this recheck is a stricter routing against the now
explicit single-prime Hasse halo and the older multinode fold obstruction:

```text
REMOTE TEXTUAL DELTA AFTER REVISION 24:                 NONE
NEW ACCEPTED INTEGER-HEIGHT INEQUALITY:                 NONE
NEW SAME-OBJECT SINGLE-PRIME HALO COMPLEX:              NONE
NEW LABEL- AND SMITH-PRESERVING COMPARISON:             NONE
NEW WEIGHTED ARCHIMEDEAN GRAM COMPARISON:               NONE
CURRENT AAG VALUE:                                      OBJECT COMPILERS
SCHANUEL PROVED:                                        FALSE
```

## 1. Admission test at the current halo gate

For a selected prime `p`, the relative high-precision construction has the
shape

```text
J_p=(R,H_p)^t : Z -> Z direct-sum Z^(2r),
R=F_L/F_T,       L=T+2r.                               (1.1)
```

With several labelled nodes, these maps form the node-unfolded direct sum.
The exact Cech fold removes only the node-difference part after labelled
exterior owners have been extracted.  A shared free halo of rank `2r`
remains.  Thus a tool is directly useful only if it supplies at least one of
the following on this literal based object:

1. an integral complex whose differential is (1.1), not a rationally
   equivalent or isogenous replacement;
2. preservation of the selected-prime label, primitive saturation,
   determinantal divisors and the old `F_T^r` owner;
3. a rank-`2r` halo-return consumer and its weighted T2 Gram;
4. a quantitative subcritical bound for the remaining Smith/height cost.

Giving a categorical home for (1.1), proving qualitative exactness after
inverting `p`, or classifying characteristic-zero exceptional loci does not
meet this test.

## 2. Four-family differential classification

| family in current Feishu body | new since local rev24 audit | possible current role | direct single-prime halo supplier | integer-height supplier |
|---|---:|---|---:|---:|
| Galois deformation and Taylor--Wiles--Kisin patching | no | conditional perfect-complex/depth compiler | no | no |
| Langlands, Fargues--Scholze and Shtuka | no | possible geometric/Frobenius owner | no | no |
| derived and condensed/solid mathematics | no | exactness, Tor and completion bookkeeping | diagnostic only | no |
| unlikely intersections and Ax--Schanuel | no | exceptional-locus/rank-drop classifier | no | no |

No row changes the proof status.  The distinctions below record what would
have to be constructed before each family becomes more than an analogy.

## 3. Galois patching: a conditional compiler, not a local inequality

The current Feishu body names pseudorepresentations, universal deformation
rings, Taylor--Wiles auxiliary primes, Taylor--Wiles--Kisin patching,
completed cohomology and derived deformation theory.  All were already
explicitly covered in the revision-24 and mature-supplier audits.

A genuine halo application would require a stationary deformation problem
`Def_Hasse` with all of the following data:

```text
cotangent/obstruction differential = literal J_p;
dual Selmer obstruction            = literal halo homology;
Taylor--Wiles variables             = label-preserving regular parameters;
patched perfect complex             = compatible in T and L;
specialization                      = preserves Smith and F_T^r owners;
metric comparison                   = preserves the weighted T2 Gram.
```

No such deformation functor, Galois representation, Hecke action, compatible
level tower or control theorem is present.  The selected primes in the
Schanuel construction are not Taylor--Wiles primes merely because both are
auxiliary primes.  Patching can propagate transversality once a regular
sequence and a perfect complex exist; it cannot manufacture the required
local Smith inequality or the old determinant owner.

Classification: **conditional structural compiler**.  It does not attack
the current integer-height gap until `Def_Hasse` is constructed literally.

## 4. Langlands and Shtuka: a possible owner with two missing comparisons

The current body includes local and p-adic Langlands, Fargues--Scholze
geometrization, `Bun_G`, geometric Satake, Hecke modifications, global/local
and p-adic Shtukas, local Shimura varieties and spectral action.  These are
also already included in the revision-24 routing.

The only non-metaphorical proposed interface remains a
`LiteralRoyBKFModification`: a BKF/Fargues--Fontaine modification whose
integral specialization is the literal selected map and whose modification
lengths equal its Smith exponents.  For the halo this proposal must be
strengthened:

```text
* the old T-level modification owns F_T^r;
* the relative T -> T+2r modification owns R and H_p on one based line;
* selected-prime labels survive until exterior-owner extraction;
* a comparison identifies the residual rank-2r halo consumer;
* an independent Archimedean comparison identifies its weighted Gram.
```

Shtuka legs and Hecke modifications suggest a language for labelled local
modifications, but no known construction attaches such a Shtuka to the
literal exponential derivative packet.  Even a successful finite-place
construction gives a non-Archimedean polygon, not the Roy/T2 Euclidean
metric and not an integer-height bound by itself.

Classification: **highest-value geometric-owner invention target**, but not
a present supplier.  Its immediate burden is construction and exact integral
comparison, not invoking a general Langlands correspondence.

## 5. Derived and condensed mathematics: the correct diagnostic layer

Derived fiber products, cotangent complexes, obstruction theory, stable
infinity-categories, six operations, condensed cohomology and solid tensor
products all occur in the current revision-24 body.

These tools do have a precise current use.  They can type the relative cone,
retain its middle homology, and prevent the false inference that

```text
Z --(R,H_p)^t--> Z direct-sum Z^(2r)
```

becomes contractible merely because it is a graph over `Q`.  Likewise they
can express the unit Cech node fold and its naturality obligations.  This is
valuable diagnostics: the mod-`ell` homology for `ell|R` and the residual
free halo must remain visible in any totalization.

But for a finite free complex, condensed/solid passage preserves the same
Fitting ideals and Smith exponents.  Derived completion can organize a
compatible `p^n` tower; it does not shorten a Smith exponent.  A cotangent
complex records an obstruction group; it does not bound its length.  Six
operations do not create the missing rank-`2r` consumer or weighted Gram.

Classification: **direct diagnostic and bookkeeping tool, zero inequality
gain**.  It should be used to validate a proposed owner, not cited as the
owner's quantitative theorem.

## 6. Unlikely intersections: useful for structural exceptions only

The current body contains unlikely intersections, Andre--Oort,
Zilber--Pink, Pila--Zannier, o-minimality, Ax--Schanuel and special
subvarieties.  This family was already routed in revision 24.

Its plausible contribution is upstream: if a family of halo matrices has
an unexpected characteristic-zero rank drop, Ax--Schanuel or an
unlikely-intersection theorem may force the parameters into a special
algebraic locus.  This can help classify persistent degeneracy and justify a
generic rank statement.

That conclusion is categorically weaker than the active requirement.  The
single-prime gate asks for an integral, quantitative statement at a declared
prime and on the actual Roy-selected plane.  Pila--Wilkie counting and
Galois-orbit lower bounds do not produce a unit minor, bound a Smith depth,
retain the `F_T^r` determinant owner, or compare the weighted real Gram.
Typical finiteness/structure conclusions are also ineffective at the needed
height scale.

Classification: **upstream exceptional-locus classifier**.  It may support
rank/transversality after an algebraic parameter-space realization, but it
does not attack the integer-height inequality.

## 7. Changed routing caused by later halo results, not by Feishu text

Although the remote document has not changed, the local target has.  The
revision-24 report proposed BKF, derived deformation and Selmer owners before
the exact halo-return rank obstruction was isolated.  The later result forces
four refinements:

1. A finite-place owner must be **relative in precision**, simultaneously
   owning the old `F_T^r` line and the increment `R=F_L/F_T`.  Owning only
   the new rows is insufficient.
2. Any retained multi-node descent must extract the labelled top exterior
   owner before applying the unit Cech fold.  The newer one-prime Hasse
   confluence bypasses this branch because its shared-halo translation is
   unimodular.
3. The endpoint cannot be the old scalar Common--Roy certificate.  The
   one-prime construction supplies the algebraic rank-`2r` shared-halo
   consumer, but a valid global owner must still expose its actual weighted
   T2 Gram.
4. The finite part is now literal: the two-channel Hasse multiplication
   matrix has selected-prime depth `2rT-r^2`, attaches to actual repeated T2
   lines, and the full-`2r` bottom consumer preserves its determinant.  The
   first missing comparison is therefore the Roy-small complex top exterior
   for that same matrix, followed by its ambient T4 chain lift.

These are new obligations on the old catalogue routes; they are not new
theorems obtained from the catalogue.

## 8. Actionable priority

```text
DONE construct the finite rank-2r repeated-line consumer and its exact
     q_* determinant ledger;
P0  identify the old F_T^r determinant owner on the same based line;
P0  construct a nonzero Roy-small analytic top exterior for the same
    selected-prime full-rank matrix;
P0  lift that map through the literal T4 relation/conormal/four-face chain;
P1  ask whether a literal BKF/Shtuka modification reproduces the exact
    relative Smith polygon without losing prime labels;
P2  use derived/condensed formalisms to verify cone, Cech and completion
    naturality after the literal owner exists;
P3  use unlikely-intersection tools only if a concrete algebraic family of
    rank-drop loci is emitted;
HOLD Taylor--Wiles patching until a real Galois/Hecke deformation datum is
    constructed.
```

No separate mathematical checker is added.  This audit proves no new matrix
identity; its decisive external fact is the Feishu API's current
`revision_id=24`.  The algebraic halo and node-fold claims remain covered by
the existing low-memory checks:

```powershell
python schanuel-analysis/computations/check_t4_halo_return_node_fold_augmentation.py
python schanuel-analysis/computations/check_t4_rev24_arak_height_slope_chabauty_singleprime.py
```

The first verifies the rank obstruction, mod-prime homology and unit Cech
fold.  The second verifies the revision-24 route contract, the average-slope
limitation, determinant-one minimum-slope obstruction, weighted cross-Gram
non-identifiability and the direct/conditional/diagnostic classification
firewall.
