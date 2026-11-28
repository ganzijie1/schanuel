# RH II4 relative trace/frame: seven-asset package

Date: 2026-11-26

## 1. Status and scope

II4 assembles several independent relative-trace providers into a near-tight
frame estimate.  It does not assert that one global majorant controls the
whole proof.  The provider graph, normalization, qualitative rearrangement,
frame-defect ledger and rank-charge lint are source-reconciled.  Family-rate
leaves, active family/tower binding and compiled/axiom closure remain open.

## 2. Asset 1 and graph A: provider graph

```text
MajPtC(c=1) + CountC(finite Levi) + slab/invariance
  -> OOLintSumC -> {OOIntAllC, AbsConvC}              [QUAL-FINITE]

Conclusion1 --------------------------> off-diagonal hsSq
row main + PSD pair machinery --------> equal-word/diagonal input
large-gap Bessel + row recursion -----> LoopRowS
Siegel--Weil local densities ---------> finite-place main normalization
EnergyFin -> energy_prod -> norm_eq --> real-object restriction
adm7 ---------------------------------> total mass
                     |
                     v
                 linkS_concl
                     |
                     v
LinkS_at(scale, off-diagonal, frame defect, total mass) -> LinkS
```

`linkS_concl` is a synchronous record constructor, not one proof source.  Its
off-diagonal field uses `Conclusion1`, its diagonal field uses `diag_unproj`,
and its total-mass field uses `adm7`.  Main, loop, density and energy have
separate providers and meet only at the frame interface.

## 3. Asset 2 and graph B: object and measure normalization

```text
family/row `(Fm,x,i)` -> `(D,L)` -> words `(u,u')`
  -> `duS`, `Dstar`, `Dall`, `hsSq`, `hsDiagFull`

local Haar measures -> coordinate measures -> Gram-fibre measures
  -> self-dual scalings `(ci,c(v))`, `(ei,e(v))`
  -> ratios `ci/ei`, `c(v)/e(v)`
  -> `(ci/ei) * product_v(c(v)/e(v)) = 1`
  -> rescaled local-density product = original global integral
```

The product-one equality in `rescale_tprod` is load-bearing: otherwise local
Haar rescaling leaves a global scalar.  Finite-place Euler density and
infinite-place energy are different normalized products with different
consumers.

## 4. Asset 3 and graph C: qualitative-to-quantitative budget

The qualitative chain supplies only Fubini and rearrangement:

```text
MajPtC(c=1) + CountC(M<infinity)
  -> TermsLEC(c*M) -> OOLintSumC
  -> integrability + absolute convergence.
```

`M` may depend on the fixed object and cannot enter a family exponent.  The
quantitative frame contract instead requires

```text
duS(u)*Gam^2/Dstar in [C0^-1,C0]
hsSq(u,u') <= (1+eta0)*duS(u)*duS(u')/Dstar
hsDiagFull(u) <= e0*duS(u)
Dall <= (1+eta1)*Dstar,
```

where `eta0`, `eta1` and `sqrt(e0)` share an eventual decaying threshold.
The square root is essential because a Hilbert--Schmidt energy defect enters
the downstream frame norm.

Provider status must retain two independent types:

| Provider | Purpose | Evidence | Boundary |
|---|---|---|---|
| slab majorant/count | `QUAL-FINITE` | direct theorem | finite-index compiled closure |
| loop | `QUANT-RATE` | transformer | Bessel/local-J/stabilizer family constants |
| Bessel shell | `QUANT-RATE` | proved transformer | one-step and measurability inputs |
| real energy | `QUANT-RATE` | explicit core | convergence and family uniformity |
| local density/Euler | `QUANT-RATE` | source-exact core | active rank/form/measure binding |
| finite covolume | `QUANT-RATE` | source-exact core | adelic consumer integration |

Qualitative finiteness becomes a rate only after all family parameters,
thresholds and charged exponents are bound at the active consumer.

## 5. Asset 4: reusable interfaces and adjacent branches

```text
ProviderCertificate
  purpose    : QUAL_FINITE | QUANT_RATE
  evidence   : INTERFACE | TRANSFORMER | CORE | INSTANTIATED | COMPILED
  objectKey  : exact family/row/word/measure tuple
  output     : named field and bound
  chargeSite : unique owner

RelativeFrameCertificate
  scaleWindow; offDiagonal; frameDefect; totalMass; commonThreshold

MeasureProductCertificate
  localMeasures; productOne; globalLocalIdentity
```

- **II2** may consume frame energy/corank only after identifying its
  trace-dual, Gram and slope object with II4; it may not recharge rank/mass.
- **II3** metric frames and mean-corrected height majorants are not the II4
  trace frame; only an explicit object bridge combines final costs.
- **III2** may consume II4 as one provider of its common row/component
  allowance, while component averaging and descent energy remain III2 costs.

## 6. Asset 5: rank-charge lint and failure certificates

Unique charge sites are:

| Charge | Owner |
|---|---|
| `duS/Dstar` | wordwise `LinkS_at` aggregation |
| pair degree / `duC` | equal-word PSD pair machinery |
| `Kpl^f` and root-discriminant exponent | energy normalization chain |
| local density rescalings | product-one Euler normalization |
| loop row/rank thresholds | `max/sC'/sCl` assembly |

Reject a transfer that: treats `linkS_concl` as one majorant; promotes
`OOLintSumC` or fixed-object `CountC` to a family rate; derives equal-word
main terms from different-word cancellation; charges rank/place/energy twice;
rescales measures without product-one; merges Euler density with energy;
calls a core family-instantiated without active parameter binding; calls an
open-input transformer unconditional; merges II2/II3/III2 frames without an
object bridge; or reports source imports as compiled closure.

## 7. Asset 6: applicability boundary

Provider typing, local one-majorant/many-projections, product-one
normalization, synchronous multi-provider records, square-root energy defect
and unique rank charging are reusable.  Unitary word dimensions,
`Dstar/Dall`, Theorem-B row data, large-gap Bessel inputs, Hermitian densities,
`Kpl`, root-discriminant exponents and the exact `LinkS` scale are specific.

## 8. Asset 7: formalization boundary

`computations/rh_ii4_seven_asset_audit.py` checks direct provider edges,
`LinkS_at` fields, the qualitative dual projection, `c=1`, finite-Levi count,
product-one transport, energy chain, unique charge sites and exact finite
rescaling models.  It does not run Lean or close the family-rate leaves.  It
preserves `II4_LOOP_FAMILY_RATE=OPEN`, `II4_ACTIVE_FAMILY_BINDING=OPEN` and
`II4_COMPILED_CLOSURE=OPEN`.
