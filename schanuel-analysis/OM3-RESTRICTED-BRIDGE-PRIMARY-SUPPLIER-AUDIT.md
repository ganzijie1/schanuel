# Primary-supplier audit for the certificate-dependent OM-3 bridge

Date: 2026-11-26

## 0. Verdict

The search found no proved theorem that yields certificate-dependent
`AnchoredFiniteSpaceAdelicization` A1--A4, and no proved theorem that yields
the direct Common--Roy lower bound that would replace it.

The closest results divide into three non-composable outputs:

1. Philippon, Brownawell--Masser, and Wuestholz control exact multiplicity or
   force an algebraic subgroup after exact vanishing;
2. Nesterenko, Philippon, and Laurent--Roy criteria consume nonzero small
   values satisfying degree-height inequalities, but do not manufacture the
   required lower bound;
3. Chen--Moriwaki and Roy supply genuine adelic frameworks, but respectively
   lose the prescribed complex point in a continuous measure or assume a
   fixed algebraic node set in a number field.

Khovanskii, Pfaffian, and o-minimal results add local isolation, finiteness,
or geometric separation from a zero set.  They do not turn the integer height
of a Common--Roy endpoint into a lower bound at the certified complex point.

This is a negative supplier audit, not a proof of impossibility.  The
certificate-dependent OM-3 bridge remains open, and Schanuel's conjecture is
not proved here.

## 1. Exact target under audit

Fix a Q-linearly independent essential tuple

```text
y in ecl(emptyset)^ell
```

and one finite nonsingular Khovanskii certificate `K` with `Cert(K,y)`.  For
each sufficiently large Common--Roy scale `N`, the endpoint construction must
predeclare a finite-dimensional space `V_N`, its integral lattice and model
height `H_N`, and then prove that its actual endpoint `Delta_N in V_N` is
nonzero.

The adelic target is A1--A4 from
`OM3-ECL-KHOVANSKII-ANCHORED-ADELICIZATION-INTERFACE.md`.  Its irreducible
quantitative content is

```text
-log|sigma_y(Delta_N)| <= C_K N^(u-epsilon_K),             (1.1)
```

where `epsilon_K>0`, while the analytic construction supplies an upper bound
of order `exp(-c N^u)`.  The adelic structure and all comparison constants
must be fixed over the whole predeclared `V_N` before `Delta_N` is selected or
evaluated.

A direct theorem proving (1.1) for every separately proved nonzero Common--Roy
endpoint would be a sufficient replacement for A1--A4.  It must still be a
height-sensitive arithmetic theorem at the designated embedding; qualitative
nonvanishing is not enough.

## 2. What the fixed Khovanskii certificate supplies

After flattening, `K` is a fixed finite system of polynomial equations in
additive coordinates `x` and multiplicative coordinates `z`, together with

```text
z_i=exp(x_i),
det D_K(y) != 0.
```

It supplies finite presentation, an isolated analytic zero, a local inverse
constant, and a finite list of coefficient, depth, and Jacobian parameters on
which `C_K` may depend.  It does not supply:

- algebraicity of `y` or `exp(y)`;
- a number field containing the Roy nodes;
- preservation of the exponential equations under other field embeddings;
- a product formula having the chosen complex evaluation as a positive atom;
- an arithmetic lower bound for an unrelated nonzero `Delta_N(y,exp(y))`.

The last distinction is essential.  The Jacobian separates nearby solutions
of `K` from each other.  It does not separate `y` from the moving zero set of
every integer polynomial in `V_N`.

## 3. Supplier matrix

