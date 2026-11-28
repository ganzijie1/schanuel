# Rubinstein Version 2: theta-chain, simulated multiplicity, and Schanuel transfer audit

## 0. Scope and verdict

Source audited: Michael O. Rubinstein, *The Alpoege-Claude proof of the Riemann
hypothesis explained for the Riemann zeta function*, Version 2 working draft,
22 November 2026, 265 PDF pages.

- Official URL: <https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf>
- Local source: `E:\schanuel\sources\rubinstein-rh\zeta-paper-v2-2026-11-22.pdf`
- SHA-256: `B49DE5037AF55C6DF66843DB710332A358C4EB1D2799581C673CD2EA17E8EA40`
- The official download and the local source have the same hash.

Verdict: this is a detailed conditional reduction and explanatory audit, not a
standalone proof of RH. The paper itself says that `(M)` is quoted from the Lean
development, reduces `(M)` and RH to hypotheses `(H0)`--`(H12)`, and proves none
of those thirteen hypotheses outright. In particular, `(H12)`, the uniform
supply of all required data on arbitrarily large windows, is assumed.

The genuinely reusable idea is narrower but important:

> Compose many labelled arithmetic maps so that local divisibility gains add
> like a high vanishing multiplicity, while endpoint costs are divided by the
> chain length and stepwise losses remain controlled.

This is "simulated multiplicity". It is not literal geometric multiplicity,
does not manufacture new evaluation points, and does not by itself imply any
algebraic independence statement.

No claim of a proof of RH or Schanuel's conjecture is made here.

## 1. Evidentiary status

The paper uses four materially different status classes. They must not be
collapsed into "Lean-verified".

| Status | Meaning in this audit |
|---|---|
| proved outright | A proof is supplied in the PDF, possibly using cited standard theorems |
| conditional | The PDF proves an implication after explicit hypotheses such as `(B)`, `(Val)`, or `(Lat)` |
| quoted from source | A Lean declaration or source theorem is stated, but its proof is not reproduced or independently checked here |
| assumed | The PDF takes the required assertion from the development without treating it in a section |

Dependency membership is not semantic use. A record field can occur in the
transitive dependency set while never being projected, and a declaration can
be carried through a theorem without supplying the mathematical bridge that a
human interpretation expects. Conversely, exclusion from the dependency set
is strong evidence that a candidate declaration was not used. The paper itself
warns about this distinction.

## 2. Exact mechanism chain

The mathematical chain, with its status boundaries, is:

```text
height-two formal coordinates and theta kernels
  --(B: actual integrality/compatibility, quoted)---------------------->
local derivative divisibility at inert primes (III.5)
  --(Val, Lat and map/lattice identifications, quoted)---------------->
fractional-ideal gluing and slope gain (III.6)
  --(eleven size/covolume/index inputs, quoted)------------------------>
small archimedean height of the same maps (III.4, III.7)
  --(S, I, P trace/rank/pairing inputs, quoted)------------------------>
family images span almost all of the target (III.8)
  --(Galois-cohomology bound and LinkN_at, quoted)--------------------->
denominator budget (III.9)
  --(object existence O23--O29 and H0--H11, assumed/quoted)------------>
one-scale main inequality (M) (III.11, proved as an implication)
  --(H12 all-window supply, assumed)----------------------------------->
RH (proved only conditionally on the full input package)
```

The phrase "same maps" is essential. Divisibility, archimedean height,
pairing, rank, and lattice slope must all attach to the same map family. Five
separate existence statements for look-alike maps do not compose into this
chain.

## 3. Theta lifts and simulated multiplicity

### 3.1 Local gain

Section III.5 works in coordinates of a height-two formal logarithm. Its model
has the schematic form

```text
L_y(X) = sum_{e >= 0} ell^(-e) X_{pi^(2e)(y)}^(ell^(2e)).
```

For the inverse coordinate `g`, the basic coefficient estimate loses roughly

```text
v([X^n] g_y) >= -(|n|-1)/(ell^2-1).
```

Hypothesis `(B)` supplies the integrality, symmetry, parity/degree, and
exponential compatibility needed for the actual theta kernel. Under `(B)`, a
product of minors receives a lower valuation bound. At a chosen top site the
main contribution is of the form

