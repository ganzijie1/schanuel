# Q1 Gamma geometric-realization audit

Date: 2026-11-27

## 1. Verdict

The two free top-colour classes of the primitive `q=1` Gamma cone do **not**
naturally form the two steps of the de Rham, crystalline or prismatic
realization of `G_m`, `P^1`, or the Kummer 1-motive `M(2)=[Z -> G_m]`.

Their declared labels are

```text
e_(2,0,0), e_(2,1,0).
```

Both lie in chain degree zero, production degree two, ordinary-jet degree
zero, relation degree zero and the constant face.  Only the evaluation
colour differs.  Thus every grading induced from the existing chain,
conormal/lci, Hasse-jet or face data gives them the same grade.

The proposed geometric pairs have distinct natural grades:

```text
G_m:       H_dR^0, H_dR^1,                 degrees 0,1;
P^1:       H_dR^0, H_dR^2,                 degrees 0,2;
M(2):      Gr_0^W, Gr_(-2)^W,               weights 0,-2;
prismatic: Nygaard weights 0,1 (candidate two-weight packet).
```

Consequently every degree/filtration-preserving comparison from the Gamma
top quotient has rank at most one.  A rank-two comparison exists only after
one declares colour `j` to be a cohomological, Hodge or Nygaard grade.  That
is new structure, not an identification induced by the Gamma differential.

```text
GAMMA_TOP_CHAIN_DEGREES: (0,0)
GAMMA_TOP_NATURAL_WEIGHT_GRADES: (w,w)
GM_DE_RHAM_DEGREES: (0,1)
P1_DE_RHAM_DEGREES: (0,2)
KUMMER_1MOTIVE_WEIGHTS: (0,-2)
PRISMATIC_NYGAARD_GRADES: (0,1)
STRICT_GRADED_COMPARISON_MAX_RANK: 1
LINEAR_LCI_COLOUR_SPLITTING: IMPOSSIBLE_WITHOUT_NEW_GRADING
CONTRACTIBLE_CELL_REPAIR: IMPOSSIBLE
ABSTRACT_RANK_TWO_IDENTIFICATION: POSSIBLE_NOT_NATURAL
GAMMA_KUMMER_M2_REALIZATION: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. The Gamma side

The Gamma boundary is

```text
d^Gamma:Z^13 -> Z^15,
SNF(d^Gamma)=1^13,
coker(d^Gamma)=Z e_(2,0,0) direct-sum Z e_(2,1,0).     (2.1)
```

The two displayed rows are literal zero rows.  In the natural endpoint
grading their metadata are

| class | chain | production | jet | relation | face | colour |
|---|---:|---:|---:|---:|---:|---:|
| `e_(2,0,0)` | 0 | 2 | 0 | 0 | 0 | 0 |
| `e_(2,1,0)` | 0 | 2 | 0 | 0 | 0 | 1 |

The colour is an evaluation/Toeplitz label: the production formula contains
`2^(mj)` and powers of `j`.  It is not a chain degree, conormal degree,
differential-form degree or exterior degree.  On the two free rows even this
coefficient information disappears, because both boundary rows are zero.

In particular, the split form (2.1) remembers neither a differential form
`dlog x`, a fundamental class of `P^1`, nor a Kummer extension/Hodge line.
It remembers two based copies of `Z` in one homological degree.

## 3. `G_m` and `P^1`

Over a characteristic-zero field,

```text
H_dR^0(G_m)=k[1],       H_dR^1(G_m)=k[dlog x],
H_dR^0(P^1)=k[1],       H_dR^2(P^1)=k[fundamental class]. (3.1)
```

For `G_m`, (3.1) follows directly from the complex
`k[x,x^(-1)] -> k[x,x^(-1)]dx`: constants survive in degree zero and
`dx/x` generates degree one.  For `P^1`, the second class is the total-degree
two class `H^1(P^1,Omega^1)`.

A degree-zero chain map sends both Gamma `H_0` classes to target degree zero.
That target has rank one in either (3.1), so its rank is at most one.  A
degree-preserving quasi-isomorphism is impossible because the homology-degree
profiles are

```text
Gamma: {0:2},       G_m:{0:1,1:1},       P^1:{0:1,2:1}. (3.2)
```

Adding contractible mapping-cone pairs cannot alter (3.2).  Moving one Gamma
colour to degree one or two requires a genuine suspension/regrading, which
changes the derived object rather than realizing the existing cone.

The same obstruction applies to crystalline and prismatic cohomology of
these smooth examples: their unit and logarithmic/fundamental classes remain
in different cohomological degrees.  Prismatic comparison does not collapse
those degrees.

## 4. Kummer `M(2)`

For a toric 1-motive

```text
M(2)=[Z -> G_m],       1 |-> 2,                        (4.1)
```

Deligne's Hodge realization is a rank-two mixed Hodge structure with a
weight-zero lattice quotient and a weight-minus-two torus part.  In the
homological convention its types are `(0,0)` and `(-1,-1)`; dual
cohomological conventions reverse the signs but retain two distinct weights.
The Hodge filtration contains an extension line whose period comparison
depends on the Kummer logarithm class `log(2)` modulo `2*pi*i Z`.

The Gamma top quotient has no declared two-step weight filtration.  Giving
both basis vectors their existing common grade, any strict filtered map to
weights `0,-2` has rank at most one.  One may impose

```text
W_(-2)=Z e_(2,1,0),       W_0=H_0(C^Gamma),            (4.2)
```

and then identify the associated graded lattices abstractly.  But (4.2) is
an added colour-dependent filtration.  It still does not provide the Hodge
extension line, the comparison period `log(2)`, a branch, or a map from the
active production labels carrying `2^(mj)` to the Kummer extension.

This is why equality of rank and even equality of a two-step Smith profile
is insufficient.  A natural `M(2)` realization would have to emit all of

```text
weight filtration (4.2),
Hodge/de Rham filtration and Kummer extension class,
Betti--de Rham period comparison containing log(2),
integral map from the full Gamma chain, not only its cokernel,
compatibility with the grade-to-top double arrow and Roy return.
```

None is currently declared.

## 5. Nygaard and prismatic grades

For a bounded prism, the Nygaard condition has the form

```text
N^i Delta^(1)={x:phi(x) in I^i Delta}.
```

In a crystalline prism `I=(p)`, weight-zero and weight-one lines can give a
raw Frobenius diagonal `(unit,p*unit)`.  This is the genuine arithmetic
source of the formal Smith pair `(1,p)` discussed in the separate Nygaard
audit.

It does not realize the Gamma colours.  The Gamma quotient starts with one
filtration grade of multiplicity two, while the candidate prism starts with
two Nygaard grades of multiplicity one.  A strict filtered comparison has
rank at most one.  Declaring colour one to have Nygaard weight one makes the
matrix types match, but that declaration is exactly the missing geometric
comparison, not a consequence of prismatic theory.

Moreover, prismatic cohomology is attached to a specified p-adic formal
scheme or derived ring and carries semilinear Frobenius.  The Gamma cone is
a finite free integral mapping cone with no declared geometric object,
Frobenius lift, prism ideal or semilinear action.

## 6. Linear lci no-go

The same argument gives an all-linear-lci statement.  In a linear lci
realization, Hodge/conormal grades are functions of

```text
(chain degree, relation/conormal degree, exterior degree,
 ordinary-jet degree, face degree).                    (6.1)
