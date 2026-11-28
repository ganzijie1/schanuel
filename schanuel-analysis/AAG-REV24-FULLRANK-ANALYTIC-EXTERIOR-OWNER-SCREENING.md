# AAG revision 24: full-rank analytic exterior-owner screening

Date: 2026-11-28

Source: current Feishu document
[`算术代数几何前沿理论工具名录`](https://my.feishu.cn/docx/XIyxd9hcPoYqpBxPBfYcEELdnIg),
document id `XIyxd9hcPoYqpBxPBfYcEELdnIg`, API revision `24`.

## 0. Target and verdict

The current missing object is not an unspecified height inequality.  For
`n=2r`, it is one based full-rank map

```text
C_(N,p): U_Roy,Z -> L_grade,Z,       rank C_(N,p)=n,             (0.1)
```

with two properties on the same top exterior section:

```text
v_p(det C_(N,p)) >= sum_j(T-h_j),                         (0.2)
-log ||Lambda^n C_(N,p)(s_Roy)||_infinity
  >= selected-prime gain + lower-order error.             (0.3)
```

The rows in (0.2) must be the rows whose complex values are Roy-small in
(0.3).  A finite Smith polygon from one map and a complex norm from another
does not suffice.  Nor does `n` formal copies of one scalar analytic value:
their rows are dependent and their top exterior is zero.

Against this contract, the optimized catalogue gives the following strict
classification.

| family | immediately usable now | can supply (0.1)--(0.3) after explicit extra hypotheses | present status |
|---|---|---|---|
| Arakelov/Hermitian slopes | yes, as determinant-line bookkeeping after `C_(N,p)` exists | yes, as consumer of a same-object normed map | does not construct `C_(N,p)` or Roy-small rows |
| solid/condensed tensor products | yes, for exact transport/completion | only with a separately supplied comparison morphism and metric | infrastructure, no quantitative owner |
| derived/prismatic filtrations | finite side only, conditional on a literal realization | potentially (0.2), not (0.3), with a polarized global realization | conditional route |
| Chabauty/Coleman | no | only after constructing a curve/motive, Selmer localization and complex comparison realizing the literal packet | remote conditional route |
| Ax--Schanuel/unlikely intersections | qualitative rank/special-locus test only | not a quantitative supplier without a new effective arithmetic theorem | analogy/obstruction classifier |

Therefore no newly listed theorem closes the full-rank analytic exterior
owner.  The only immediately deployable package is an Arakelov determinant
line **after** the missing matrix and its analytic estimate have been built.
Prismatic/Nygaard theory is the strongest conditional finite-place route,
but it cannot supply the complex Roy-small top exterior.

```text
SAME FULL-RANK SELECTED-PRIME MAP FROM REV24:          NOT SUPPLIED
ARAK/HERMITIAN DETERMINANT CONSUMER:                  IMMEDIATELY USABLE
ARAK/HERMITIAN ANALYTIC ROW PRODUCER:                 FALSE
PRISMATIC/NYGAARD FINITE EXTERIOR OWNER:              CONDITIONAL
SOLID/CONDENSED QUANTITATIVE TRANSVERSALITY:          FALSE
CHABAUTY/COLEMAN LITERAL ROY REALIZATION:             NOT CONSTRUCTED
AX--SCHANUEL EFFECTIVE EXTERIOR SMALLNESS:            NOT SUPPLIED
SCHANUEL PROVED:                                      FALSE
```

## 1. Exact admissibility test

A catalogue tool is a direct supplier only if it produces all of the
following under one object key `(N,p,r,relation)`:

```text
FR1  a primitive rank-n Roy lattice containing n independently Roy-small
     sections, not repetitions of one section;
FR2  a based integral map C_(N,p) with the literal selected (p,h) labels;
FR3  nonzero Lambda^n C and exact local determinant/Fitting ownership;
FR4  an Archimedean realization in which the same Lambda^n C is bounded by
     the Roy analytic estimates;
FR5  comparison with the repeated actual-T2 metric q_* U_p^t U_p;
FR6  a one-time clearing/saturation/metric ledger below the gain;
FR7  no passage through the existing rank-one scalar evaluation before
     taking Lambda^n.
```

Statements about average degree, perfectness of a complex, exact completion,
p-adic analytic vanishing, or characteristic-zero algebraic independence do
not imply this record without an explicit map proving `FR1`--`FR7`.

## 2. Arakelov and Hermitian slope theory

### Immediately usable part

Once (0.1) exists, Hermitian vector bundles and adelic determinant lines are
exactly the right consumer.  Exteriorizing gives a morphism of adelic lines

```text
det C_(N,p): det U_Roy -> det L_grade.                (2.1)
```

Its finite norm records the determinantal divisor and its infinite norm is
the Gram determinant of the same section.  The Arakelov degree or slope
inequality then packages all places without a scalar fold.  This already
applies to the endpoint-local repeated-line map: `det U_p=1`, the intermediate
`q_*` metric cancels against the bottom return, and the product formula for
`delta_*^n` is exact.

### What it does not supply

A slope inequality consumes the ranks, degrees and operator norms of a
given nonzero morphism.  It does not manufacture `n` independently
Roy-small sections or prove that selected-prime conormal rows equal the
complex analytic rows.  Average or maximal-slope bounds also do not imply
the needed last exterior estimate unless the actual map and its determinant
metric are already identified.

Classification:

```text
global all-place bookkeeping:       DIRECT AND USEFUL;
construction of C_(N,p):            NOT SUPPLIED;
Roy-small Lambda^n analytic bound:   NOT SUPPLIED.
```

The correct next Arakelov statement is therefore conditional:

```text
AdelicExteriorOwner(C):
  the finite model norm of det C equals its literal Smith divisor;
  the infinite norm of det C equals the Roy/T2 pulled-back Gram;
  the arithmetic degree has no duplicated clearing or return factor.
```

It certifies ownership after `C` is constructed; it cannot replace `C`.

## 3. Solid and condensed tensor products

Solid tensor products, condensed modules and analytic rings are useful for
placing real, complex and p-adic topological modules in categories where
completion and derived tensor operations behave correctly.  On the present
finite free lattices they can faithfully transport

```text
C, det C, coker C, Fitt_0(coker C).                   (3.1)
```

This is immediate infrastructure.  It prevents accidental loss of topology
when later tensoring with analytic function spaces.

It gives no new inequality.  Exactness of solidification neither turns a
rank-one complex functional into a rank-`n` map nor relates an independently
chosen p-adic filtration to the actual positive real Gram.  A solid tensor
product of the existing rank-one Roy evaluation with `Z^n` remains a scalar
evaluation tensored with an identity; it does not prove that the `n` input
sections are independently Roy-small or have the selected finite labels.

Classification: useful categorical carrier, not a direct or conditional
quantitative theorem.  It should be used only after the comparison morphism
and metrics are supplied elsewhere.

## 4. Derived and prismatic filtrations

This family has the strongest plausible access to (0.2).  If the literal
selected-prime complex were realized by a finite free prismatic or BKF
complex, its determinant functor, Frobenius divisibility and Nygaard
filtration could encode the local Fitting ideal of the full rank map rather
than separate rowwise divisibilities.

The required hypothesis is substantial:

```text
LiteralSelectedPrimePrismaticRealization:
  a perfect prismatic/BKF complex K_(N,p);
  a fixed integral specialization equal, in the labelled bases, to C_(N,p);
  det K_(N,p) identified with the literal determinant line;
  Nygaard/Frobenius lengths equal the selected Smith exponents;
  a Betti/de Rham realization with polarization equal to the Roy/T2 Gram;
  comparison maps preserving the n Roy sections and their analytic values.
                                                               (4.1)
```

Without the last two clauses, prismatic comparison remains p-adic and does
not imply (0.3).  Without the first two, a rational or isogeny-level model can
erase exactly the integral depth being counted.  Derived de Rham, cotangent
complexes and derived intersections can describe the obstruction to rank or
transversality, but the length of that obstruction is not automatically
subcritical and its complex norm is not a Roy estimate.

Classification:

```text
(0.2) finite exterior depth:          PLAUSIBLE UNDER (4.1);
(0.3) complex Roy-small exterior:     STILL REQUIRES POLARIZED COMPARISON;
unconditional theorem for packet:     NONE.
```

This is worth pursuing only on the already emitted high-precision matrix,
not on an abstract complex with matching ranks.

## 5. Chabauty and Coleman routes

Chabauty--Coleman produces p-adic analytic functions vanishing on rational
points when a curve, its Jacobian and a rank inequality are present.
Nonabelian Chabauty replaces the Jacobian by Selmer varieties and iterated
Coleman integrals.  These methods can create full-rank localization
differentials in their native geometric setting.

The current packet has none of the required geometric ownership:

* no curve or unipotent fundamental group whose localization differential is
  the literal selected-prime Roy map;
* no Selmer condition whose integral tangent lattice is the Roy lattice;
* no theorem identifying Coleman p-adic functions with the complex
  Waldschmidt--Roy small functions;
* no bound transporting a p-adic Jacobian determinant to the repeated-T2
  positive real Gram.

Even after a curve realization, standard Chabauty dimension inequalities
prove cutting or finiteness, not the quantitative Archimedean bound (0.3).
Quadratic heights could become an adelic owner only after a same-section
complex/p-adic height comparison is proved.

Classification: a remote conditional geometric invention route, not an
available theorem and not a priority before a literal motive/curve owner is
found.

## 6. Ax--Schanuel and unlikely intersections

Ax--Schanuel theorems are strong qualitative suppliers for the statement
that excessive functional algebraic dependence forces a special subvariety.
Applied to a parameterized exponential-jet family, they may help prove that
a generic analytic Jacobian is not identically zero or classify the locus
where rank drops.

That conclusion is different from the required one:

```text
det C not identically zero            qualitative/generic;
0<|det C(point)|<<p^(-sum(T-h_j))     quantitative/pointwise. (6.1)
```

Ax--Schanuel does not give an effective lower bound for distance from the
special locus, an integral primitive minor, a selected-prime valuation, or
an upper bound for the Roy-small top exterior at the fixed logarithm point.
Pila--Zannier counting and unlikely-intersection theorems likewise require
height/Galois-orbit inputs and target exceptional algebraic loci; they do not
construct the matrix in (0.1).

Classification: useful as a rank-obstruction classifier after a family is
constructed; pure analogy for the present quantitative owner.  It must not
be cited as closing `FR2`, `FR4` or `FR6`.

## 7. Strict routing decision

The five families should be used in this order:

```text
1. construct SelectedPrimeAnalyticExteriorAttachment by explicit
   high-precision Roy/T4 algebra and prove n independent analytic rows;
2. immediately package its determinant in an Arakelov/Hermitian line;
3. seek a literal prismatic/BKF realization only to compute the same finite
   determinant more canonically, never as a replacement for the real norm;
4. use solid/condensed tensor products when completed analytic function
   spaces actually enter the construction;
5. invoke Ax--Schanuel for generic nondegeneracy, or Chabauty/Coleman for a
   localization model, only after an explicit family or motive has been built.
```

The optimized catalogue improves the language for stages 2--5.  It does not
change stage 1: the decisive new theorem must still identify `n` independent
Roy-small complex functionals with the same selected-prime integral rows
before taking the top exterior power.