| supplier | proved output | uses `K` | A1--A3 | A4 or (1.1) | verdict |
|---|---|---:|---:|---:|---|
| Philippon zero lemma | subgroup alternative after exact high-order vanishing | only as extra equations | no | no | exact multiplicity only |
| Brownawell--Masser | upper bound for exact orders along a polynomial differential system | local trajectory only | no | no | no arithmetic height |
| Wuestholz multiplicity/AST | subgroup rigidity for algebraic groups and algebraic endpoints | no generic fit | no | special logarithmic forms only | endpoint hypotheses fail |
| Brownawell--Kubota | functional Ax-type algebraic independence | no constant-point rank | no | no | functional theorem |
| Nesterenko criteria | algebraic independence from constructed two-sided small-value data | no generic construction | no | assumed or special-system output | downstream consumer |
| Philippon/Laurent--Roy criteria | contradiction from small ideals/derivatives under degree-height conditions | can encode a fixed relation stratum | no | cost is supercritical | parameter mismatch |
| Khovanskii/Pfaffian/o-minimal | isolation, zero counts, definable stratification, local growth | yes, locally | no | no height-sensitive value bound | geometric only |
| effective Lindemann--Weierstrass | separation from algebraic approximants | yes | no | double-exponential loss | too weak |
| Chen--Moriwaki | proper adelic curve and integrated model height | only through a model | prescribed point has mass zero | no | A1 absent |
| Roy 2020 adelic Hermite theory | one determinant and one adelic convex body for fixed algebraic nodes | no generic fit | yes in its own scope | polynomial minima in its own scope | nodes/field do not match |

No row supplies both a positive-mass designated embedding and a non-circular
height comparison with a strict Common--Roy exponent margin.

## 4. Exact-zero and multiplicity theorems

### 4.1 Philippon and Wuestholz

Philippon's commutative-group zero lemma starts from exact high-order
vanishing of a polynomial along an analytic subgroup at a finite sumset.  It
then produces a connected algebraic subgroup and a Hilbert--Samuel inequality.
Wuestholz's multiplicity theorem likewise converts excessive exact
multiplicity on a group variety into an algebraic subgroup obstruction.

These theorems can help prove `Delta_N != 0`: once an endpoint determinant or
intersection class is specified, they may exclude an exact-zero alternative.
They cannot prove (1.1).  Replacing the hypothesis "equals zero" by "has
absolute value at most `exp(-N^u)`" requires precisely the missing arithmetic
separation at `sigma_y`.

The analytic subgroup theorem has a stronger arithmetic conclusion only when
the ambient commutative algebraic group and its exponential endpoint are
defined over `Qbar`.  A general certified pair `(y,exp(y))` is not an
algebraic point.  The fact that it satisfies finite exponential-polynomial
equations does not change this hypothesis.

### 4.2 Brownawell--Masser and Brownawell--Kubota

Brownawell--Masser bound sums of exact orders of ideals along solutions of
polynomial differential systems.  The trajectory `(z,exp z)` fits the
analytic differential-system side, so the theorem is a legitimate
multiplicity module.  Its ideals are over `C`, however, and its conclusion has
no coefficient height, finite-place divisibility, or lower bound for a
nonzero complex value.

Brownawell--Kubota prove function-field algebraic independence statements for
exponentials and Weierstrass functions by extending Ax's differential method.
At the fixed numerical point `y`, all derivations of the coordinates viewed
as constants vanish, so the functional rank term cannot yield (1.1).  Their
theorem is not a Brownawell--Kubota numerical separation estimate.

Primary sources:

