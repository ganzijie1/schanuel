# External suppliers for the T2 actual-orbit transversality problem

Date: 2026-11-26

## 1. Exact consumer and verdict

This audit concerns the two nonvanishing statements on the **specified** T2
orbit, not ambient ranks or generic points of a Grassmannian.

At the central defect, if `U_B` is the actual incoming `10 x 4` frame and
`K_B` is the actual `2 x 10` compatibility matrix, the exact criterion is

```text
D_B wedge^4(U_B) != 0  <=>  rank(K_B U_B)=2.          (1.1)
```

After the defect, recovery, and all regular transfers, write the vertical
graph frame as `Z_B in Mat_(8 x 2)(Q)`.  For the fixed rank-two matrix

```text
F = [0 -61/27 0 -1/9 -2/9 1/9 0 -4/9
     0    0   14/9 1/6  1/3 1/2 -14/9 0],
```

the bottom condition is exactly

```text
det(F Z_B) != 0.                                      (1.2)
```

The graph chart itself must also stay defined.  Thus any external theorem
must control the actual parity-dependent cap, the dimension-changing central
map, the even recovery, and the regular nonautonomous orbit.  It is not enough
to prove that a generic plane avoids the relevant Schubert divisor.

The audit result is:

| supplier family | status for (1.1)--(1.2) | exact reason |
|---|---|---|
| total positivity / sign regularity / variation diminution | **NOT APPLICABLE in the existing coordinates and all diagonal reorientations** | corrected one-, two-, and three-step tests violate the required cone or compound-sign hypotheses |
| Poincare--Perron scalar difference theory | **NEEDS A NEW RECURRENCE** | no fixed-order scalar recurrence in `B` has been derived for either target |
| Benzaid--Lutz asymptotic integration | **NEEDS SUBSTANTIAL ADAPTATION; high-value route** | a joint mode-colour `L`-diagonal form, dichotomy, summable remainder, and nonzero endpoint amplitude are missing |
| discrete Riccati continued fractions / disconjugacy | **NOT APPLICABLE as stated** | the T2 system is neither supplied as a self-adjoint second-order system nor proved disconjugate/positive definite |
| generic Schubert transversality | **NOT APPLICABLE** | generic translates do not certify this deterministic arithmetic orbit at every integer `B` |
| dominated splitting / invariant multicones | **NEEDS ADAPTATION; best geometric supplier** | it allows nonconvex multicones, but a uniform singular-value gap and endpoint separation are not yet proved |
| Ore / P-recursive positivity | **NEEDS A DERIVED Ore operator; best scalar supplier after that step** | current finite recurrence exclusions do not give an annihilator or an order bound |
| positroid / subtraction-free Grassmann charts | **NEEDS A NEW MOVING CHART** | actual states do not lie in one diagonally reoriented positive Grassmannian |

Consequently there is presently **no direct external supplier** for the
all-`B` theorem.  Two external frameworks give precise, potentially closing
acceptance contracts: dominated splitting/multicones and an actual
P-recursive scalar recurrence with certified dominant-root separation.

## 2. Evidence that every supplier must respect

The following facts are already proved locally and are load-bearing.

1. The corrected regular operator is

   ```text
   F_(j,e)=D((j+1)/j) M_e,
   e=2(B-j)+2,
   (j,e)->(j+1,e-2).                                (2.1)
   ```

   It is not the earlier shifted auxiliary operator.

2. For every real `e>=6`, `M_e` has the unique spectral-radius eigenvalue
   `-5-2sqrt(6)` and has no positive real eigenvalue.  Hence it preserves no
   nonzero closed pointed convex cone.

3. At the legal regular point `(j,e)=(2,12)`, the corrected two-step product
   has a negative gauge-invariant `2 x 2` entry sign cycle.  No left/right
   diagonal sign gauges make it entrywise positive.

4. A legal three-step product can be made entrywise positive in the tested
   sign gauge, but its order-two and order-four compounds have both signs.
   Thus order-one positivity does not control the two- or four-plane orbit.

