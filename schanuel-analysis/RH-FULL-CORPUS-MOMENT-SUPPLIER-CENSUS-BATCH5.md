# RH full-corpus semantic census, batch 5: the second-moment supplier chain

Date: 2026-11-26

## Scope

This batch reads six direct supplier modules of the spanning theorem, totaling
5,302 lines:

```text
New/Spanning/Unfolding/Moments.lean                    1253
New/Spanning/Unfolding/MomentBounds.lean                517
New/Spanning/Unfolding/SquareExpansion.lean             698
New/Spanning/MainTerm/EnergyEstimate.lean               686
New/Spanning/MainTerm/GlobalToLocal.lean                942
New/Spanning/MainTerm/GlobalSieve.lean                 1206
```

Together with batches 2--4, declaration-level coverage is now 38/803 modules
and 17,022/477,124 lines.  Hence `full_census=false`; this report does not
claim completion of the RH corpus, RH, or Schanuel's conjecture.

## 1. Operator blocks are identified before they are estimated

`HasAmplitudeBlocks.hilbertSchmidtNorm_sq_eq_secondMoment` identifies the
squared Hilbert--Schmidt norm of each compressed translate
`P.adjoint * rho(s) * P` with the unfolded second moment at `s`.  This is an
exact block identity, not a norm comparison.  The proof expands in the
coordinate orthonormal basis and only then applies analytic estimates.

The Bessel contribution is separately packaged as `besselTranslate`.  On the
image of the Bessel subgroup it satisfies the exact identities

```text
r(1)=1,   r(st)=r(s)r(t),   r(s)^*=r(s^-1).
```

Thus this part is a genuine unitary representation and Hilbert--Schmidt norm
is invariant under its action.  Equivariance then identifies
`rho(t) * P = P * r(t)` on the same subgroup.  This exact symmetry is the
structural reason that the later averaging argument has a stationary metric.

## 2. The second moment is split by geometric ownership

The full moment is not estimated as one opaque expression.  The supplier
chain first splits the rational terms into the Bessel subgroup and its
complement.  `secondMoment_univ_eq_secondMoment_compl_besselS` is the exact
accounting identity.  The complement is then partitioned by scalar cosets,
open elements, and the vanishing pattern of leading minors.

`secondMoment_compl_besselS_le` bounds the remaining geometric terms, while
`sum_secondMoment_le` reassembles the pieces into the global bound consumed by
`HasAmplitudeBlocks.sum_hilbertSchmidtNorm_sq_le`.  Separately,
`HasAmplitudeBlocks.isNearIsometry_piTensorElem_comp` controls the identity
operator.  Near-isometry and the Hilbert--Schmidt moment therefore have
different suppliers and are combined only at the final selector interface.

## 3. Global-to-local conversion preserves the owner

The main term is converted exactly before positivity is used:

```text
global rational coset amplitude
  = local Kloosterman sum times an explicit scalar
  = scaled local orbital integral.
```

The two exact bridges are
`IsFillingData.cosetAmplitude_eq_kloostermanSum_smul` and
`IsFillingData.scaledOrbitalIntegral_smul_eq_cosetAmplitude`.  Consequently
the local density retains the same rational term, class block, reduction and
character labels as the global operator block.  This is an ownership theorem,
not merely a numerical majorization.

## 4. Positivity enters through a recursive weighted sieve

`GlobalSieve` builds `globalWeight` as a product of local and Archimedean
weights.  The weights are nonnegative and their partial-head sums are bounded
recursively by one-sided Poisson summation.  The theorem `sieve` packages the
final density bound.  `EnergyEstimate.linkSecondMoment_isOpenElement_le` then
uses this positive local kernel to bound the open-cell link second moment.

The reusable pattern is:

```text
exact block owner
  -> exact geometric partition
  -> exact global-to-local identity
  -> nonnegative recursive weights
  -> energy/second-moment bound
  -> near-isometry plus spread selector.
```

This is stronger than applying Cauchy--Schwarz directly to the global matrix:
the local labels remain available for later divisibility and height accounting.

## 5. Transfer boundary for Common--Roy

The RH selector cannot be copied verbatim to the current Roy multiplier
orbit.  Already at `U=0` its eigenvalue moduli are `1,2,...,2^B`, so it has no
fixed positive metric making every multiplier unitary; scalar normalization
does not remove the relative color growth.

The supplier audit sharpens the replacement specification.  A
`RationalWeightedRoyFrame` must provide all of the following on the same
typed owner:

```text
1. an exact rational block identity for every compressed translate;
2. an exact partition into diagonal/owned and off-diagonal defect faces;
3. rational nonnegative local weights and a common rational preconditioner;
4. a weighted second-moment bound and a separate near-isometry bound;
5. compatibility with lowering, valuation, folded-face Smith data and D_N.
```

Arbitrary real whitening is insufficient because it destroys the integral
owner needed by the Smith and localization ledger.  No such Roy frame is
proved here.  This batch identifies the missing supplier architecture; Gate I
and Schanuel remain open.

## Reproduction

```text
python computations/rh_full_corpus_moment_supplier_census_batch5.py
```