- P. Philippon, [*Lemmes de zeros dans les groupes algebriques commutatifs*](https://www.numdam.org/item/10.24033/bsmf.2060.pdf), Theorem 2.1.
- G. Wuestholz, [*Multiplicity estimates on group varieties*](https://annals.math.princeton.edu/1989/129-3/p02).
- G. Wuestholz, [*Algebraische Punkte auf analytischen Untergruppen algebraischer Gruppen*](https://annals.math.princeton.edu/1989/129-3/p03).
- W. D. Brownawell, [*On the orders of zero of certain functions*](https://www.numdam.org/article/MSMF_1980_2_2__5_0.pdf), reporting the Brownawell--Masser theorem.
- W. D. Brownawell and K. K. Kubota, [*The algebraic independence of Weierstrass functions and some related numbers*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/33/2/101547/the-algebraic-independence-of-weierstrass-functions-and-some-related-numbers).

## 5. Algebraic-independence criteria are consumers

Nesterenko-type criteria require sequences of integer polynomials with
controlled degree and height, verified nonzero values, and quantitative
smallness/lower-control hypotheses.  His modular theorem obtains these inputs
from the Ramanujan differential system, arithmetic q-expansions, and a special
multiplicity property.  A finite Khovanskii certificate gives no analogous
global arithmetic differential system.

Philippon's algebraic-independence criterion and the Laurent--Roy curve
criterion can consume a locally zero-dimensional ideal or a derivative
family.  They retain an arithmetic intersection cost.  In the standard Roy
test

```text
(t0,t1,s0,s1,u) = (1.2,0.5,1.25,0.7,1.3),
h = max(1,t0,2*t1) = 1.2,
```

the basic degree-height cost has exponent

```text
h+t0 = 2.4 > u = 1.3.                                  (5.1)
```

Thus it cannot provide the strict sub-`N^u` loss in (1.1).  Adding many
generators changes the maximum small value in the criterion, not the
degree-times-height intersection exponent.

Primary sources:

- Yu. V. Nesterenko, [*On a measure of the algebraic independence of the values of certain functions*](https://www.mathnet.ru/eng/sm2175).
- P. Philippon, [*Criteres pour l'independance algebrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0/), Theorem 2.11.
- M. Laurent and D. Roy, [*Sur l'approximation algebrique en degre de transcendance un*](https://archive.numdam.org/item/10.5802/aif.1668.pdf).

## 6. Khovanskii, Pfaffian, and o-minimal separation

Fewnomial and Pfaffian theorems bound the number or topology of real zero
sets in terms of format.  Pila--Wilkie bounds rational points outside the
positive-dimensional semialgebraic part of a definable set.  Neither theorem
assigns arithmetic weights to a specified complex embedding.

The September 2026 theorem of Vorobjov is closer analytically.  For a
semi-Pfaffian set `X`, a Pfaffian function `g`, and a compact effectively
nonsingular zero manifold `A`, it proves locally

```text
g(x) >= 1/e_r(dist(x,A)^(-M))                              (6.1)
```

with an iterated exponential `e_r`.  Even granting a local real Pfaffian
chart for the complex Khovanskii system, (6.1) does not yield (1.1):

1. it measures distance to the zero set of the same moving function `g`;
2. it gives no lower bound on that distance from integer degree/height data;
3. its iterated-exponential scale is weaker than the required single
   exponential `exp(-C_K N^(u-epsilon_K))`.

Effective Lindemann--Weierstrass can instead compare the certified zero with
an algebraic approximant.  The available general estimate has the schematic
form

```text
distance >= exp(-exp(C_K D^c(h+log D))).                   (6.2)
```

For polynomially growing `D` and `h`, (6.2) remains double exponential and
cannot contradict Roy's single-exponential smallness.  Neither (6.1) nor
(6.2) controls the moving zero set of every `Delta_N`.

Primary sources:

- A. Gabrielov and N. Vorobjov, [*Complexity of stratifications of semi-Pfaffian sets*](https://www.math.purdue.edu/~gabriea/GabVor1.pdf).
- J. Pila and A. Wilkie, [*The rational points of a definable set*](https://doi.org/10.1215/S0012-7094-06-13336-7).
- N. Vorobjov, [*An exponential Lojasiewicz inequality for semi-Pfaffian sets*](https://arxiv.org/abs/2609.20361), Theorem 3.1.
- A. Sert, [*Une version effective du theoreme de Lindemann--Weierstrass par les determinants d'interpolation*](https://doi.org/10.1006/jnth.1998.2356), Theorem 3.
- C.-C. Huang, [*Explicit Bounds for Linear Forms in the Exponentials of Algebraic Numbers*](https://arxiv.org/abs/2112.05004), Theorem 5.1 and its account of Sert's effective theorem.

## 7. Adelic suppliers

### 7.1 Chen--Moriwaki

For a finitely generated field, the standard archimedean part is a continuous
measure on the complex points of an arithmetic model.  The prescribed
embedding `sigma_y` has measure zero.  The product formula therefore cannot
recover the single value `|sigma_y(Delta_N)|`.

Adding an atom of mass `w>0` would formally give

```text
w(-log|sigma_y(f)|) <= h_S(1:f),
```

but constructing compensating nonnegative weights and comparing `h_S` with
the independent model height is exactly A1--A3.  Properness alone does not
supply this comparison.

### 7.2 Roy's adelic Hermite theorem

Roy constructs one adelic convex body and one exact nonzero determinant for a
fixed finite list of distinct algebraic nodes in a fixed number field.  This
is the strongest architectural precedent for A1--A4: the same columns and
determinant are used at every place before adelic Minkowski is invoked.

It is not instantiable here.  The Common--Roy nodes

```text
sum_j m_j y_j
```

are generally transcendental, their number grows with `N`, and no number
field contains them.  Roy's constants may depend on the whole fixed node
list, so substituting a growing list does not preserve the polynomial bounds.
The Khovanskii certificate neither algebraizes these nodes nor controls all
their pairwise differences at every place.

Primary sources:

- H. Chen and A. Moriwaki, [*Arakelov Geometry over Adelic Curves*](https://webusers.imj-prg.fr/~huayi.chen/Recherche/adelic_curve.pdf), Chapter 3, especially the `Q(T)` example.
- D. Roy, [*Simultaneous approximation to values of the exponential function over the adeles*](https://arxiv.org/abs/1905.01678), Theorems 2.2--2.3.

## 8. The exact unsupplied replacement

The literature audit narrows the missing theorem to the following direct
version.

### `CertifiedCommonRoySeparation`

For every fixed certified pair `(y,K)`, every predeclared Common--Roy family
`(V_N,Lambda_N,H_N)`, and every sufficiently large `N`, if the endpoint
construction proves `Delta_N in V_N` nonzero without using its numerical
value, then

```text
-log|sigma_y(Delta_N)| <= C_K N^(u-epsilon_K),
epsilon_K>0,                                               (8.1)
```

where the exponent margin is uniform in `N` and all lower-order dependence
is fixed before selecting `Delta_N`.

This theorem would replace A1--A4, but no audited source proves it.  It must
combine two outputs that the literature keeps separate:

```text
exact multiplicity/nonvanishing at the certified exponential graph
  + arithmetic separation at one prescribed complex embedding.
```

The two-logarithm certificate

```text
exp(X)-2=0,  exp(Y)-3=0
```

is a mandatory pressure test.  A uniform theorem strong enough for the
corrected Common--Roy consumer would reach the still-open algebraic
independence problem for `log(2),log(3)`.  Consequently it cannot be imported
silently from a qualitative zero estimate or from ordinary Arakelov
bookkeeping.

## 9. Final gate status

```text
EXACT_NONVANISHING_MODULES_FOUND            = YES
GENERIC_CERTIFIED_ARCHIMEDEAN_SEPARATION     = NO
CERTIFICATE_DEPENDENT_AFSA_A1_A4             = NOT_SUPPLIED
DIRECT_REPLACEMENT_BOUND_8_1                 = NOT_SUPPLIED
CLOSEST_ADELIC_ARCHITECTURE                  = ROY_2020_FIXED_ALGEBRAIC_NODES
CLOSEST_LOCAL_ANALYTIC_BOUND                 = VOROBJOV_2026_ITERATED_EXPONENTIAL
RESTRICTED_OM3                               = OPEN
SCHANUEL                                     = NOT_CLAIMED
```
