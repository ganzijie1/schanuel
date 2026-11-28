# Schanuel multilevel theta multiplicity amplifier

Date: 2026-11-26

## 1. Verdict

Multilevel theta lifting is a credible **linear multiplicity amplifier** for
the Schanuel strategy, but it is not presently a supplier of the seed object.
The word `multiplicity` must be interpreted as accumulated arithmetic
divisibility/jet gain in one common comparison, not as the multiplicity of one
automorphic representation.

The exact current status is therefore

```text
theta-chain amplification mechanism                  EXTRACTED;
RH quantitative scaling x <= m^2 <= 4x               VERIFIED;
Schanuel seed attached to an actual relation          OPEN;
label-preserving theta chain for that seed             OPEN;
per-level net gain after norm/denominator costs         OPEN;
terminal product-formula consumer                      AVAILABLE CONDITIONALLY;
Schanuel theorem                                       NOT PROVED.
```

## 2. What the shortened RH proof actually does

The readable shortened proof is indexed by
`sources/grh-lean-short/grh-lean-main/grh/GUIDE.md`.  Its load-bearing chain is

```text
theta derivatives at inert primes
  -> divisibility of a composite lift
  -> m successive theta lifts
  -> iterated seesaw, returning all levels to one comparison
  -> Rallis/Gram formulas for the norm of the chain
  -> index and covolume bounds for one twisted lattice
  -> cancellation of the common main amount
  -> m * totalRemainder <= f * a * log(b)^5.             (2.1)
```

The parameter theorem
`New.Data.m_sq_mem_Icc` in `src/New/Reduction/Data/Sizes.lean` proves

```text
x <= m^2 <= 4x.                                          (2.2)
```

The final comparison is `New.star_inequality` in
`src/New/Reduction/MainInequality.lean`.  From (2.1)--(2.2),

```text
totalRemainder <= f * a * log(b)^5 / sqrt(x).             (2.3)
```

Thus the square-root improvement is caused by the number of compatible lift
levels.  It is not a claim that a theta lift changes a representation-theoretic
multiplicity from one to `m`.

The nonvanishing owner in the short proof is also explicit.  The map
`D.lowerChainAtLevel` restricted to target forms is injective, and
`New.Data.chainDeterminant_pos` proves that its Gram determinant is positive.
Rallis formulas then factor the chain norm, while the iterated seesaw identity
places the composite lift and the lower chain in the same comparison.  The
amplifier therefore consumes nonvanishing; it does not manufacture it from a
zero seed.

## 3. Four meanings of multiplicity

The following types may not be interchanged.

| Type | Meaning | Role here |
|---|---|---|
| zero multiplicity | order of a zero of an analytic function | possible downstream interpretation |
| jet/divisibility multiplicity | valuation or number of forced derivative conditions | the RH amplifier's effective gain |
| automorphic multiplicity | copies of a representation in a spectrum | controlled, often multiplicity-one; not the gain |
| first occurrence | first nonzero member of a theta tower | a nonvanishing constraint, not an additive gain |

Any Schanuel transfer that says only “each theta lift adds one copy” is
rejected as ill typed.

## 4. Typed amplifier contract

For a fixed hypothetical Schanuel relation datum and scale `N`, a
`ThetaMultiplicityAmplifier(N,m)` must emit all of the following on one object
key:

```text
TMA-1 Seed:
  a specified nonzero actual endpoint/determinant-line witness w_0.

TMA-2 Chain:
  spaces H_0,...,H_m and maps L_j:H_(j-1)->H_j.

TMA-3 Label preservation:
  every L_j preserves the selected relation prime, Waldschmidt polynomial,
  production/four-face labels, evaluation node and integral basis data, or
  supplies an explicit based comparison with its height and denominator.

TMA-4 Nonvanishing:
  L_j...L_1(w_0) != 0 for every j; equivalently, a positive chain Gram
  determinant or another active nonvanishing theorem on the actual orbit.

TMA-5 Arithmetic gain:
  a valuation/jet functional nu_N and certified increments g_j >= 0 such that
  the returned common object has gain at least sum_j g_j.

TMA-6 Cost:
  certified archimedean norm costs c_j, integral indices i_j, comparison
  heights h_j and exceptional losses e_j, all on the same normalisation.

TMA-7 Return identity:
  a seesaw/period identity returning every level to one common endpoint, with
  a nonzero constant whose height and valuations are included in TMA-6.

TMA-8 Active consumer:
  the Common--Roy/product-formula inequality consumes that returned endpoint
  without changing the relation, lattice, basis or evaluation labels.
```

Define

```text
Gain_N = sum_(j=1)^m g_j,
Cost_N = sum_(j=1)^m (c_j+i_j+h_j+e_j) + terminal_cost_N. (4.1)
```

The amplifier closes a contradiction only after proving, on the literal
consumer normalisation,

```text
Gain_N - Cost_N - product_formula_budget_N -> +infinity.  (4.2)
```

The weaker statements `m -> infinity`, `g_j > 0`, or nonzero theta periods do
not imply (4.2).

## 5. Schanuel placement

The correct insertion point is after the actual endpoint exists and before
the final weighted Gram/product-formula comparison:

```text
CRC-1 actual saturated endpoint
  -> actual nonzero determinant line
  -> TMA-1 seed
  -> TMA-2--TMA-7 multilevel theta chain
  -> amplified valuation versus chain Gram/covolume
  -> TMA-8 Common--Roy product formula
  -> contradiction.                                         (5.1)
```

This has two immediate consequences.

1. The amplifier cannot presently close `CRC-1`; CRC-1 constructs the actual
   labelled relation object that TMA-1 consumes.
2. It cannot replace the open central and bottom transversality theorems merely
   by dimension counting.  Those theorems are possible suppliers of TMA-4 for
   the existing T2 orbit.

The most promising genuine-theta realization would attach an automorphic or
CM-theta period to the hypothetical exponential relation, arrange a tower of
unitary dual pairs, and identify inert-prime derivative divisibility with the
Hasse/jet filtration of the Waldschmidt auxiliary polynomial.  None of these
three identifications is currently proved.  An abstract “theta-like” linear
map is not a substitute unless it independently supplies TMA-3--TMA-7.

## 6. Quantitative target for the next stage

The RH model recommends choosing `m_N` by balancing a quadratic availability
constraint with a linear gain:

```text
resource_N <= m_N^2 <= 4 * resource_N,
Gain_N >= gamma * m_N * unit_N,
Cost_N <= (gamma-delta) * m_N * unit_N + o(m_N*unit_N)       (6.1)
```

for fixed `gamma,delta>0`.  Then the net improvement is at least
`delta*sqrt(resource_N)*unit_N` up to lower order terms.  For the Schanuel
chain, `resource_N` and `unit_N` must be derived from the actual Hasse/jet and
height budgets; assigning them by analogy would be circular.

The next theorem sought is therefore not “theta lifts increase multiplicity”,
but the following concrete supplier:

```text
ActualRelationThetaChain

For every fixed hypothetical relation prime and all sufficiently large N,
construct TMA-1--TMA-8 with m_N -> infinity and prove (4.2), with all constants
uniform in N.                                                (6.2)
```

Until (6.2) is supplied, multilevel theta lifting is a mature proof pattern and
a high-priority research branch, not a completed Schanuel step.

## 7. Source anchors

- `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/GUIDE.md`
- `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src/New/Reduction/Data/Sizes.lean`
- `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src/New/Reduction/MainInequality.lean`
- `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src/New/Determinant/Chain/NormOfChain.lean`
- `E:/schanuel/anthropic-rh-grh/remark.pdf`