```text
sum_{h odd} (A/ell^h - w_h)_+
```

up to explicitly budgeted correction terms. Here `A` is top-row derivative
capacity and `w_h` is the amount absorbed by minors at the site reached by the
`h`-fold Frobenius/conjugation link.

The gain is therefore a constrained allocation of derivative order across
Frobenius-linked sites. It is not a statement that a scalar analytic function
has a zero of that order.

### 3.2 Why many levels simulate high multiplicity

For maps `T_1,...,T_m`, composition multiplies matrices. Local valuation
exponents add:

```text
v(T_m ... T_1) >= sum_j v(T_j).
```

This additive valuation is the analogue of accumulating order of vanishing in
a Stepanov argument. The analogy is structural, not an identification. Each
level must retain:

1. an arithmetic lattice on which the map is integral after the declared
   denominator correction;
2. a positive local divisibility gain;
3. a controlled archimedean operator norm;
4. a nonzero map and enough collective rank;
5. compatibility with the final pairing used by the slope inequality.

The paper's error balance makes the role of `m` explicit. After normalization,
the leading shapes are

```text
x/m,  m,  x*m/k,  k/n^2.
```

The endpoint cost `x` is amortized by `m`, while per-level costs accumulate as
`m`. Balancing `x/m` and `m` gives `m` of order `sqrt(x)` and the square-root
scale. Thus a multilevel chain is useful only when its stepwise loss is linear,
not quadratic, in chain length after normalization.

### 3.3 What Section III.5 actually proves

Outright or elementary in the PDF:

- the inverse-logarithm coefficient estimate;
- weight calculus for products, substitution, exponentials, and logarithms;
- weak linear-programming duality;
- the closed optimization in the two-site case.

Conditional in the PDF:

- the local theta-minor divisibility theorem under `(B)`;
- the two-site theorem under `(B)`;
- the higher-dimensional theorem under `(B)` plus strong duality.

Not established in the PDF:

- that the actual theta forms satisfy `(B)` in the required generality;
- the actual frames, labels, and jet-to-lattice identifications;
- the remaining-prime analysis needed for the global construction;
- an end-to-end test of the higher-dimensional optimization;
- the prime `2` case.

The lemniscate calculation is a genuine worked example, but it is explicitly
illustrative and not used to close the main proof.

## 4. Derivatives to lattices and slopes

Section III.6 turns local valuation targets into a fractional ideal

```text
I = product_w p_w^(-z_w)
```

and enlarges or shrinks the relevant lattices. With the paper's normalization,
scaling a lattice by an ideal changes its slope by an additive weighted sum of
the local exponents. Rounding a real gain to integral valuations incurs only a
controlled prime-set loss.

The elementary lattice lemmas, ideal gluing, and prime-splitting manipulations
are reusable. The global theorem is conditional on `(Val)` and `(Lat)`. The
eleven aggregate loss bounds and their total are quoted. The paper also notes
that a source mean-slope statement is needed; a naive equal-rank replacement
would be false.

Reusable principle:

> Keep local gain as a vector indexed by places until the final ideal-gluing
> step. Prematurely replacing it by one scalar can hide an impossible placewise
> integrality condition.

## 5. Archimedean size and exact cancellation

Section III.4 proves abstract Gaussian/Cauchy estimates. Coefficient extraction
produces the familiar `a log a - a` scale, with period rescaling. Hook-product
and eigenvalue estimates cancel most factorial and degree growth. For a chain,
operator norms multiply and logarithmic heights add.

The bridge to the actual theta maps is not established there. The Rallis-type
inner-product input, actual eigenvalue lower bound, row-weight comparison,
covolumes, local indices, and the identity of the period appearing in both
analytic and arithmetic terms are quoted or conditional.

Section III.7 proves the formal implication

```text
(S1)--(S8), (W1), (W2), (G)  =>  the required size inequality.
```

Those inputs are not proved in the section. The period cancellation is valid
only because the same normalized period occurs in two independently supplied
inputs. Similar-looking constants are insufficient.

Reusable principle:

> Treat cancellation as a typed identity between named normalizations, not as
> asymptotic resemblance.

## 6. Trace formula and family rank

One small map controls only a maximal slope, which can be much worse than the
mean slope. Section III.8 uses a family of maps and three quoted inputs:

