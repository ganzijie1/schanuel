# Schanuel external theorem supplier audit

Date: 2026-11-26

## 1. Question and verdict

This audit asks whether a proved external theorem can directly supply any of
the three currently missing interfaces:

```text
S1  same-object finite owner
    = one actual saturated integral endpoint, one primitive consumer, and one
      owner for relation denominators, saturation index and endpoint torsion;

S2  evaluated actual endpoint
    = the all-window endpoint and based maps S_N,T_N, preserving evaluation
      and the constant, with G_actual=S_N^T G_T2 S_N and subcritical height;

S3  product-formula Gate I
    = the finite divisor and the Archimedean small value attached to the same
      nonzero rank-one algebraic quantity, with a strictly negative net exponent.
```

The result of the search is negative but informative:

```text
proved theorem directly closes S1                         NO;
proved theorem directly closes S2                         NO;
proved theorem directly closes S3                         NO;
proved theorem closes all three and hence Gate I          NO;
candidate requiring Schanuel/equivalent period conjecture CIRCULAR;
useful transferable mechanisms                            YES, listed below.
```

The strongest non-circular suppliers split into incompatible scopes.  Ax and
Hodge Ax--Schanuel are functional/family theorems.  Pila--Wilkie counts
algebraic points after definability has been supplied.  Huber--Wuestholz
controls **linear** relations among algebraically defined 1-periods.  The 2026
affine-line theorems control linear and polynomial relations only for compact
exponential periods with algebraic polynomial phases and algebraic boundary
data.  The tensor Euclidean theorem prices abstract tensor networks but has no
integral lattice, placewise valuation, saturation, or arithmetic product
formula.  None emits the missing `P_N,C_N,R_N,S_N,T_N` family.

## 2. Supplier matrix

| Candidate | Exact proved scope | S1 | S2 | S3 | Verdict |
|---|---|---:|---:|---:|---|
| Ax, 1971 | differential-field exponential graph; transcendence-degree bound modulo constants | no | no | no | functional analogue only |
| Pila--Wilkie, 2006 | `O(H^epsilon)` rational points on the transcendental part of a definable set/family | no | no | no | needs a separate lower-count and algebraic-part classification |
| Ax--Schanuel for (mixed) Hodge variations | atypical-intersection bound for an admissible graded-polarized integral variation over a quasi-projective base | no | no | no | period-map family theorem, not an arithmetic endpoint theorem |
| Wuestholz analytic subgroup theorem | algebraic points on analytic subgroups of commutative algebraic groups over number fields | no | no | no | algebraic-point scope; useful rigidity only |
| Huber--Wuestholz 1-period theorem | all `Qbar`-linear relations among periods of 1-motives/curves | partial formal-relation model | no | no | linear period theorem, not algebraic independence |
| Grothendieck--Andre period conjecture for toric 1-motives | predicted period-torsor dimension | would | would not by itself give quantitative height | would imply target | circular: equivalent to Schanuel in this scope |
| Fresan--Jossen exponential-period conjecture | full faithfulness plus normality; numerical `trdeg=dim G` form | would give relation control if proved | no quantitative based bridge | potentially | still explicitly a conjecture |
| 2026 compact affine-line exponential-period theorems | linear/polynomial relation injectivity for algebraic polynomial phases, amplitudes and algebraic boundary data | formal relation lifting only | no | no | arbitrary Schanuel tuples are outside the hypotheses |
| Six exponentials theorem | among a `2 x 3` or `3 x 2` exponential array, at least one value is transcendental | no | no | no | existential; cannot select the Gate-I consumer |
| Baker / analytic subgroup consequences | linear independence of logarithms of algebraic numbers under the stated algebraic hypotheses | no | no | no | strong special-case endpoint, not arbitrary complex tuples |
| determinant functors / Arakelov slope identities | determinant-line and covolume identities once exact maps and metrics exist | accounting only | no construction | no | transferable bookkeeping, not a supplier |
| Bombieri--Vaaler Siegel lemma | a small nonzero integral kernel vector with a determinant/covolume bound for a specified matrix | may construct a vector after the matrix exists | no | no | cannot identify the T2 and T4 matrices or preserve evaluation |
| ordinary product formula | `prod_v |a|_v^{n_v}=1` for one nonzero algebraic `a` | no | no | formal last step only | cannot prove that all local terms are the same `a` |
| OpenAI tensor Euclidean geometry | spectral prices under local maps, direct sums and tensor products; shared-label price is mean width | label-cost model only | no | no | useful architecture, wrong arithmetic type |

