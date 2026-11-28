# Mature arithmetic-geometry suppliers for the active T4 height gates

Date: 2026-11-28

Source routed: the updated Feishu arithmetic-algebraic-geometry catalogue,
document token `XIyxd9hcPoYqpBxPBfYcEELdnIg`.

## 0. Verdict

The catalogue does not contain a black-box theorem proving the active integer
height inequality.  After comparison with the existing Bost, Nygaard,
condensed, syntomic and same-object audits, only two mature theorem families
have a direct, non-metaphorical interface with the current T4 objects:

1. Bost--Kunnemann arithmetic extension groups, applied to the **particular
   adjacent jet extension**, not merely to the average slope of the full
   kernel;
2. determinant of cohomology, Quillen anomaly and arithmetic
   Riemann--Roch, after constructing a proper metrized PD-jet realization of
   the literal exponential-jet complex.

The first reformulates the needed short right inverse exactly and may be
strictly narrower than all-quotient semistability.  The second could compute
an adjacent determinant line and its metric anomaly, but does not control a
last successive minimum.  Integral p-adic Hodge/prismatic theory can only
attack the finite-place torsion part after a geometric realization.
Taylor--Wiles patching, Chabauty--Coleman and condensed mathematics presently
remain analogies or bookkeeping for this gate.

```text
PARTICULAR_ADJACENT_EXTENSION_CLASS_IS_LITERAL:      TRUE
ITS_SIZE_MEASURES_INTEGRAL_SPLITTING_DEFECT:         TRUE
GENERAL_BOST_SLOPE_BOUND_CLOSES_ACTIVE_SCALE:        NOT_PROVED
PD_JET_DIRECT_IMAGE_REALIZATION_OVER_Z:              NOT_CONSTRUCTED
ARITHMETIC_RR_CONTROLS_TOTAL_DETERMINANT_IF_REALIZED: TRUE
ARITHMETIC_RR_CONTROLS_LAST_MINIMUM:                 FALSE
PRISMATIC_REALIZATION_OF_ROY_SELECTED_CONE:          NOT_CONSTRUCTED
TAYLOR_WILES_PATCHING_DATUM:                         ABSENT
CHABAUTY_COLEMAN_HEIGHT_SUPPLIER:                    FALSE_FOR_CURRENT_OBJECT
CONDENSED_REPACKAGING_CHANGES_FINITE_SMITH_DATA:     FALSE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The three gates and the input test

Write `E=Z^D`, let `J_T:E -> Z^T` be the literal origin exponential-jet
map, and put

```text
F_T=ker J_T,                 F_(T+q)=ker J_(T+q).     (1.1)
```

The current questions are:

```text
G1  adjacent quotient: find q independent, short lifts in F_T/F_(T+q);
G2  finite place: bound the Smith depth on the actual Roy-selected plane;
G3  same object: compare the Roy and T2 metrics on one saturated determinant
    line, with every finite index and Archimedean anomaly charged once.
```

A mature theorem is a direct supplier only if its hypotheses can be emitted
from `(E,J_T,F_T)` and its conclusion is a numerical inequality for G1--G3.
If a new motive, formal scheme, deformation ring, Hecke module or Selmer
variety must first be invented, the theorem is conditional infrastructure,
not a current supplier.

## 2. Bost--Kunnemann gives the exact adjacent object

Let the tail map be

```text
tau:F_T -> Z^q,
tau(P)=((D^(T+a)P)(0,1))_(0<=a<q),                  (2.1)
```

and put `K=F_(T+q)` and `Q'=im(tau)`.  Since `Q'` is free, there is an exact
sequence

```text
0 -> F_(T+q) -> F_T -> Q' -> 0.                     (2.2)
```

Equip the three real spaces with the literal Roy/coefficient metric and its
subspace and orthogonal quotient metrics.  Then (2.2) is an admissible
Hermitian extension in the sense of Bost--Kunnemann.  If `s_perp` denotes
the real orthogonal splitting, its arithmetic extension class is represented
by

```text
[s_perp] in Hom_R(Q'_R,K_R)/Hom_Z(Q',K).             (2.3)
```

Thus its size is the distance from the canonical real splitting to the
lattice of integral splittings.  This is precisely the **twisting part** of
the structured inhomogeneous lifting defect.  It is not the covering radius
of every coset and is not the average degree of `F_T`.

There is an important extra term.  With the orthogonal quotient metric the
map `s_perp` is isometric, but an integral basis of `Q'` can itself be long.
The extension size controls how cheaply such a basis can be lifted; it does
not prove that the quotient has a short integral basis.  That intrinsic
quotient covolume/successive-minimum term is exactly the adjacent determinant
problem.  Hence extension theory narrows the missing right-inverse estimate,
but does not replace the adjacent height estimate.