- `(S)`: diagonal and off-diagonal trace/Gram bounds;
- `(I)`: a rank/count statement leaving only a small bad subspace;
- `(P)`: the pairing identity connecting the chain map to the Hilbert-space
  inner product used in the trace estimate.

The abstract linear algebra (Lemma T1 and Corollary T2) is proved: second-moment
control of the Gram operator makes the family span almost all of the target.
The relative trace formula, count/limit multiplicity, label distribution, and
pairing identification are quoted.

This is not mutual orthogonality. It is a quantitative frame or large-sieve
principle. For the present Schanuel program, the transferable version is:

```text
construct many certified small auxiliaries
    + bound their Gram second moment
    + prove they live in the same targeted quotient
    => control the dimension missed by their span.
```

A generic dimension count cannot replace this when the target is an affine
mod-16 incidence class or a specific Roy body face.

## 7. Galois cohomology and denominators

Section III.9 is unusually explicit about its gap: no proof of the main Galois
cohomology bound is given in the PDF.

Proved outright:

- Lemma G1 relating lengths, orders, ramification, residue degree, and lattice
  indices;
- Proposition G2 deriving the denominator estimate from the cohomology bound
  and the quoted comparison `LinkN_at`.

Proved from cited book theorems or standard class field theory:

- selected vanishing consequences over `Q` under class-group conditions;
- the one-field, one-twist calculation for `Sha_5(Q(i),4)`;
- a basic class-number bound.

Quoted:

- Theorem G / `VWinAt`, the uniform bound itself;
- `LinkN_at`, connecting those lengths to the denominator cost;
- the automorphic/Galois machinery behind the bound.

The paper also flags a semantic gap: the local number named `etaJ` in the final
record is expected to equal a lattice quotient length at twisted primes, but the
dependency computation cited there did not establish that the final theorem
uses the proposed tying declarations. Proposition G2 uses only the quoted
inequality, not that interpretation.

Transfer lesson: denominator control is a first-class theorem obligation. It
cannot be hidden in `O(1)`, and semantic interpretations of record fields need
an explicit tying lemma on the final dependency path.

## 8. Assembly and exact hypothesis ledger

Section III.11 proves an elementary implication from a package of hypotheses.
Its status table has sixteen rows for thirteen hypotheses:

- nine rows are derived from named but unproved source statements;
- `(H7)` is quoted;
- `(H2)`, `(H3)`, `(H5)`, `(H9)`, and `(H12)` are assumed;
- `(H4)` is mixed;
- no row is proved outright.

The most consequential items are:

| Hypothesis | Function | Status in the PDF |
|---|---|---|
| H0 | parameter sizes, densities, and nonempty word sets | derived from assumed O23 and quoted rank conditions |
| H1 | size of the final pairing | derived from eleven quoted inputs |
| H2 | local level correction | assumed |
| H3 | comparison of heights for two words | assumed |
| H4 | level prime and count of forms | mixed: lower shape quoted, allowance assumed, upper bound from O23 |
| H5 | covolume/slope of the first lattice | assumed; deep |
| H6 | integrality and lower/upper slope bounds | derived from `(Val)`, `(Lat)`, and named source statements |
| H7 | prime-sum gain and aggregate loss | quoted |
| H8 | mean-slope inequality for the family | derived from quoted trace/rank/pairing inputs |
| H9 | range of slopes, including denominator effects | assumed |
| H10 | small target-rank defect | derived from quoted statement `(I)` |
| H11 | positivity of ranks | derived from quoted trace/rank side conditions |
| H12 | uniform supply on arbitrarily large windows | assumed |

Theorem M proves `H0--H11 => (M)` at one sufficiently large scale. Corollary M11
proves `H12 => RH` only because H12 packages H0--H11 uniformly at every scale in
the required windows and supplies good auxiliary primes. This is a correct
conditional reduction, not a proof of the antecedent.

## 9. Transfer to the current Schanuel program

### 9.1 Transferable tools

1. **Multilevel valuation amplifier.** Replace one impossible high-order
   vanishing requirement by a chain of labelled maps with additive local gains.

2. **Gain/loss ledger by place and level.** Maintain `gain(j,v)`,
   `denominator(j,v)`, `height(j)`, and `rank_loss(j)` separately until the final
   optimization.

