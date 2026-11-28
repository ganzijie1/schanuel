# RH iterated-theta / Smith / return transfer audit

Date: 2026-11-27

## 1. Verdict

The audited RH/GRH artifacts contain a real multi-stage amplification
mechanism, but it is not a theorem saying that analytic zero multiplicity
increases at every theta lift.  The mechanism is instead:

```text
chain of distinct theta stages
  -> local valuation gain on a controlled source submodule
  -> subtract collision/colength error
  -> normalize by an integral prime-power factor
  -> pay projection denominators and archimedean jet size
  -> multiply single-lift Gram determinants into the chain determinant.
```

This is stronger than repeatedly proving divisibility of one scalar.  It is
also weaker than the missing Schanuel statement: no audited RH declaration
constructs a based integral map on the present Schanuel quotient whose Smith
normal form acquires a new non-unit diagonal at every level.

The answer to the three transfer questions is therefore:

```text
RH_STAGEWISE_VALUATION_AMPLIFICATION: FORMALIZED
RH_STAGE_SURVIVAL_ON_GOOD_SUBSPACE: FORMALIZED
RH_DENOMINATOR_AND_COLENGTH_LOSSES: EXPLICITLY_BUDGETED
RH_CHAIN_GRAM_FACTORISATION: FORMALIZED
RH_SEESAW_RETURN_IDENTITY: FORMALIZED_UP_TO_NONZERO_SCALAR
SEESAW_ALONE_IMPLIES_NONVANISHING: FALSE
LITERAL_SMITH_NORMAL_FORM_THEOREM_PER_THETA_LEVEL: NOT_LOCATED
SCHANUEL_POST_SATURATION_NET_GAIN: NOT_SUPPLIED
SCHANUEL_INTEGRAL_PREFIX_RETURN: NOT_SUPPLIED
TRANSFER_STATUS: METHODOLOGY_ONLY
RH_PROVED_BY_THIS_REPORT: FALSE
SCHANUEL_PROVED: FALSE
```

## 2. Evidence base and scope

Masullo's 940-page document is excluded, as requested.  The audit uses:

1. The local original Alpoge Lean release under
   `E:/schanuel/anthropic-rh-grh/lean-source`.
2. The readable short artifact `lsernau/grh-lean`, mirrored locally at
   `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh`.