5. The actual top, pre-defect, post-defect, and bottom Pluecker points fail
   the exact diagonal-reorientation equations on the audited range.  The
   vertical two-vector orbit spans all `28` dimensions of
   `wedge^2 ker Q` on the exact finite window, excluding every fixed proper
   linear flag suggested by those samples.

6. There is an exact quotient-section decomposition

   ```text
   Q M_e=CQ,       C=[-5 48; 1/2 -5],       det C=1, (2.2)
   ```

   and an exact `16`-coordinate rational graph/Riccati update.  The bottom
   observable kills the fixed hyperbolic plane `W` and descends to one
   designated coordinate of the `15`-dimensional space
   `wedge^2(ker Q/W)`.

7. The three rational difference-Sylvester splitting equations have unique
   formal Laurent solutions but no solutions in `Q(e)^(2 x 2)`.  Therefore a
   rational block diagonalization cannot be assumed.

8. Exact finite checks show both (1.1) and (1.2) nonzero on their recorded
   ranges, but finite checks are not all-parameter theorems.  The recovered
   even central determinant changes sign at `B=20`, so fixed sign in that
   chart is false.

These facts come from
`T2-CORRECTED-MODE-SPECTRAL-AUDIT.md`,
`T2-TWOSTEP-SIGNED-POSITIVITY.md`,
`T2-THREESTEP-SIGNED-POSITIVITY.md`,
`T2-BOUNDARY-SIGNED-CONE.md`,
`T2-QUOTIENT-GRASSMANN-POTENTIAL.md`, and
`T2-KERNEL-SYLVESTER-ALL-ORDER-THEOREM.md`.

## 3. Total positivity and variation diminution

