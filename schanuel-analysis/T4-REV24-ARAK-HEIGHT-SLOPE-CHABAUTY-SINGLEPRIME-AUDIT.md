# Rev24 Arakelov/height/slope/Chabauty audit for the single-prime Hasse route

## 0. Source and verdict

Source read through Feishu `rawContent`:

```text
document_id: XIyxd9hcPoYqpBxPBfYcEELdnIg
title: 算术代数几何前沿理论工具名录
revision_id: 24
```

This audit uses only the catalogue entries concerning Arakelov geometry,
heights, Hermitian/Harder--Narasimhan slopes, Chabauty and nonabelian or
anabelian methods.  The catalogue is a routing document, not a source of
new quantitative inequalities.

For the current single-prime confluent route, the algebraic part is already
precise.  At one prime `p` the Hasse labels `(p,0),...,(p,r-1)` give paired
rank `2r`, the selected residual minors are `p`-units, and the complete
Hasse translation matrix `U_p` is unimodular.  The remaining metric object
is

```text
Q_H=S_H^t G_T2 (I-P_0) S_H,
P_0=S_0(S_0^tG_T2S_0)^(-1)S_0^tG_T2.                (0.1)
```

Neither `G_T2`, the based maps `S_0,S_H`, nor their cross pairing is emitted
on the actual growing source.

The rev24 tools give exactly two direct contributions:

1. **Arakelov same-object accounting.**  On one already declared metrized
   determinant line, multiplication by an integer `g` contributes finite
   lengths `r v_l(g)` and the Archimedean factor `|g|^r`; the product
   formula cancels them.  This validates the existing conormal-saturation
   cancellation.  It does not compare two independently declared metrics.
2. **Hermitian/adelic average slopes.**  Applied to the literal jet exact
   sequence, filtered slope inequalities recover the homogeneous average
   height exponent `9/10<1`.  They control a determinant/product of minima,
   not the minimum HN slope, an affine anchor-one class, or (0.1).

No rev24 entry directly supplies the missing integer-height inequality or
the weighted Gram.  The closest exact integer-height object is the
arithmetic extension class of the prescribed affine fibre; bounding its
specific size is open.  The closest metric object is a Hermitian bundle
whose Gram must first be pulled back from the actual T2 assembly; naming a
Hermitian metric does not construct that assembly or its cross block.

```text
SINGLE-PRIME HASSE RANK/UNIT/RETURN:                    PROVED ELSEWHERE
SAME-OBJECT ARAKELOV SCALAR CANCELLATION:               DIRECT AND PROVED
JET-KERNEL AVERAGE SLOPE EXPONENT 9/10:                 DIRECT AND PROVED
SPECIFIC AFFINE EXTENSION INTEGER HEIGHT:               OPEN
MINIMUM/HEREDITARY HN SLOPE AT o(N) DEFECT:             OPEN
ACTUAL GROWING G_T2 AND S_0,S_H:                        NOT CONSTRUCTED
WEIGHTED HALO CROSS PAIRING / Q_H:                      OPEN
CHABAUTY OR NONABELIAN DIRECT INPUT TO THESE GAPS:       NONE
SCHANUEL ENDPOINT:                                      OPEN
```

## 1. Tool-by-tool classification