```

They do not distinguish duplicate evaluation colours.  The two top Gamma
labels have identical values in (6.1).  Therefore they lie in the same
associated-graded piece under every such realization.

**Strict no-go.**  No strict filtered rank-two comparison can identify this
same-grade rank-two piece with a target having two distinct rank-one Hodge,
weight or Nygaard grades.  On each grade, rank is bounded by the minimum of
the source and target multiplicities, hence the total comparison rank is at
most one.

The only escape is to allow the filtration degree to depend on colour.  Such
a rule is not induced by the lci cotangent/conormal complex; it is an extra
grading field.  After adding it, one must still construct the geometric
object, period/Frobenius comparison and same-object return.

## 7. Sources and status

The grading conventions used above agree with:

- Deligne, *Theorie de Hodge III*, Section 10, for 1-motives and mixed Hodge
  types: https://www.numdam.org/item/PMIHES_1974__44__5_0/
- Bhatt--Scholze, *Prisms and Prismatic Cohomology*, especially the Nygaard
  filtration and refined Frobenius: https://arxiv.org/abs/1905.08229
- the Stacks Project, *de Rham Cohomology*, for the algebraic de Rham
  complex: https://stacks.math.columbia.edu/download/derham.pdf

These theories establish the target gradings.  They do not furnish a
comparison from the Gamma cone.

## 8. Reproduction

Run:

```text
python computations/check_t4_q1_gamma_geometric_realization_nogo.py
```

The checker reconstructs the `15 x 13` Gamma boundary and performs only
constant-size graded-rank calculations.  The excluded Masullo manuscript is
not used, cited, or mined.
