# External theorem suppliers for primitive actual rho and Plucker nonvanishing

Date: 2026-11-26

## Verdict

Standard external theorems give two genuine but restricted suppliers.

1. A monic integral Groebner basis, a strict Schreyer resolution and an
   integral splitting give a primitive actual-coordinate map `rho`.  This
   instantiates the existing product-totalized monic subclass, including
   `P=(Y-X^2)`.  It does not instantiate the complete coupled
   production/conormal endpoint, whose first missing datum is a chain-valued
   conormal augmentation.
2. Lindstrom--Gessel--Viennot and total positivity prove nonvanishing when
   the relevant matrix is the boundary/path matrix of an acyclic planar
   network with nonnegative weights, or is already known to lie in a
   specified totally nonnegative Grassmann cell.  This applies to the
   Jordanized pure top-additive packet.  It does not apply to the final
   transported two-plane, whose required coordinate is `det(F Z_B)` and
   whose full transfer has mixed, non-reorientable Plucker signs.

No surveyed theorem supplies the missing hypotheses automatically.  In
particular, rational Groebner exactness, Artin--Rees stabilization, Spencer
formal exactness, generic Grassmannian rank, and Plucker relations do not
imply either an integral primitive image or nonvanishing of one prescribed
Plucker coordinate.

All sources below are algebraic or combinatorial.  None assumes Schanuel's
conjecture, an equivalent transcendence statement, or any unproved
exponential-algebraic-independence conjecture.

## 1. Exact targets in the current proof object

### 1.1 Primitive actual-coordinate image

For the complete degree-zero endpoint, the required map is

```text
rho_T:C_(0,T) -> L_T,
rho_T d_(1,T)=0,
ker_Z(rho_T)=im(d_(1,T))^sat,
rho_T(C_(0,T))=L_T.                                  (1.1)
```

Equivalently, the induced full-rank map

```text
bar(rho_T):C_(0,T)/im(d_(1,T))^sat -> L_T             (1.2)
```

must have only unit Smith factors.  A rational isomorphism, a primitive
constant and evaluation compatibility do not imply (1.1).

The current coupled endpoint has an earlier obstruction.  Its emitted `j0`
satisfies

```text
j0 d_literal=phi h !=0.                              (1.3)
```

After mapping to the emitted actual core with differential `3 phi`, the
first common column leaves an exact order-three class.  Thus `j0` is not a
candidate for (1.1).  On the larger multigenerator/conormal endpoint, the
full componentwise evaluation row similarly has `lambda d_1 !=0`; a
degree-one target and an identity `rho_0d_1=delta_G rho_1` are missing.

### 1.2 Prescribed Plucker nonvanishing

After the exact bottom graph reduction, the final target is

```text
det(F Z_B) != 0                                      (1.4)
```

for every allowed `B`, including the parity-dependent defect and recovery
steps.  In an adapted basis this is one specified Plucker coordinate of a
two-plane in a six-dimensional quotient.  Rank two says only that at least
one Plucker coordinate is nonzero; (1.4) requires avoidance of one fixed
Schubert divisor.

## 2. Groebner and Schreyer suppliers

### 2.1 What the original theorems give