| rev24 tool | theorem or status in its proper setting | actual contribution here | missing hypothesis or type error |
|---|---|---|---|
| Arakelov geometry; arithmetic intersections; adelic line bundles | unconditional formalism after an arithmetic model and metrics are fixed | combines Smith/length and Archimedean norm on one determinant line; cancels one common scalar | no actual global T2 arithmetic model, assembly map, or pulled-back metric |
| Hermitian vector bundles and slopes | unconditional degree/HN formalism | types the jet exact sequence and proves average-slope/product bounds | average degree does not bound the worst quotient; current raw jet lattice has critical hereditary slope obstructions |
| Arithmetic Riemann--Roch | theorem under proper Hermitian-geometric hypotheses | could compute a determinant-of-cohomology degree after a geometric realization exists | gives total determinant/average degree, not the lower frame bound or cross pairing in (0.1); no such realization is emitted |
| Weil height and Northcott | unconditional for fixed ample height | finiteness after a height bound | supplies no bound for the distinguished integral affine lift and no Gram matrix |
| Neron--Tate height | positive quadratic form modulo torsion on a polarized abelian variety | would be an SPD owner if the literal two-log/Hasse lattice mapped functorially to one Mordell--Weil lattice | no such same-object map exists; relabelling arbitrary abelian points loses the Roy labels |
| Faltings height | scalar height of an abelian variety | none for a growing coefficient-source Gram | scalar moduli height is not a bilinear form on the Hasse halo |
| height pairings | pairing after cycles/dual objects, models and local terms are supplied | a possible future metric provider | no complementary cycles, polarization, local indices, or comparison map from `S_0,S_H` |
| equidistribution/Bogomolov | theorems in their stated small-point settings | none | no sequence of algebraic points approaching a canonical minimum; they do not estimate one prescribed extension class |
| Fargues--Fontaine/HN slopes | unconditional for an actual Frobenius/Galois realization | possible future organization of finite slopes | the Hasse coefficient lattice has no emitted Frobenius-bearing vector bundle; importing its slopes would change owner |
| classical Chabauty--Coleman | theorem when a curve and `rank J(Q)<genus` are given | none | no curve, Jacobian, Mordell--Weil group, or Coleman functions representing the weighted halo |
| quadratic Chabauty | conditional method using a curve, p-adic heights and adequate Neron--Severi/rank inequalities | none | the single chosen prime and Hasse rows do not create a global p-adic height or its all-place comparison |
| Chabauty--Kim/nonabelian Chabauty | established framework in cases; effective/global dimension steps remain problem-dependent | none | no unipotent fundamental group, Selmer variety, global/local dimension inequality, or map from the Roy source |
| Coleman and iterated integration | p-adic analytic functions on a suitable curve | none | local p-adic functions do not supply a real positive Gram or an integral lift bound |
| descent, Mordell--Weil sieve, Brauer--Manin | arithmetic point-elimination tools; Brauer--Manin is not universally complete | none | current target is a short integral vector/metric comparison, not existence of rational points on a supplied variety |
| anabelian Hom/Isom/Section programmes | reconstruction framework; Section conjecture is open | none | even a section classification would not quantify coefficient height or (0.1) |

The table distinguishes a theorem with absent hypotheses from an open
conjecture.  Chabauty itself is not being labelled conjectural: its input
objects and rank hypotheses are absent.  Conversely, the general Section
conjecture is explicitly open and cannot be booked as a lemma.

## 2. What Arakelov and slopes really close

Let `P:Z^r -> Lambda` be one fixed based production map and let `gP` be the
same map multiplied by one integer.  Their rational image and saturation
coincide.  For every finite prime `l`,

```text
length(Lambda_l/im(gP))
 =length(Lambda_l/im(P))+r v_l(g).                  (2.1)
```

For one fixed metric `h_v` on that same determinant line,

```text
||wedge^r(gP)||_(h_v)=|g|_v^r ||wedge^rP||_(h_v).  (2.2)
```

The product formula cancels the added scalar.  This is the direct Arakelov
gain from rev24's all-place viewpoint.  It cannot cancel

```text
delta_infinity
 =1/2 log det(Z^tG_Roy Z)
  -1/2 log det((S Z)^tG_T2(S Z)),                   (2.3)
```

because (2.3) compares different metrics, not one rational scalar on one
metrized line.

For the jet kernel `F=ker J_T`, filtered slopes apply to

```text
0 -> F -> E -> im J_T -> 0.                         (2.4)
```

They recover the average exponent

```text
2u-(t0+t1)=27/10-9/5=9/10.                         (2.5)
```

But determinant one does not control a minimum slope.  The rational Grams

```text
G_q=diag(q^(-2),q^2)                                (2.6)
```

all have determinant one and average log slope zero, while their condition
number is `q^4`.  Thus arithmetic Riemann--Roch, total Arakelov degree, or
an average Bost bound cannot replace the needed all-quotient/frame estimate.