The saturated target

```text
Q_sat=im(tau_Q) intersect Z^q                           (2.4)
```

must be kept separate.  The finite group `Q_sat/Q'` is the Smith/Bockstein
obstruction and is not absorbed by the extension size.  Consequently a
correct adjacent estimate has three terms:

```text
finite index  log [Q_sat:Q']
+ intrinsic Hermitian height/minima of Q'
+ Archimedean extension size of (2.2).               (2.5)
```

This is a useful refinement of the existing Bost-slope audit: G1 can be
attacked by bounding one explicit class (2.3), without first proving that
every Harder--Narasimhan quotient of `F_T` is favorable.  However the general
Bost--Kunnemann upper bounds express extension size through slope invariants
of the participating Hermitian bundles.  Substituting only the presently
known average slope reintroduces the unresolved thin terminal quotient.
The noncircular target is therefore an explicit structured estimate for
`[s_perp]`, using the confluent jet/residue coordinates, not another average
slope estimate.

```text
AdjacentJetExtensionEstimate:
  compute (2.3) in the residue/partial-fraction basis;
  prove its distance to Hom_Z is exp(o(N)) at the active normalization;
  bound the determinant and required minima of the quotient Q';
  prove log[Q_sat:Q'] is subcritical on the same basis;
  retain the marked residue class and the literal Roy metric.
```