3. **Typed cancellation ledger.** Every cancellation must name the exact object,
   normalization, and comparison theorem on both sides.

4. **Family-rank certificate.** Use a Gram second moment to show that a family of
   auxiliary forms spans the required quotient, instead of assuming generic
   independence.

5. **Slope filtration.** Convert local divisibility plus archimedean smallness
   into a contradiction only after controlling mean rather than maximal slope.

6. **Supply theorem as a separate layer.** Distinguish a one-parameter
   construction from a uniform family available at every height/scale.

7. **Semantic tying lemmas.** Prove that the divisibility map, the small map, the
   pairing map, and the incidence map are literally the same morphism after all
   identifications.

### 9.2 Application to the Roy body and mod-16 incidence

For the current route, a candidate chain should have stages

```text
Phi_j : L_{j-1} -> L_j
```

with a fixed endpoint functional `lambda` representing the required Roy-small
linear form and a label map into the actual mod-16 incidence quotient. The
minimum contract is:

```text
T-S1  Same owner: lambda o Phi_m ... Phi_1 is the certified Roy-small form.
T-S2  Same incidence: every stage preserves or explicitly transports the
      required affine mod-16 class.
T-S3  Local gain: a proved placewise valuation lower bound, not an analogy.
T-S4  Net gain: sum_j gain_j exceeds denominators, rounding, and boundary loss.
T-S5  Height: logarithmic operator height grows slowly enough that the gain wins.
T-S6  Nonvanishing: the composed endpoint functional is not zero.
T-S7  Family rank: the useful labelled chains span the targeted quotient.
T-S8  Supply: such chains exist uniformly for the unbounded parameter sequence.
```

The first serious bottleneck is not optimizing the number of theta levels. It
is producing one nontrivial stage satisfying T-S1 through T-S3 on the actual
mod-16/Roy object. Without that bridge, an arbitrarily long chain amplifies
nothing relevant.

### 9.3 Application to high-order Hermite--Pade

The closest analogue is to factor a large jet condition into several
structured interpolation operators. A viable stage must preserve the target
linear form while contributing a certified divisibility or determinant gain.
One can then seek a balance

```text
endpoint height / m + m * stage_loss - m * stage_gain.
```

This is useful only if determinant nonvanishing, denominator growth, and the
same-form identity are all proved. Ordinary repeated differentiation does not
qualify: it raises order but often destroys arithmetic integrality or the
target coefficient pattern.

## 10. Non-transferable features

The following are specific to the RH construction and cannot be imported by
renaming variables:

- inert-prime height-two formal logarithms and their odd Frobenius orbit;
- the exact theta-minor combinatorics and hypothesis `(B)`;
- Rallis/seesaw/Bessel identities for the chosen unitary groups;
- Siegel mass and Weyl dimension cancellations;
- the relative trace formula and its label distribution;
- the particular CM fields and the quoted Galois-cohomology window theorem;
- the prime-sum main term whose period constant matches the analytic side.

Schanuel needs an algebraic-independence endpoint, not a zero-free-region
endpoint. The analogue of the prime-sum gain must therefore be proved to force
a transcendence-degree contradiction. The RH paper does not provide that
bridge.

## 11. Research decisions

The paper supports one concrete change to the current program: retain
multilevel theta amplification as a design pattern, but promote the following
three items above any large-scale optimization:

1. construct and certify a single stage on the actual mod-16/Roy owner;
2. prove a semantic tying identity to the final Hermite--Pade linear form;
3. establish a positive one-stage net arithmetic gain after denominators.

Only after those pass should one build `m` stages and a trace/Gram family. A
failure at the single-stage bridge is informative and should send the program
back to the local formal-group or incidence design, not to a larger parameter
search.

## 12. Reproducibility

The companion checker verifies the pinned source hash, the 265-page metadata,
the report's status ledger, and the required no-overclaim/transfer contracts:

```powershell
python .\check_rubinstein_rh_v2_theta_multiplicity_transfer.py
```

Relevant pages were rendered and visually inspected, including the cover, the
Part III status discussion, the local theta estimate, the trace/rank input, the
Galois-cohomology theorem, and the H0--H12 assembly table.