Here “partial” never changes a gate status.  It means only that a theorem
supplies a proof pattern that can be instantiated after the missing object has
been constructed internally.

## 3. Ax--Schanuel and o-minimality

### 3.1 Ax's theorem is differential, not a theorem about constant tuples

Ax proves Schanuel-type transcendence inequalities for exponentiation in a
differential-algebraic setting.  The derivations and the rank of the derivative
matrix are essential inputs.  If an arbitrary complex Schanuel tuple is placed
in a differential field as constants, every derivative is zero and the
functional rank term that drives the theorem disappears.  There is no valid
specialization

```text
differential Ax--Schanuel -> numerical Schanuel for arbitrary constants.
```

It can nevertheless guide the internal complex: keep the infinitesimal/jet
rank visible instead of replacing it by a dimension count.  That is a design
principle for the actual endpoint, not a construction of it.

Primary source: J. Ax, [*On Schanuel's conjectures*](https://annals.math.princeton.edu/1971/93-2/p03),
Annals of Mathematics 93 (1971), 252--268.

### 3.2 Pila--Wilkie supplies an upper count after two missing inputs

For a definable set, Pila--Wilkie gives a sub-polynomial upper bound for
rational points of bounded height outside its positive-dimensional
semialgebraic part.  Applying it requires at least:

1. one uniformly definable family containing the relevant evaluated objects;
2. an independent lower bound producing sufficiently many rational/algebraic
   points of controlled height;
3. classification of the resulting algebraic part and a contradiction with
   the chosen relation prime.

The current problem is earlier: the actual evaluated endpoint and its common
metric have not yet been assembled.  Point counting cannot identify two
different lattices, construct the maps `S_N,T_N`, or assign a Smith factor to a
unique finite owner.

Primary source: J. Pila and A. Wilkie,
[*The rational points of a definable set*](https://doi.org/10.1215/S0012-7094-06-13336-7),
Duke Math. J. 133 (2006), 591--616.

### 3.3 Hodge Ax--Schanuel has the same family/constant boundary

The proved mixed-Hodge theorem assumes an admissible, graded-polarized,
integral variation of mixed Hodge structures over a smooth complex
quasi-projective variety and controls atypical intersections of its period-map
graph.  The current endpoint is not presented as such a variation, and its
missing statement is quantitative and integral: an all-window based
controlled isogeny, an evaluation row, and a pullback Gram identity.  Even a
future Hodge realization would still need these comparison maps before the
Ax--Schanuel inequality could be applied.

Primary source: Z. Gao and B. Klingler,
[*The Ax--Schanuel conjecture for variations of mixed Hodge structures*](https://link.springer.com/article/10.1007/s00208-023-02614-w),
Math. Ann. 388 (2024), 3847--3895.  The pure predecessor is B. Bakker and
J. Tsimerman, *The Ax--Schanuel conjecture for variations of Hodge structures*,
Invent. Math. 217 (2019), 77--94.

## 4. Period torsors: three statements that must be separated

### 4.1 The proved 1-motive result is a linear-relation theorem

Huber--Wuestholz prove the period conjecture for 1-motives in the Kontsevich
linear sense: the evaluation map on formal 1-periods is injective, so all
`Qbar`-linear relations arise from the motivic/formal operations.  Their result
also gives dimension formulas for the **vector space** spanned by periods.

It does not assert that the comparison point is Zariski generic in a full
tensor period torsor, nor does it identify every polynomial relation among its
period coordinates.  This distinction is forced by the source itself:
1-motives are not closed under tensor products, so the relevant object is a
semi-torsor/coalgebra rather than the full tensor torsor used by a
Grothendieck--Andre transcendence-degree statement.

Moreover, a Deligne 1-motive over `Qbar` has algebraically defined group data.
For an arbitrary Schanuel tuple, `alpha_i=exp(y_i)` need not be algebraic, so it
does not enter this theorem as a `Qbar`-point of a torus.

Primary sources:

- A. Huber and G. Wuestholz,
  [*Transcendence and linear relations of 1-periods*](https://arxiv.org/abs/1805.10104),
  especially the statement that all `Qbar`-linear relations are classified;
- A. Huber,
  [*Galois theory of periods*](https://arxiv.org/abs/1811.06268), Section 7.3,
  which explicitly notes the absence of tensor closure and states the
  semi-torsor result.

Transferable part: use formal functoriality to classify evaluation-compatible
linear relations after an algebraic 1-motive realization exists.  It does not
supply `FINITE-OWNER`, the weighted Gram, or the arbitrary-complex
genericity.

### 4.2 The toric Grothendieck--Andre statement is circular here

For the toric 1-motive associated with logarithms and their exponential
points, the generalized Grothendieck--Andre period conjecture predicts the
transcendence degree of the period field from the dimension of the motivic
Galois group.  In this toric/no-abelian-part scope the literature identifies
the statement with Schanuel's conjecture.  It is therefore a reformulation of
the desired conclusion, not an independent lemma that may close Gate I.

Primary source: C. Bertolin, P. Philippon, B. Saha and E. Saha,
[*Semi-abelian analogues of Schanuel Conjecture and applications*](https://arxiv.org/abs/2010.15170),
including its account of the toric 1-motive equivalence.

### 4.3 The general exponential-period conjecture remains conjectural

Fresan--Jossen formulate the exponential period conjecture as full faithfulness
of the period realization together with normality of each period structure.
Their numerical form is

```text
trdeg_Q Q(periods of M) = dim G_M.
```

In the cited manuscript these are explicitly Conjectures 8.2.3 and 8.2.5, not
theorems.  The comparison isomorphism and the fact that the scheme of tensor
isomorphisms is a torsor are theorems; genericity of the actual comparison
point is the unproved arithmetic assertion.  Substituting “there is a period
torsor” for “the period point is generic in that torsor” would repeat the
missing Schanuel step.

Primary source: J. Fresan and P. Jossen,
[*Exponential motives*](https://www.jossenpeter.ch/PdfDvi/ExpMot.pdf),
Theorem 8.2.1, Conjectures 8.2.3 and 8.2.5, and Proposition 8.4.1.

## 5. What the 2026 affine-line exponential-period theorems prove

The linear theorem concerns

```text
I(q,r,Delta)(1) = integral_Gamma r(x) exp(q(x)) dx,
q,r in Qbar[x],  boundary(Gamma)=Delta over Qbar,
```

together with zero-dimensional periods `exp(beta)` for `beta in Qbar`.  It
proves injectivity of the corresponding compact affine-line formal period map.
The polynomial companion proves injectivity of the associated formal period
algebra after adjoining the specified exponential shifts.  Thus polynomial
relations within this algebraic-data class are generated by the stated linear
formal relations, multiplication, and the explicit product/shift identities.

These are genuine theorems, but their hypotheses do not contain an arbitrary
Schanuel tuple.  Replacing an algebraic phase coefficient `beta` by an
arbitrary complex `y_i` destroys the arithmetic `E`-function input.  The
theorems also provide no all-`N` saturated lattice, Smith owner, positive Gram
pullback, or subcritical norm for a comparison matrix.  Therefore:

```text
compact affine-line exponential periods: linear/polynomial relation problem
                                          closed in the stated algebraic scope;
full exponential period conjecture:       still open;
current S1/S2/S3:                          not supplied.
```

Primary sources:

- C. D. Long and A.-A. Le Blanc,
  [*A Linear Kontsevich--Zagier Theorem for Compact Exponential Periods on the Affine Line*](https://hexagonmath.org/pdf/2611.00737v1),
  Theorem 1.1 and the algebraicity hypotheses immediately preceding it;
- C. D. Long and A.-A. Le Blanc,
  [*A Polynomial Kontsevich--Zagier Theorem for Compact Exponential Periods on the Affine Line*](https://hexagonmath.org/pdf/2611.00738v1),
  Theorem 1.2 and its stated scope.

The useful migration is methodological: numeric relation -> functional
relation of the same degree -> constant/formal relation.  It should be used to
test a future endpoint comparison, not cited as that comparison.

## 6. Six exponentials, Baker theory, and the prescribed-consumer problem

The six exponentials theorem assumes `Q`-linear independence of
`x_1,...,x_d` and `y_1,...,y_l`, with `ld>l+d`, and concludes that at least one
of the `ld` numbers `exp(x_i y_j)` is transcendental.  Its logarithmic form
says that a suitable `2 x 3` matrix of logarithms of algebraic numbers has
rank two.

This output is existential.  It neither identifies a prescribed entry nor
builds the one rank-one quotient used by Gate I.  In particular, inserting
`log 2` and `log 3` in a six-entry array can at most force one member of the
array to have the asserted property; it does not single out
`log(2)log(3)`.  The theorem therefore cannot be used as a proof that this
particular product is irrational.  A separate theorem with an exact
specialization would be required.

Baker's theorem and the analytic subgroup theorem are stronger for logarithms
of algebraic points, but the algebraicity of the ambient group and point is an
essential hypothesis.  They do not apply to an arbitrary complex Schanuel
tuple and do not emit the all-window endpoint maps.

Primary sources:

- M. Waldschmidt,
  [survey containing Theorems 9--11](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf),
  for Baker's theorem and both forms of the six exponentials theorem;
- G. Wuestholz,
  [*Algebraic points in analytic subgroups of algebraic groups*](https://wglobke.github.io/publications/Wuestholz1989.pdf),
  for the algebraic-group/algebraic-point hypotheses of the analytic subgroup
  theorem.

## 7. Determinant, covolume, slope, and the product formula

There are powerful unconditional identities once the object is already
present:

1. determinant functors turn exact triangles into determinant-line
   isomorphisms;
2. Smith theory identifies finite indices of explicit integral maps;
3. Hermitian/Arakelov slope inequalities compare degrees after a specified
   linear map and its height are given;
4. the product formula cancels the normalized local absolute values of one
   nonzero algebraic number.

None is an existence theorem for the required same-object bridge.  In
particular, an identity

```text
det(B) = det(A) det(C)
```

does not identify a separately constructed finite Smith quotient with a T2
Hermitian quotient.  A slope inequality cannot define `G_actual` before the
map `S_N` exists.  The product formula cannot be applied to a list of local
bounds until they are proved to be valuations of the same algebraic scalar.
This is exactly the role of S1 and S2; using the formula earlier would be a
type error, not an estimate.

Bombieri--Vaaler's sharpened Siegel lemma has the same boundary.  Given one
specified integral linear system, it produces a nonzero kernel vector whose
height is controlled by determinant/covolume data.  It does not prove that the
T2 system and the actual T4 system are the same system, that the selected
vector has nonzero Roy evaluation, or that the finite determinant already
belongs to `D_fin`.  Applying it separately on the two sides would recreate
the object-drift problem.

Hence these results validate the existing once-paid determinant architecture,
but do not close its missing input.  The most realistic use is after
`WeightedTerminalActualQuotientBridge` has been constructed: then exact
determinant functoriality and the product formula make the final contradiction
formal.

Primary structural sources:

- F. Knudsen,
  [*Determinant functors on exact categories and their extensions to categories of bounded complexes*](https://doi.org/10.1307/mmj/1028575741),
  for functorial determinant lines of bounded complexes;
- H. Gillet and C. Soule,
  [*Arithmetic intersection theory*](https://www.numdam.org/articles/10.1007/BF02699132/),
  for the arithmetic finite/infinite framework;
- E. Bombieri and J. Vaaler, *On Siegel's lemma*, Invent. Math. 73
  (1983), 11--32, and its
  [bibliographic archive](https://gdz.sub.uni-goettingen.de/id/PPN356556735_0075),
  for the determinant-sensitive small-kernel-vector theorem.

## 8. OpenAI tensor Euclidean geometry

Theorem 1.1 of the 24 November 2026 manuscript works over any field and places
tensor indices at points of a real Hilbert space.  On each finite site set it
uses a point in Strassen's asymptotic spectrum: restriction by local linear
maps cannot increase the invariant, tensor products multiply it, and direct
sums add it.  The logarithmic price of a shared `q`-valued label on sites `S`
is

```text
H(Delta_S(q)) = W(S) log_2(q),
```

where `W(S)` is the normalized mean width of the convex hull.  Appending a
copy of an already shared label costs at most the increment of mean width; in
particular insertion on the segment between two copies has zero extra price.

Primary source: OpenAI,
[*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf),
Theorem 1.1 and the shared-label submodularity proposition; the
[source/README](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)
records the manuscript and Lean artifacts.

The theorem does **not** directly supply Gate I:

- its price is a logarithm of a tensor spectral point, not the quadratic Gram
  `S_N^T G_T2 S_N`;
- monotonicity under a local linear map is weaker than a based integral chain
  equivalence preserving evaluation and a primitive constant;
- it contains no `Z`-lattice, saturation, Smith invariant, denominator owner,
  number-field place, or product formula;
- mean-width cost gives no lower bound proving a Roy evaluation is nonzero.

There is nevertheless a useful new design rule.  Encode every repeated finite
factor as an actual shared label on the tensor network of the endpoint.  Then
the theorem's compatibility and zero-cost segment insertion provide an
independent **diagnostic** against charging the same label twice.  To turn this
into a proof supplier one would still need an arithmetic realization theorem:

```text
placed endpoint tensor
  -> saturated integral determinant line at every finite place
  -> T2 Hermitian Gram at infinity
  -> equality between spectral price and normalized Arakelov degree.
```

No such realization theorem is stated in the tensor paper, and none was found
in the audited sources.  The tensor result should therefore be added as a
once-paid-owner consistency check, not as the missing metric bridge.

## 9. Minimal non-circular uses in the current project

The external literature supports four concrete migrations without changing a
status bit:

1. **Jet-rank preservation.**  From Ax: the derivative/jet rank must survive
   into the actual endpoint; a dimension-only quotient is insufficient.
2. **Definable-family wrapper.**  From Pila--Wilkie/Hodge Ax--Schanuel: once
   the all-window endpoint exists, package it as one definable family before
   attempting a counting contradiction.
3. **Formal-relation normal form.**  From the 1-period and compact affine-line
   theorems: separate formal chain relations from arithmetic genericity and
   preserve polynomial degree during specialization.
4. **Shared-label owner test.**  From tensor Euclidean geometry: represent a
   finite factor once as a shared label and test every cancellation/extension
   against compatibility under enlargement of the site set.

The smallest still-missing theorem remains internal and quantitative:
`WeightedTerminalActualQuotientBridge` (or an equivalent theorem) must create
the actual all-window saturated endpoint and the maps `S_N,T_N`, preserve the
evaluation row and primitive constant, prove the exact weighted Gram pullback,
and place every finite factor under one `D_fin` owner with subcritical change
of basis.  Only then do determinant identities and the ordinary product
formula close Gate I.

## 10. Status

```text
external direct supplier for same-object finite owner     NOT FOUND;
external direct supplier for evaluated actual endpoint    NOT FOUND;
external direct supplier for product-formula Gate I        NOT FOUND;
full exponential-period conjecture                         OPEN;
toric generalized-period route                             CIRCULAR;
compact affine-line exponential-period relation theorems   PROVED IN RESTRICTED SCOPE;
tensor Euclidean shared-label diagnostic                   TRANSFERABLE;
CRC-1 / Gate I / Schanuel                                  OPEN.
```

This audit rules out several false shortcuts; it does not assert that no
future combination of these methods can solve the missing bridge, and it does
not claim Schanuel's conjecture.