Primary source: J.-B. Bost and K. Kunnemann,
[*Hermitian vector bundles and extension groups on arithmetic schemes I*](https://arxiv.org/abs/math/0701343).

## 3. Arithmetic Riemann--Roch: a real candidate, but only for a determinant

The jet rows are iterations of the algebraic vector field

```text
D=d/dZ+W d/dW                                      (3.1)
```

at `(0,1)` on `G_a x G_m`.  Over `Q`, restriction along the truncated formal
flow `t |-> (t,exp t)` realizes `J_T` as restriction to a length-`T` formal
arc.  Integrally, ordinary Taylor coefficients introduce factorials, while
the derivative rows of `J_T` are integral.  The natural integral candidate
is therefore a divided-power jet thickening, not an ordinary finite flat
subscheme asserted without proof.

If one constructs on a proper arithmetic compactification `X`:

```text
* a line bundle L_(A,B) whose sections are the coefficient packet;
* an integral PD jet object Z_T supported at (0,1);
* a restriction complex RGamma(X,L_(A,B)) -> RGamma(Z_T,L|Z_T)
  equal, in declared bases, to the literal J_T;
* compatible Hermitian/Quillen metrics whose finite-dimensional quotient is
  the literal Schur metric;
```

then determinant-of-cohomology multiplicativity and arithmetic
Riemann--Roch compute the Arakelov degree of the adjacent determinant ratio
between `T` and `T+q`.  Bismut--Gillet--Soule anomaly formulas would book the
change between geometric and coefficient metrics, rather than silently
identifying them.

This would directly support G3 and the product of minima in G1.  It would not
by itself bound the last minimum or produce a short splitting: arithmetic RR
computes the degree of a determinant line, hence a sum of slopes.  A separate
near-semistability, Christoffel/projector bound, or explicit extension-class
estimate is still required.

The realizability issue is substantive.  The formal exponential arc is not
an algebraic curve over `Z`; a PD envelope must reproduce the literal
factorial/Smith lattice, and a proper compactification adds boundary and
metric anomaly terms.  Calling the finite matrix a direct image does not
establish these facts.

Primary sources: H. Gillet and C. Soule,
[*An arithmetic Riemann--Roch theorem*](https://doi.org/10.1007/BF01231343),
and J.-M. Bismut, H. Gillet and C. Soule,
[*Analytic torsion and holomorphic determinant bundles III*](https://www.imo.universite-paris-saclay.fr/~jean-michel.bismut/Bismut/1988b.pdf).

## 4. Integral p-adic Hodge and prismatic/Nygaard theory

Mature prismatic theorems attach a Nygaard-filtered Frobenius complex to
appropriate p-adic formal geometric input.  They can compare integral
crystalline, de Rham and etale realizations and expose genuine Frobenius
divisibility.  This makes them a plausible supplier for G2 only after the
PD-jet construction in Section 3 is upgraded, prime by prime, to a bounded
prism or a justified log-prismatic object.

Even then, three independent obligations remain:

1. identify the prismatic lattice with the literal Smith lattice of `J_T`;
2. prove the actual Roy-selected plane is transverse to the bad Nygaard
   grades, rather than merely bounding the whole cohomology;
3. return to the same Archimedean determinant line without dividing away the
   Frobenius factor.

Nygaard width or cohomological amplitude alone does not bound the Smith
exponent of an arbitrary primitive subplane.  Prismatic theory also has no
Archimedean metric, so it cannot by itself prove G3.

Primary source: B. Bhatt and P. Scholze,
[*Prisms and Prismatic Cohomology*](https://annals.math.princeton.edu/2022/196-3/p05).

## 5. Taylor--Wiles patching and derived deformation theory

The useful mature mechanism in Taylor--Wiles patching is specific: auxiliary
primes create variables forming a sufficiently transverse regular sequence;
compatible finite-level complexes are patched over a power-series ring; a
depth/codimension comparison yields freeness or nearly faithful support.

No corresponding T4 datum currently exists:

```text
deformation functor/ring: absent
Hecke or commuting control algebra: absent
compatible level tower at auxiliary primes: absent
level-lowering/control theorem: absent
regular-sequence dimension equality: absent
```

Selected label primes and multilevel theta resemble Taylor--Wiles primes only
combinatorially.  Without the displayed data, patching is not a theorem about
`J_T`.  Moreover, freeness of a patched ambient module would not bound the
depth of a bad specialization or the Euclidean norm of a splitting unless
the specialization parameters are proved transverse with controlled height.
Thus this branch is currently an invention analogy, not a mature supplier.

Primary source: F. Calegari and D. Geraghty,
[*Modularity lifting beyond the Taylor--Wiles method*](https://doi.org/10.1007/s00222-017-0749-x).

## 6. Chabauty--Coleman and nonabelian variants

Chabauty--Coleman converts a Mordell--Weil rank defect into p-adic analytic
functions vanishing on rational points.  Quadratic/nonabelian Chabauty uses
heights or Selmer varieties to create more such constraints.  The present
object is not a rational-point set on a curve with an emitted Jacobian,
Selmer condition or unipotent fundamental-group realization.  More
decisively, these methods produce p-adic zero loci, not an upper bound for
the Euclidean norm of an integral lift in (2.2).

Coleman integration could become a computational realization of a separately
constructed p-adic extension class, but it would still need an integral
comparison lattice and an Archimedean product-formula partner.  It supplies
neither G1 nor G3 for the current matrix and should not be prioritized for
the integer-height gate.

## 7. Condensed/solid mathematics

For the finite free complex `[E -> Z^T]`, passage to condensed or solid
modules preserves the kernel, Fitting ideals, Smith exponents and real
singular values.  Derived completion is useful for organizing compatible
`p^n` towers and Bocksteins; it cannot make a nonliftable marked class lift,
decrease a Smith exponent, or bound a least singular value.  The catalogue's
condensed branch becomes substantive only for a genuinely infinite-level
object after quantitative finite-level estimates are already available.

## 8. Priority after the updated catalogue

The mature-tool order for the active height problem is:

```text
1. AdjacentJetExtensionEstimate for the literal sequence (2.2).
2. PDJetDeterminantRealization, including the literal integral lattice and
   the Schur/Quillen metric anomaly.
3. Use Bost slopes and arithmetic RR as compilers after 1 or 2 supplies the
   missing quantitative input.
4. Add prismatic/Nygaard structure only to attack the finite Smith term in
   (2.5), and only after the geometric comparison is explicit.
5. Do not allocate proof budget to Taylor--Wiles, Chabauty or condensed
   repackaging until their missing input objects are actually constructed.
```

This routing is compatible with the current same-object rule: the integral
index, real splitting distance, determinant metric and every comparison
anomaly must be attached to one predeclared adjacent exact sequence.  It does
not infer a Schanuel proof from any catalogue entry.
