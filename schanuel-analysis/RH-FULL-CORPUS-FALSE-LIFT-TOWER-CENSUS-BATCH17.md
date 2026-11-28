# RH full-corpus semantic census, batch 17: the false-lift tower

Date: 2026-11-26

## Scope

This batch reads all three modules in `src/New/OneLift/FalseLifts`:

```text
BottomOfTower.lean          1491
HyperbolicPlaneStep.lean     479
PeriodsOfFalseLifts.lean     768
```

The batch contains 2,738 physical UTF-8/LF lines.  Cumulative coverage is
`88/803` modules and `52,903/477,124` lines.  This directory is complete, but
`full_census=false`; Gate I and Schanuel remain open.

## 1. Block-datum vanishing is promoted to all finite data

`BottomOfTower.lean` starts with vanishing only for the block datum and a
fixed harmonic polynomial.  It first treats characteristic functions of
small finite-adelic classes.  If a point has integral block ratio, averaging
the level-group translates identifies its class with a translate of the
block datum.  Otherwise an annihilating row produces integral `rowShear`
elements fixing the point whose sum kills the form.

After factorial-level approximation and finite averaging,
`descentsVanish_of_hyperplaneSumsAnnihilate` concludes that all descents
vanish for every datum vacuum away from the declared places.  The promotion
therefore consumes explicit hyperplane-sum annihilation and local integral
shears; it is not a formal consequence of one kernel value being zero.

## 2. A small-root Hecke equation propagates vanishing up the tower

`HyperbolicPlaneStep.lean` adds adapted hyperbolic planes to the source.
The zero term vanishes by the previous descent hypothesis, the remaining
theta contribution is bounded, and it inherits a Hecke polynomial equation.

The key rigidity lemma `eq_zero_of_heckePolyOp_eq_zero` says a bounded
spherical function killed by a Hecke polynomial at a sufficiently small root
is zero.  This yields `descentsVanish_add_planes`, propagating all-data
descent vanishing one tower step.  Adapted splitting, boundedness, spherical
level and the quantitative root inequality are essential hypotheses.

## 3. Tower vanishing kills the actual periods

`PeriodsOfFalseLifts.lean` iterates the hyperbolic step under the stable-rank
inequality.  It then absorbs the original kernel and varies the datum to turn
the vanishing descents into subgroup-period identities.

`stdClassSum_gramForm_eq_zero` proves the relevant periods of false lifts are
zero.  The rank-one and product-form specializations are the forms consumed
by the character-line and gluing arguments.  Thus the false-lift complement
is justified by period vanishing, not merely named as an orthogonal space.

## 4. Transfer to the Common--Roy invisible kernel

The finite metric correction has a lowering-stable rank-two kernel
`K=<e0+e9,e1+e10>`.  This is presently only a metric-invisible subspace.  The
contract `RoyFalseRelationTower` is:

```text
prove the block test functionals vanish on K;
construct local row-shear/hyperplane annihilators for every nonintegral defect;
promote vanishing to the full finite PeriodFinite test family;
give a lowering/tower propagation step with a quantitative small-root bound;
deduce that every product-endpoint and character-line period vanishes on K;
only then quotient K in RoyComparisonOperator and RoyTwistedRatioHeight.
```

No such row-shear system, small-root equation or all-test period vanishing is
known for the Common--Roy packet.  Therefore the rank-two kernel cannot yet
be interpreted as genuine exponential relations.

## 5. Supplier boundary

```text
RH BLOCK DATUM -> ALL FINITE DATA VANISHING              CLOSED
RH HYPERBOLIC-TOWER DESCENT PROPAGATION                  CLOSED
RH FALSE-LIFT PRODUCT PERIODS VANISH                     CLOSED
COMMONROY RoyFalseRelationTower                          OPEN
COMMONROY METRIC KERNEL = ACTUAL PERIOD KERNEL            OPEN
G1 / CRC-1 / GATE I / SCHANUEL                            OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_false_lift_tower_census_batch17.py
```