3. The independent compilation/dependency audit
   [aapolipponen/rh-lean-check-lumi](https://github.com/aapolipponen/rh-lean-check-lumi).
   It reports compilation and axiom-dependency facts for the released Lean
   artifact.  This is evidence about the formal artifact, not independent
   human refereeing of the mathematics.
4. Alpoge's short announcement
   [remark.pdf](https://alpo.ge/remark.pdf), which describes a chain of about
   `sqrt(X)` theta lifts as mimicking multiplicity.

The short repository's
[GUIDE](https://github.com/lsernau/grh-lean/blob/main/grh/GUIDE.md) is used as
a map into declarations, not as a substitute for them.  Its explicit warning
that the seesaw identity does not itself make the composite lift nonzero is
essential to the verdict.

## 3. What “theta raises multiplicity” means here

There are at least four inequivalent meanings of multiplicity:

| Meaning | RH artifact status | Transfer consequence |
|---|---|---|
| order of a zero of an L-function | not shown to rise one per theta stage | cannot be imported literally |
| jet/Stepanov multiplicity | encoded through derivative orders and `jetSize` | useful height-cost template |
| local p-adic valuation | `gain p - err p` for composite lifts | genuine arithmetic amplification |
| automorphic representation multiplicity | input to injectivity/lift data | survival input, not accumulated gain |

In the original release,
`ThirdPlaceSeries/ValuationMultiplicityOfConsecutiveRun.lean` exports
`GlobalTheory.T.valuation_multiplicity_run_estimate_alt`.  By contrast,
`LocalTypeDictionary/MultiplicityOneGivesLiftData.lean` uses automorphic
multiplicity one to produce `LiftRows.UpInj` and `UpInjW`.  These are different
roles.  Treating the latter as a newly earned valuation at every level would
double-count an input.

The short artifact makes the arithmetic role transparent.  In
`New/UpperBound/Divisibility/LocalDivisibility.lean:485`,
`exists_err_gaugeLe_compositeLift` produces errors `err p` whose logarithmic
sum is bounded by `errorUnit`; on a controlled submodule the composite lift
has gauge bounded by `p^(err p - gain p)`.  In
`New/Reduction/ShortAndEnough.lean:88`,

```text
gainExponent(l) = floor(gain(l) - divisibilityError(l)),
```

and `invGainFactor` divides out precisely those integer prime-power gains.
The logarithmic estimate at line 125 then retains the negative prime sum but
pays both the global error unit and the rounding loss.

Thus the defensible phrase is “the chain creates cumulative local valuation
gain after controlled source-colength loss,” not “each theta lift proves an
extra analytic zero.”

## 4. Does the gain survive Smith saturation?

### 4.1 What is actually proved on the RH side

The RH code does not use a literal Smith-normal-form interface.  Its integral
replacement consists of two related ledgers:

- `ColengthDvd` records the index of the controlled source submodule.  The
  index exponent is charged as `err p * dim` in
  `exists_err_gaugeLe_compositeLift`.
- `Selmer.DenominatorLe` and `Data.ClearsProjection` record the determinant
  cost of clearing the orthogonal projection to a lift space.  The finite
  prime sum is bounded by `denominatorBudget = errorUnit/(m*k)` in
  `New/Determinant/Twist/FitTwists.lean:153,195`.

The final determinant argument therefore does not silently saturate a
sublattice and forget its index.  Colength and projection denominators remain
visible as explicit losses.  Within the RH formalism, the final strict
inequality certifies that the analytic/valuation gain survives those declared
losses.

### 4.2 What is not transferable for free

This does **not** establish post-Smith gain for the current Schanuel objects.
To do that one still needs a based integral chain

```text
L_0 -> L_1 -> ... -> L_m
```

and, for each stage, either a new non-unit invariant factor on a distinct
successive quotient or an equivalent once-paid index statement.  If all
stage certificates concern the same scalar, `p^a | x` and `p^b | x` imply
only `p^max(a,b) | x`, not `p^(a+b) | x`.  If an image is replaced by its
saturation, all visible Smith factors become units unless the discarded
index is retained in the ledger.

The executable checker records both counterexamples.  Consequently the
present Schanuel gate remains:

```text
POST_SMITH_NET_GAIN = raw independent-quotient gain
                      - source colength
                      - projection denominators
                      - saturation indices
                      - archimedean/jet cost  > 0.
```

No existing T2/T4 report supplies this inequality on one typed object.

## 5. How the stages remain independent in RH

The short artifact uses a chain of genuinely different intermediate spaces,
not copies of one scalar assertion.  Its determinant package makes this
precise.  In `New/Determinant/Chain/NormOfChain.lean:350`,
`exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant` factors

```text
det(Theta* Theta)
```

as a common twist/quotient factor times the product over `1 <= j <= m` of
the single-lift determinants `det(u_j* u_j)`.  Lines 417--426 add positivity
of the chain and every single-lift determinant.  This gives two safeguards:

1. each good-stage map is nondegenerate on the declared good subspace;
2. the chain volume contains a product of stage volumes, so separate stages
   are not collapsed merely by reusing one scalar valuation statement.

In the original release the analogous survival inputs are explicit:

- `ReferenceLiftInjective.lean:32`,
  `thetaT_mu0_injective_on_isot`;
- `ThetaLiftOfReference.lean:37`, existence of a theta lift at each legal
  level;
- `MultiplicityOneGivesLiftData.lean:39`, multiplicity-one data including
  upward injectivity;
- `CovolXOfSteps.lean:16`, the covolume bound assembled from lift bounds.

This ordering matters: injective/nonzero legal stages first, valuation gain
second, determinant/covolume aggregation last.  Valuation gain cannot replace
stage survival.

## 6. Integral prefix return

`New/UpperBound/Seesaw/SeesawIdentity.lean:619` proves, for a unit `c`,

```text
lowerChain(theta, Poincare(phi)) = c * compositeLift(theta, Psi, phi).
```

This is an exact analytic/automorphic return identity and the scalar is
nonzero.  It is not an integral prefix retraction.  In particular:

- it relates the full lower and upper chains, not every prefix;
- it is over complex form spaces, not a based integral lattice map;
- it does not by itself prove `compositeLift(phi) != 0`;
- it supplies no rank-two bottom return for the current Schanuel exterior
  packet.

For Schanuel, the missing statement must be stronger: compatible integral
maps `R_j` for relevant prefixes with controlled determinant/index and with
nonzero action on the same surviving exterior class.  A rank-one terminal
functional cannot close a rank-two exterior class because its second
exterior power is zero.  The checker verifies this elementary obstruction.

## 7. Transfer classification

### RH-specific structure

- definite unitary theta correspondences and their first-occurrence range;
- automorphic multiplicity one, Howe/Rallis identities and Bessel/Poincare
  models;
- Hecke twists, Selmer projection denominators and L-value ratios;
- the particular prime sums, jet weights and unitary-space seesaw.

These cannot be renamed into Schanuel data.

### Transferable proof template

1. Build a chain of distinct stages and name the actual successive
   quotients.
2. Prove survival/injectivity before counting any arithmetic gain.
3. Put valuation gain, colength, denominator and rounding terms in one
   signed ledger.
4. Preserve saturation indices exactly once.
5. Factor the global Gram determinant into stage determinants.
6. Close the same object by an exact return identity; separately prove that
   the returned class is nonzero.

### Currently non-transferable conclusion

There is no constructed functor from the RH automorphic chain to the actual
Schanuel T4/Gamma/T2 objects, no label-preserving map between their top and
bottom packets, and no proof that the proposed theta levels create distinct
post-saturation Smith factors there.  Therefore the RH method is a concrete
design specification for the next Schanuel lemma, not a proof of it.

## 8. Executable audit

Run:

```powershell
python computations/check_rh_iterated_theta_smith_return_transfer.py
```

The program uses only the Python standard library and streams small source
files.  It checks the named Lean anchors and exact integer models of repeated
scalar divisibility, independent Smith blocks, saturation-index loss, and the
rank-one exterior-return obstruction.