## 3. Why heights do not manufacture the weighted Gram

A positive height pairing can define a Gram only after its owner is fixed.
For Neron--Tate this means one polarized abelian variety and actual
Mordell--Weil points; for cycle heights it means complementary cycles,
regular models and local indices.  The current source instead consists of
based Hasse coefficient directions and a specified T2 assembly.

A valid height bridge would have to emit, before exteriorization,

```text
HeightOwnerBridge:
  Hasse/Roy source --S--> one global arithmetic height owner,
  G_Roy=S^t G_height S,
  T P=D_height S,
```

with all labels, integral indices and local terms preserved.  Rev24 lists
the possible height theories but no theorem constructing this bridge.

Even fixing the two marginal blocks does not determine the missing metric.
For `0<t<1`,

```text
G_+(t)=[[1,t],[t,1]],       G_-(t)=[[1,-t],[-t,1]] (3.1)
```

have identical positive marginals, determinant and Schur complement.  On
the fixed graph vector `(1,1)`, their squared norms are respectively
`2(1+t)` and `2(1-t)`, with unbounded ratio as `t -> 1`.  Therefore a
catalogue entry promising a positive height on each marginal still does not
determine `S_0^tG_T2S_H`.

## 4. Chabauty and nonabelian methods

The single-prime construction and Chabauty both use one prime, but that is
only a superficial similarity.  Chabauty starts from a global curve and a
global Mordell--Weil or Selmer condition, then uses local p-adic integration
to cut its rational points.  The current route starts from an integer
coefficient lattice and needs a short affine lift plus an Archimedean
weighted frame.

To make Chabauty relevant one would first need a new geometric realization
supplying all of the following:

```text
1. a curve or hyperbolic variety whose rational points encode the Hasse
   coefficient vectors;
2. a functorial map from the literal Roy/T2 source to its Jacobian or
   unipotent fundamental group;
3. verified Mordell--Weil/Selmer dimension inequalities;
4. a comparison from Coleman/iterated integrals to the exact integer Hasse
   rows;
5. an all-place height identity whose real component is the actual G_T2;
6. an effective bound at the active growing dimensions.
```

None is present.  Assuming them would contain essentially the missing
height/Gram bridge rather than prove it.  Mordell--Weil sieving, descent and
Brauer--Manin likewise answer a rational-point membership problem, not the
quantitative lattice problem currently open.

## 5. Open-conjecture firewall

The following rev24 entries must not be used as established inputs:

```text
Vojta conjecture:                  open in general;
abc conjecture:                    no generally accepted proof;
Szpiro conjecture:                 open in general;
Grothendieck Section conjecture:   open in general;
Hom/Isom anabelian conjectures:    conjectural in the stated breadth;
IUT claimed abc/Szpiro output:     not broad mathematical consensus.
```

Even conditional use would first require a written implication from the
conjecture to the specific affine extension height or weighted cross Gram.
Rev24 gives no such implication.  These entries therefore contribute zero
to the unconditional proof ledger.

## 6. Exact next target after rev24

The catalogue does not change the current endpoint.  The minimal useful
theorem remains

```text
SinglePrimeMetrizedHeightBridge:
  emit the actual based growing T2 source and positive G_T2;
  emit label-preserving S_0,S_H from the one-prime Hasse endpoint;
  prove the chain/evaluation squares and all finite indices;
  compute C=S_0^tG_T2S_H and Q_H from (0.1);
  prove a joint lower/upper frame bound with logarithmic loss o(N^u);
  identify any Arakelov/height model with this same object, rather than
  replacing G_T2 after the fact.
```

Arakelov geometry can then account for its local terms, and slope
inequalities can compile a proved frame/all-quotient estimate.  They do not
supply this theorem on their own.

## 7. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_rev24_arak_height_slope_chabauty_singleprime.py
```

The checker verifies the source revision marker, the relevant current-route
status declarations, the average-slope exponent, the determinant-one slope
counterexample and the cross-Gram non-identifiability example.