Buchberger's criterion and division algorithm construct standard monomial
normal forms over a field; the original theory is in Buchberger's 1965
thesis, available in an English translation with DOI
[10.1016/j.jsc.2005.09.007](https://doi.org/10.1016/j.jsc.2005.09.007).
For coefficient rings, Pauer develops reduced Groebner bases over
commutative Noetherian coefficient rings in
[Gröbner bases with coefficients in rings](https://doi.org/10.1016/j.jsc.2007.06.006).

The fraction-free conclusion needed here requires more than existence of a
ring Groebner basis.  The relevant finite-window conditions are:

```text
GB1 every leading coefficient used in division is a unit, preferably 1;
GB2 the standard monomials in the window form a free Z-basis of L_T;
GB3 reduction does not leave the selected filtered window;
GB4 [standard-monomial section | boundary basis] is unimodular. (2.1)
```

Under these conditions normal-form reduction is an integral surjection and
the standard-monomial inclusion is a primitive section.

Schreyer's standard-basis method constructs Groebner bases for syzygy
modules and hence free resolutions from standard representations.  A
primary published source is
[Schreyer, *A standard basis approach to syzygies of canonical curves*](https://doi.org/10.1515/CRLL.1991.421.83).
Its usable conditions here are:

```text
SC1 a fixed monic standard basis and Schreyer order;
SC2 every S-pair has a standard reduction in the same coefficient ring;
SC3 recursive syzygy reductions are strict for the chosen filtration;
SC4 the truncation retains every basis element and return term it meets.
                                                               (2.2)
```

Schreyer exactness supplies the syzygies.  It does not by itself prove GB4,
identify the resulting lattice with an externally fixed `L_T`, or compare
the Schreyer bases with the literal production labels by a unimodular map.

### 2.2 Where these theorems instantiate

They instantiate the current monic product subclass:

```text
P=(Y-X^2), wt(X)=1, wt(Y)=2,
rho_T(X^aY^b)=X^(a+2b).
```

The relation is monic, standard monomials stay in the window, the displayed
section/boundary matrix is unimodular, and the split four-face contraction
preserves the surviving standard-monomial factor.  Here `bar(rho_T)` is
literally the identity, so its Smith factors are all one.

They also give an arbitrary-fixed-prime package after localization at one
integer `D`: over `Z[1/D]`, a rational reduced Groebner basis and its finite
Schreyer reductions become monic.  This proves a localized split model, not
primitive descent over `Z`.  If `D>1`, the cleared lattice may have nonunit
Smith factors.  The elementary relation `2X-Y` already gives the comparison
`diag(1,2,...,2^T)` between cleared standard monomials and the actual
coordinate lattice.

Therefore the external Groebner/Schreyer supplier closes actual `rho` only
under (2.1)-(2.2) over `Z`, or after an additional explicit Smith proof that
the localized comparison has primitive image at every prime dividing `D`.
Those conditions are not present on the complete coupled endpoint.

## 3. Rees, Artin--Rees and Spencer suppliers

Rees's extended graded ring proof gives eventual control of intersections:
for a Noetherian ring and ideals `a,b`, there is a `k` such that

```text
a^n intersect b = a^(n-k)(a^k intersect b), n>=k.
```

This is Rees, *Two classical theorems of ideal theory*, Proc. Cambridge
Philos. Soc. 52 (1956), 155--157; the statement and original bibliographic
entry are reproduced in the [London Mathematical Society memoir of
Rees](https://mathshistory.st-andrews.ac.uk/LMS/rees_david_lms_obit.pdf).

Applied to the present filtration, Artin--Rees can supply a finite generation
or bounded-delay statement for a Rees defect.  It does **not** say

```text
(im Rees(d):z^infinity)=im Rees(d),                  (3.1)
```

does not give exponent zero, and does not make a finite-index image
primitive.  Thus it can bound a collar or eventual filtration shift but
cannot prove the unit Smith condition in (1.2).

Spencer's formal theory constructs formally exact complexes when the symbol
is involutive/formally integrable; a primary source is
[Spencer, *Overdetermined systems of linear partial differential
equations*](https://doi.org/10.1090/S0002-9904-1969-12129-4), with Quillen's
earlier formal treatment recorded in
[*Formal Properties of Over-determined Systems of Linear Partial Differential
Equations*](https://books.google.com/books?id=xDeKtgAACAAJ).

For the current endpoint, a Spencer theorem would require:

```text
SP1 the actual symbol complex, not only one displayed successor arrow;
SP2 formal integrability/involutivity after relation totalization;
SP3 every finite-window face and corner retained with its sign;
SP4 an integral lattice comparison, not only exactness over a field.
                                                               (3.2)
```

The current files verify selected Spencer arrows and finite prototypes, but
do not emit SP1 for the complete all-window coupled complex.  Even SP1--SP3
over `Q` would not imply SP4 or primitive `rho` over `Z`.

## 4. Total positivity and Grassmannian suppliers

### 4.1 LGV and planar paths

Gessel and Viennot express minors of suitable path matrices as sums over
nonintersecting path families in
[*Binomial determinants, paths, and hook length formulae*](https://doi.org/10.1016/0001-8708(85)90121-5).
For a direct positivity/nonvanishing conclusion the required data are:

```text
LGV1 an acyclic directed planar network;
LGV2 ordered sources and sinks compatible with the planar boundary order;
LGV3 nonnegative edge weights in the parameter range;
LGV4 at least one vertex-disjoint path family for the selected minor.
                                                               (4.1)
```

Then the selected minor is a nonnegative path sum and LGV4 makes it positive.

This applies to the pure top-additive Jordan packet already isolated in the
workspace.  Its stay/lower bidiagonal blocks have a unique lowest path; the
fixed additive chart is nonzero by the coprime-resultant argument.  Hence the
external path theorem supports that local nonvanishing theorem.

It does not apply to the full final transport.  The additive extensions,
defect maps and colour leakage produce mixed signed Plucker coefficients;
finite exact tests show that the relevant positive specializations cannot be
reoriented to one-sign Plucker coordinates.  No acyclic nonnegative network
whose boundary measurement is the complete `Z_B` recurrence has been
emitted.  Removing negative terms would remove the cancellation that (1.4)
measures.

### 4.2 Totally nonnegative Grassmannians

Postnikov's primary treatment
[*Total positivity, Grassmannians, and networks*](https://arxiv.org/abs/math/0609764)
parametrizes totally nonnegative Grassmann cells by planar networks and
identifies the cells with nonnegative parts of matroid strata.  To use it for
the fixed target coordinate one must prove:

```text
TPG1 Z_B lies in Gr(2,6)_>=0 after one fixed reorientation;
TPG2 all B lie in one specified positroid cell, including defect steps;
TPG3 the target basis indexing det(FZ_B) belongs to that positroid;
TPG4 its network parameterization has strictly positive parameters on at
     least one path family for that basis.                       (4.2)
```

TPG1--TPG4 would prove (1.4).  None is currently established.  Bounded
samples with `det(FZ_B)>0` do not prove cell invariance, and the exact
recurrence can cross a Schubert divisor without losing rank.

Fomin and Zelevinsky give efficient criteria and positive factorizations for
totally positive matrices in
[*Total positivity: tests and parametrizations*](https://arxiv.org/abs/math/9912128).
For example, positivity of the prescribed initial-minor test set implies
total positivity.  This is a test after positivity of those minors has been
proved; it is not a theorem that an arbitrary signed recurrence is totally
positive.  The current full transfer fails the required fixed-reorientation
sign condition, so these criteria cannot presently be instantiated.

### 4.3 Plain Plucker relations are insufficient

Plucker relations define the Grassmannian and permit chart exchanges, but
they do not force a chosen coordinate to be nonzero.  The zero locus of the
coordinate in (1.4) is a genuine Schubert divisor.  Straightening can express
products or exchange coordinates only after a nonzero chart, positroid cell,
or leading-term certificate has been supplied.  Using the desired
nonvanishing as the chart hypothesis would be circular.

## 5. Applicability table

| External theorem | Strict hypotheses that matter | Current instantiation | Verdict |
|---|---|---|---|
| Buchberger/Pauer normal forms | monic/unit leading coefficients; window-stable standard monomials | monic product subclass | applies there only |
| Schreyer syzygy theorem | monic standard reductions; strict retained truncation | abstract localized relation factor | gives resolution, not integral production attachment |
| Artin--Rees | Noetherian adic filtration | relation/Rees support | bounded delay only; no primitive image |
| Spencer formal exactness | complete involutive symbol and full signed complex | selected arrows/prototypes | complete coupled hypotheses absent |
| LGV | acyclic planar nonnegative network and disjoint paths | pure top-additive Jordan block | applies locally |
| Postnikov positroid cells | one fixed TNN cell and target basis in its matroid | final `Z_B` orbit | cell membership/invariance absent |
| Fomin--Zelevinsky TP tests | positivity of an exact test set or positive factorization | signed full transfer | hypotheses fail |
| Grassmann/Plucker relations | rank plus chart data | final two-plane | rank proves only some coordinate nonzero |

## 6. Minimal noncircular suppliers

The external literature reduces the live work to two concrete certificates.

For primitive actual `rho`, emit either:

```text
one integral monic/strict Schreyer package in the literal production bases,
including the returned conormal target complex and a unimodular section;
```

or:

```text
the complete chain-valued rho and an exact Smith computation proving that
bar(rho) has only unit factors at the finitely many localization primes.
```

For Plucker nonvanishing, emit either:

```text
a fixed reorientation and positive-network/positroid certificate satisfying
TPG1--TPG4 for the complete parity-dependent recurrence;
```

or a direct defect-aware invariant-cone/Wronskian proof of `det(FZ_B)!=0`.
The latter need not use total positivity, but it must control the actual
signed recurrence rather than a positive associated-graded substitute.

## Status

```text
external monic Groebner/Schreyer supplier for split subclass       VALID;
external supplier for arbitrary localized relation factor over Z[1/D] VALID;
primitive descent to complete literal Z endpoint from those theorems NOT SUPPLIED;
LGV supplier for pure top-additive block                         VALID;
TP/positroid supplier for final fixed Plucker coordinate          NOT APPLICABLE YET;
theorem equivalent to Schanuel used                               NO;
actual rho / final Plucker nonvanishing / Schanuel                 OPEN.
```