Classical variation-diminishing arguments become relevant to a `k`-plane
only after one proves a one-signed `k`th compound, or an equivalent
sign-regular condition.  Postnikov's positive Grassmannian and network
coordinates similarly start from simultaneously nonnegative Pluecker
coordinates and produce subtraction-free expressions inside a specified
positroid cell; they do not put an arbitrary moving plane into such a cell.
See [Postnikov, *Total positivity, Grassmannians, and networks*](https://arxiv.org/abs/math/0609764),
[Schoenberg--Whitney, variation-diminishing transformations](https://www.numdam.org/item/CM_1951__9__141_0/),
and [Talaska, positive bases for positroid cells](https://arxiv.org/abs/0812.0640).

The exact hypotheses fail for T2:

```text
one-step proper cone:                         impossible;
two-step entry sign gauge:                    impossible at (2,12);
three-step C_2 and C_4 one-sign condition:    false at a legal sample;
one fixed reoriented positive Grassmann cell: false for actual boundary states.
```

This is a theorem-level exclusion of the standard total-positive and
sign-regular shortcuts, not a claim that every nonlinear cone is impossible.
A parameter-dependent oriented-matroid mutation or a non-simplicial
multicone remains possible, but that is the dominated-splitting route in
Section 6, not classical total positivity.

**Classification: NOT APPLICABLE as a direct supplier.**

## 4. Poincare--Perron and asymptotic difference systems

Poincare--Perron theory applies to a fixed-order scalar recurrence whose
coefficients converge and whose limiting characteristic roots satisfy the
required modulus separation.  For example, Trench states the ratio
conclusion and the stronger asymptotic conclusion under quantitative tail
conditions in [*Asymptotic Behavior of Solutions of Poincare Difference
Equations*](https://www.ams.org/proc/1993-119-02/S0002-9939-1993-1184088-5/S0002-9939-1993-1184088-5.pdf).

Neither T2 target is presently given by such a recurrence in `B`.  Increasing
`B` changes the number of factors, the top cap, the parity of the central
`4 -> 2` map, and the even recovery.  A local recurrence in the within-window
mode `e` is not a recurrence for the endpoint scalar as `B` varies.

The system analogue of greatest relevance is Benzaid--Lutz.  Their theorem
starts from an `L`-diagonal form and requires both a dichotomy condition on
the diagonal part and a growth condition on the perturbation; those
hypotheses are essential, not cosmetic.  See [Benzaid--Lutz,
*Asymptotic Representation of Solutions of Perturbed Systems of Linear
Difference Equations*](https://doi.org/10.1002/sapm1987773195).

For T2, this framework would become a real supplier only after proving:

```text
BL-1  one parity-separated fixed-dimensional joint mode-colour system;
BL-2  an explicit gauge extracting every O(1/j) non-summable term;
BL-3  an L-diagonal main system with a certified exponential dichotomy;
BL-4  a summable transformed remainder with an effective tail bound;
BL-5  compatibility of the asymptotic frame with defect/recovery;
BL-6  a nonzero central and terminal connection coefficient;
BL-7  an error smaller than that coefficient beyond an explicit B_0.
```

The existing formal Sylvester solution supplies only formal local
classification.  Its convergence is unproved, its rational realization is
impossible, and the colour connection is harmonic rather than already
summable.  Most importantly, an asymptotic basis theorem alone does not prove
that the actual cap has nonzero coefficient in the surviving channel or that
the bottom functional detects it.  Those are precisely (1.1)--(1.2).

**Classification: NEEDS SUBSTANTIAL ADAPTATION.**  This is nevertheless a
high-value route because a parity-specific expansion

```text
Delta_B = c_parity Phi(B)(1+epsilon_B),
c_parity != 0,  |epsilon_B|<1                         (4.1)
```

would settle all sufficiently large `B`, leaving a finite exact base range.

## 5. Riccati, continued fractions, and Schubert transversality

### 5.1 Discrete matrix Riccati theory

Ahlbrandt constructs maximal/minimal solutions and matrix continued
fractions for a discrete Riccati equation under disconjugacy of an associated
**self-adjoint** difference equation; the simple continued-fraction formula
uses positive-definite coefficient matrices.  See [Ahlbrandt,
*Continued Fraction Representations of Maximal and Minimal Solutions of a
Discrete Matrix Riccati Equation*](https://doi.org/10.1137/0524090).

The T2 graph update is a rational Grassmann chart induced by a general
`10 x 10` transfer.  No self-adjoint second-order realization, symplectic
Lagrange identity, disconjugacy theorem, or positive-definite Riccati order
interval has been proved.  In addition, a fixed nondegenerate conformal
bilinear form for the corrected transfer has already been excluded.  Calling
the graph update a Riccati map therefore does not import Ahlbrandt's order or
continued-fraction conclusions.

**Classification: NOT APPLICABLE as stated.**  It becomes adaptable only if
one first constructs an actual self-adjoint/symplectic realization and proves
its disconjugacy.  That construction would itself contain most of the missing
transversality theorem.

### 5.2 Generic Schubert transversality

Kleiman proves proper/transverse intersection after a **general translate**
in a homogeneous space; see [Kleiman, *The transversality of a general
translate*](https://www.numdam.org/item/CM_1974__28_3_287_0/).  Equations
(1.1)--(1.2) ask whether one explicit arithmetic orbit avoids two explicit
Schubert divisors for every integer `B`.  The orbit is not a general
translate, and a dense-open generic statement permits exceptional integer
parameters.  It also gives no effective finite exceptional set.

**Classification: NOT APPLICABLE.**  Algebraic genericity could help only
after proving that the bad-parameter pullback is a fixed nonzero polynomial
of bounded degree.  Current endpoint quantities are products of `Theta(B)`
moving factors and no such degree bound exists.

## 6. Dominated splitting and nonconvex multicones

Bochi--Gourmelon prove that a cocycle has a dominated splitting of index `p`
exactly when its iterates have a uniform exponential gap between the `p`th
and `(p+1)`st singular values.  For compact matrix families they also
characterize domination using invariant multicones, and explicitly allow
multicones whose components are not convex.  See [Bochi--Gourmelon,
*Some Characterizations of Domination*](https://arxiv.org/abs/0808.3811)
and the [journal record](https://doi.org/10.1007/s00209-009-0494-y).

This is the best match to the exact failures in Section 3: the theory does
not require an orthant, total positivity, or convexity.  It could control the
actual two-plane in the projective space of the `15`-dimensional quotient
`wedge^2(ker Q/W)`.

It is not yet directly applicable.  The published theorem assumes a
continuous cocycle over a compact base (or a compact matrix family in the
uniform-family statement), whereas T2 has unbounded rational parameters and
one exceptional defect/recovery.  More seriously, no singular-value gap for
the actual normalized products has been proved.

The exact adaptation contract is:

```text
DS-1  normalize the 15-dimensional quotient cocycle and compactify
      (j/e,1/e), including every boundary face reached by the T2 path;
DS-2  prove uniform invertibility on that compactification;
DS-3  prove sigma_p(P_n)/sigma_(p+1)(P_n) >= c lambda^n
      for the required index and every legal regular word;
DS-4  construct the resulting varying multicone (or use the theorem after
      checking its compact-base hypotheses);
DS-5  prove the actual post-defect line lies in its interior;
DS-6  prove the fixed terminal coordinate is strictly nonzero on its closure;
DS-7  treat defect and recovery as explicit maps between the pre- and
      post-defect cone fields.
```

`DS-3` alone is not enough: the dominated bundle could lie inside the kernel
of the terminal functional.  `DS-5` and `DS-6` are the endpoint connection
coefficients in geometric form.  Conversely, once `DS-4`--`DS-7` hold,
ordinary projective contraction gives an effective separation from the
Schubert divisor and proves (1.2).  An analogous index-four cone before the
defect, plus the explicit defect map, can prove (1.1).

**Classification: NEEDS ADAPTATION; BEST GEOMETRIC SUPPLIER.**

## 7. Ore and P-recursive positivity

A scalar P-recursive theorem cannot be invoked until an annihilating Ore
operator has been derived.  The existing modular tests only exclude several
small order/degree candidates on finite intervals; they neither prove
non-holonomicity nor provide an operator.

Once a recurrence is available, two external results become useful:

1. Kauers--Pillwein give positivity algorithms and explicit restricted
   termination criteria for P-finite sequences, while stressing that the
   general procedures need not terminate; see [*When can we decide that a
   P-finite sequence is positive?*](https://arxiv.org/abs/1005.0600).
2. Li gives a 2026 sufficient criterion for arbitrary-order P-recursive
   sequences with a unique positive dominant root, using certified ratio
   bounds and a finite initial check; see [*Positivity of arbitrary-order
   P-recursive sequences with a unique dominant root*](https://arxiv.org/abs/2605.17013).

The second item is a recent preprint, not a substitute for checking every
hypothesis.  Its usable contract for T2 would be:

```text
OR-1  derive a fixed-order recurrence with coefficients in Q[B];
OR-2  prove its leading coefficient has no legal integer zero;
OR-3  separate odd/even branches and choose the raw rational scalar before
      primitive gcd normalization;
OR-4  prove the limiting characteristic polynomial has one simple positive
      dominant root for the chosen signed scalar;
OR-5  certify the paper's rational ratio inequalities beyond explicit B_0;
OR-6  verify the finite range through B_0 exactly;
OR-7  transfer nonvanishing through the explicit nonzero content factors.
```

For bottom closure the sampled sign suggests applying a positivity theorem
to a signed scalar such as `-Delta_B` after separating parity, but that is
only diagnostic.  For the recovered central determinant, the observed sign
change already rules out one fixed-sign argument in the current
normalization.  A recurrence with complex or equal-modulus dominant roots
would require a different separation theorem; neither Poincare--Perron nor
Li's unique-positive-dominant-root criterion would then apply.

There is also a structural obstacle before `OR-1`: the endpoint is produced
by a product whose length grows with `B`, whose entries depend on both color
and distance from the bottom, and whose central map changes with parity.
Closure of rational local matrices under multiplication does **not** by
itself imply that the diagonal endpoint sequence is P-recursive.  One must
derive the Ore operator, for example from a finite bivariate holonomic module
with an a priori rank bound, rather than infer it from samples.

**Classification: NEEDS A DERIVED ORE OPERATOR; BEST SCALAR SUPPLIER AFTER
THAT STEP.**

## 8. Recommended proof order

The literature changes the next target but does not close it.  The shortest
evidence-backed order is:

1. **Build the normalized `15`-dimensional quotient cocycle.**  Work in the
   fixed `W`-quotient where the bottom is one Pluecker coordinate.  Record
   the exact rational matrices for both parity branches and all boundary
   faces of `(j/e,1/e)`.

2. **Test domination before searching for another sign gauge.**  Derive
   symbolic lower bounds for the relevant singular-value ratio, or find an
   exact exterior cone field.  A successful result instantiates `DS-1`--
   `DS-4`; a failed boundary face gives a rigorous reason to switch routes.

3. **Compute the endpoint connection coefficient in the same frame.**  The
   cap/defect image and terminal covector must be interior/dual-interior.
   This is not supplied by domination and must be checked explicitly.

4. **In parallel, derive rather than guess an Ore system.**  Use the raw
   central determinant and raw bottom closure, split by parity, and retain
   all companion coordinates needed for closure.  Only after an operator and
   an order bound exist should P-recursive positivity software or theory be
   applied.

5. **Use Benzaid--Lutz if domination is visible only asymptotically.**  First
   extract the harmonic color term by an explicit power gauge, then prove a
   summable remainder and a nonzero connection coefficient.  Formal series
   without a majorant do not pass this gate.

The primary recommendation is the dominated-splitting route because it is
the only audited external framework that naturally permits the already
observed Pluecker sign mutations and nonconvex cone geometry.  The Ore route
is equally decisive if a genuine fixed-order recurrence can be derived, but
at present the missing recurrence is a larger unsupported premise than the
missing singular-value gap.

## 9. Final supplier classification

```text
DIRECT SUPPLIER:                                      NONE.

BEST NEEDS-ADAPT GEOMETRIC SUPPLIER:
  Bochi--Gourmelon domination / invariant multicone.

BEST NEEDS-ADAPT ASYMPTOTIC SUPPLIER:
  Benzaid--Lutz after a joint L-diagonal form and endpoint amplitude.

BEST CONDITIONAL SCALAR SUPPLIER:
  P-recursive positivity after an actual Ore operator is derived.

STRICTLY INAPPLICABLE WITHOUT NEW STRUCTURE:
  standard total positivity / variation diminution,
  Ahlbrandt self-adjoint Riccati continued fractions,
  Kleiman generic Schubert transversality.

CENTRAL ALL-B TRANSVERSALITY:                         OPEN.
BOTTOM FIXED-SCHUBERT NONVANISHING:                   OPEN.
```

## 10. Audit of the iterative-theta-lift mechanism in the RH/GRH artifacts

### 10.1 Source status and scope

There are now two materially different primary artifacts:

1. The local mirror at `E:\schanuel\anthropic-rh-grh\lean-source` is the
   original approximately 17-million-line release accompanying
   [Alpoege's announcement](https://alpo.ge/remark.pdf).  Its top theorem is
   routed through
   `src/Supplements/Kernels/MainTheorems.lean`, then
   `UpperTheory.FinalTheorems.everyCharacter` in
   `Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean`.
2. The later [short GRH Lean repository](https://github.com/lsernau/grh-lean)
   is a research artifact produced with Anthropic colleagues and Claude.  Its
   readable edition is about 300,000 lines and its compact edition about
   76,000 lines.  Its own README says that it has passed machine checks but
   has not yet been read through by a mathematician and has no accompanying
   paper.  Accordingly, this section treats its `GUIDE.md` as a precise map
   of the formal construction, not as an independently refereed mathematical
   validation.

The short repository is the clearest specification of the mechanism.  Its
[reading guide](https://raw.githubusercontent.com/lsernau/grh-lean/main/grh/GUIDE.md)
gives the chain

```text
Y_0 -> Y_1 -> ... -> Y_m,       rank(Y_j) = r + jt,
W_j -> V_j,                     rank r -> rank r+t,
X_0 -> X_1 -> ... -> X_m,
```

and defines the composite lift as a finite linear combination of chains of
`m` theta lifts from `X_0` to `X_m`, restricted to `Y_m`.  The iterated
seesaw identity relates this composite to the lower chain applied to a
Poincare series.  Crucially, the guide explicitly warns that the seesaw
identity **does not say the composite lift is nonzero**.

### 10.2 Five different notions that must not be conflated

The word *multiplicity* in the announcement is heuristic unless it is tagged
by one of the following formal notions.

| notion | what it measures | does the theta chain increase it? |
|---|---|---|
| analytic zero multiplicity | `ord_rho L(s)` | No such stagewise statement was located. |
| Stepanov/jet multiplicity | order of an auxiliary theta derivative or Taylor coefficient | This is the intended analogy: more lift directions supply more additive divisibility/vanishing gain. |
| valuation multiplicity | a local valuation inequality for sections/jets along a consecutive weight run | Yes, in the arithmetic auxiliary construction; it is not spectral multiplicity. |
| automorphic/Hecke occurrence multiplicity | dimension of a fixed eigensystem in spaces of good forms | Controlled by equality or multiplicity-one and used for spanning/injectivity; it is not asserted to grow with the chain. |
| theta first occurrence | the first rank in a theta tower where a representation has nonzero lift | An index, not a multiplicity; persistence or Howe duality does not imply that a prescribed vector or terminal pairing survives. |

The chain length `m` is a sixth parameter and is none of the five notions
above.  In the short artifact `m` is chosen in `[sqrt(x),2 sqrt(x)]`; the
announcement's phrase that each lift “mimics multiplicity” refers to the
Stepanov auxiliary-divisibility role, not to a claim that an automorphic
representation occurs with multiplicity `m`.

The formal separation is visible in the local original release:

* `ThirdPlaceSeries/ValuationMultiplicityOfConsecutiveRun.lean:112` proves
  `GlobalTheory.T.valuation_multiplicity_run_estimate_alt`, a `ValMult`
  assertion about valuations of sections along a weight run.
* `LocalTypeDictionary/TwistedMultiplicityOne.lean:30` proves
  `GlobalTheory.T.twisted_multiplicity_one`, whose conclusion is
  `GlobalTheory.CuspMult.MultEq`.
* `LocalTypeDictionary/MultiplicityOneGivesLiftData.lean:39` then uses that
  `MultEq` to obtain lift data, cusp decomposition, lift integrality and
  upward injectivity (`UpInj`, `UpInjW`).

Thus representation-theoretic multiplicity equality is an input that makes
the lift system well controlled.  The quantity accumulated across the chain
is instead local gain/divisibility, with an Archimedean and denominator cost.

### 10.3 What the iterative lift actually supplies

The short artifact's interface is unusually explicit:

1. `D.gain` is the exponent requested to divide the composite lift at a
   prime; `D.gainExponent = floor(gain-error)` is used in the normalizing
   product `D.invGainFactor`.
2. A derivative of order `j` is charged
   `s_infty(j) = log(j!) + j log(M/Omega)` in `D.jetSize`.
3. A single lift has a denominator/congruence loss measured by
   `Selmer.DenominatorLe`; the total clearing budget is
   `D.denominatorBudget`.
4. `D.chainDeterminant` and `D.liftDeterminant` are Gram determinants
   `det(u^*u)`.  The determinant ratio repays the cost of the extra, or
   “idle”, directions after guaranteed divisibility has been subtracted.
5. The final proof compares an upper bound from normalized composite lifts
   with a lower bound from determinants, norms and congruences.  It is a
   product-formula/slope balance, not a free nonvanishing theorem.

The same interfaces have recognizable anchors in the original local tree:

* `ThirdPlaceSeries/ExistsCuspWithThetaJetValueLe.lean:77`,
  `theta_jet_cusp_value_bound_alt`, supplies a nonzero evaluated cusp form
  together with a valuation bound.
* `ThirdPlaceSeries/JetNumUb.lean:23`, `jetNum_ub_alt`, bounds the jet count.
* `ThirdPlaceSeries/LiftLambdaBound.lean:34` defines `LiftRecursive`, while
  line 60 defines the terminal `CovolumeBoundOfX` contract.
* `ThirdPlaceSeries/CovolXOfSteps.lean:16`,
  `covolX_of_lift_bounds_and_coreLe`, derives that covolume bound only after
  assuming the recursive, truncation, bad-set, lambda, size, core and lower
  bounds.
* `ThirdPlaceSeries/NormSqBlockValue.lean:15`,
  `norm_sq_blockValue_alt`, is one of the norm-square components.
* `ThirdPlaceSeries/ExistsDescentDataChain.lean:17`,
  `exists_descent_data_chain_alt`, constructs compatible divisor data along
  the stages.

This is a reusable methodology: accumulate a certified local arithmetic
gain under iteration, keep a ledger of every Archimedean norm and finite
denominator loss, and close with a determinant/covolume inequality.

### 10.4 The separate nonvanishing ledger

Iteration cannot resurrect a vector killed at an earlier stage.  The local
release contains genuinely separate nonvanishing/injectivity suppliers:

* `ThirdPlaceSeries/ThetaLiftOfReference.lean:37`,
  `GlobalTheory.T.exists_theta_at_of_third_layer`, constructs a theta lift
  of the reference data at each legal rank.
* `ThirdPlaceSeries/ReferenceLiftInjective.lean:32`,
  `GlobalTheory.T.thetaT_mu0_injective_on_isot`, states that the reference
  theta map is injective on the specified `isot` subspace.
* `ThirdPlaceSeries/PairLiftOfHoweDualityBernstein.lean:17`,
  `pairLift_of_howeDuality_bernstein_alt`, obtains the pair-lift interface
  from Bernstein--Zelevinsky finiteness and irreducibility inputs.
* `LocalTypeDictionary/MultiplicityOneGivesLiftData.lean:39` supplies the
  upward injectivity mentioned above only after the automorphic multiplicity
  equality hypothesis.

These declarations show the correct logical order:

```text
automorphic multiplicity control / Howe-type input
        -> injective or otherwise nonzero legal lift stages
        -> arithmetic jet and valuation gain along the chain
        -> norm, denominator and covolume accounting
        -> determinant inequality.
```

Neither first occurrence nor multiplicity-one alone proves nonvanishing of a
chosen test vector, a chosen chain coefficient, or a chosen final functional.
The short guide's warning about `D.compositeLift` makes this limitation
explicit.

### 10.5 Transfer contract for Schanuel

For the iterative-theta paradigm to become a Schanuel supplier, all of the
following interfaces are necessary:

```text
TH-S1  An explicit functor from the actual Schanuel auxiliary object to the
       automorphic/unitary theta data, with no replacement by a generic point.
TH-S2  A chain of integral maps whose local valuation/jet gains add and are
       identified with the required auxiliary vanishing conditions.
TH-S3  Stagewise survival of the actual orbit line: every lift is injective
       on it, or its image is proved nonzero, and the terminal functional is
       nonzero on the terminal image.
TH-S4  Integral lattices, contents and indices at every finite place,
       including an explicit exceptional-prime set.
TH-S5  An Archimedean norm/height/covolume bound that stays strictly below
       the accumulated arithmetic gain.
TH-S6  A denominator/congruence budget and proof that normalization does not
       erase the gain.
TH-S7  A final product-formula or slope contradiction whose conclusion maps
       back to the desired algebraic-independence statement.
```

At present `TH-S1` and `TH-S3` are absent.  In particular, the current T2
consumer asks for nonvanishing of the **actual** transported boundary line:

```text
central: rank(K_B U_B) = 2,
bottom:  det(F Z_B) != 0.
```

Those are fixed-orbit transversality statements.  More jet divisibility or a
larger chain does not imply either one.  A theta-chain construction could
become a powerful **amplifier after transversality is established**, or could
replace T2 only if it comes with an explicit stagewise nonvanishing theorem
for exactly that orbit and terminal functional.

**Classification for the present T2 bottleneck: NOT A DIRECT SUPPLIER.**

**Classification as a broader Schanuel method: PROMISING NEEDS-ADAPT
ARITHMETIC AMPLIFICATION FRAMEWORK, contingent on `TH-S1`--`TH-S7`.**
