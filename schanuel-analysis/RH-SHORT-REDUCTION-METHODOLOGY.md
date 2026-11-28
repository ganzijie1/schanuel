# Short RH proof: reduction, lattices and final comparison

Date: 2026-11-26

## 1. Coverage and verdict

This package covers all 17 modules in `New/Reduction`.  The final reduction is
not merely an analytic tail.  It contains five reusable proof mechanisms:

1. engineer an extremely separated family of scales and arithmetic places;
2. split the proof into “short” vectors and “enough” independent images;
3. allow a different arithmetic twist at each finite prime while retaining one
   common untwisted Gram determinant;
4. cancel a common main amount between an upper and a lower covolume bound;
5. convert the resulting one-sided prime estimate into zero exclusion by
   positivity of polar residues.

All 17 modules lie in the transitive import closure of the final theorem.

## 2. Complete module classification

| module | role in the proof |
|---|---|
| `Data/FieldsAndPlaces` | fixed modulus, CM field, infinite places and roots of unity |
| `Data/AdmissibleData` | one typed record containing every scale, place, weight and prime sum |
| `Data/Magnitudes` | compositional logarithmic-bound calculus and scale inequalities |
| `Data/Existence` | simultaneous existence of all engineered arithmetic parameters |
| `Data/LevelAndTwists` | levels, weights, tame twists and `m`-fold twists |
| `Data/Sizes` | quantitative hierarchy, including `x <= m^2 <= 4x` |
| `Lattices/Colength` | finite-index and relative-length calculus |
| `Lattices/Heights` | adelic height algebra and product formula |
| `Lattices/TwistedLattice` | place-dependent twists with one common determinant owner |
| `PrimeSums` | main amount, prime-divisibility sum and exact remainder identity |
| `IntegralTargetForms` | target forms as the literal twisted lattice consumed downstream |
| `ShortAndEnough` | Theorem A: short spanning and index; Theorem B: enough images |
| `MainInequality` | upper/lower covolume comparison and cancellation of the main amount |
| `Zeros/PrimeError` | weighted prime remainder and its polar transform |
| `Zeros/PrimeNumberTheorem` | large-cutoff control of auxiliary remainders |
| `Zeros/Criterion` | one-sided bound plus residue positivity excludes zeros |
| `OneSidedBound` | square-root saving, real-variable interpolation and GRH conclusion |

## 3. Exact proof spine

Theorem A(a), `Data.span_short_integralRamified_eq_top`, says the integral
source vectors whose lifted norms satisfy

```text
log norm^2 <= mainAmount - m * totalRemainder + f*a*log(b)^4
```

span the source.  The negative term is the accumulated multiplicity gain.
Theorem A(b), `Data.indexLe_normalizedPoincare`, charges the integral index of
a family of images by

```text
#translates * dim(source) * 2*errorUnit.
```

Theorem B, `Data.enough_forms`, finds few translates whose images span at
least `(1-4/b^2)` of the target dimension.  These two assertions produce a
large independent family with simultaneous norm and index bounds.

The lower bound comes from `TwistedLattice.covolume_add_index_nonneg`.  For a
fixed independent family `y,z`, it allows a separately chosen allowed twist
`theta(iota)` at every finite place.  If the twisted `z` are integral, the
untwisted `z` are short, the scalar denominators and volume ratios have bounded
adelic height, and every lift is injective, then

```text
0 <= covolume + 2*index
     + n'*(short_archimedean_cost + scalar_denominator_cost)
     + volume_ratio_cost.                                  (3.1)
```

The proof factors one common untwisted Gram determinant at each place and
applies the product formula.  Thus local twists may vary; the global owner does
not.

`star_inequality` compares (3.1) with the Hadamard upper bound.  The common
`mainAmount` cancels and gives

```text
m * totalRemainder <= f * a * log(b)^5.                    (3.2)
```

Since `m_sq_mem_Icc` proves `x <= m^2 <= 4x`, division by `m` produces the
square-root gain.  `Data.primeRemainder_le` uses the exact identity for
`totalRemainder` and obtains

```text
R_q0(x) <= phi(q0)*log(b)^6/m + |R_q0(x1)| + log(b)*|R_1(x1)|.
```

The prime number theorem controls the two large-cutoff terms.  The final
one-sided estimate is `R_q0(x) <= x^(-1/2+epsilon)`.

Finally, `LFunction_ne_zero_of_primeRemainder_le` chooses a quadratic twist
with no competing zeros in a bounded rectangle.  The polar residue of the
remainder becomes a nonnegative sum of analytic zero orders.  Landau-type
positivity forces that residue, hence every target zero order, to vanish.

## 4. New reusable tools

### 4.1 Twist-per-prime, one-owner principle

A global Diophantine argument need not construct one auxiliary twist that is
simultaneously integral at every prime.  It may choose `theta_v` independently
at each finite place, provided all choices factor the same nonzero untwisted
Gram object and the family of volume ratios has bounded global height.

This is stronger and more flexible than a single-object local-divisibility
requirement.  It does not relax the need for one common underlying endpoint,
literal basis data, injectivity, or a controlled comparison back to that
endpoint.

### 4.2 Short-and-enough separation

The proof separates two logically different tasks:

```text
SHORT: every source direction is spanned by vectors with a strong size bound;
ENOUGH: few translated source images occupy almost all target dimensions.
```

Neither statement alone gives a determinant inequality.  Their separation is
useful for Schanuel because the auxiliary-polynomial smallness and the actual
orbit transversality can be attacked by different methods.

### 4.3 Main-term cancellation as design criterion

The large positive main amount is not estimated away.  The upper and lower
Gram inequalities are normalized so that it appears with the same owner and
cancels exactly.  A Schanuel construction should therefore seek a common
determinant potential rather than independently optimizing upper and lower
bounds.

### 4.4 Compositional magnitude calculus

`Data.HasLogBound` makes scale bookkeeping an output of the expression tree:
products add logarithmic exponents, sums take maxima plus a controlled error,
and final comparisons reduce to linear inequalities among the chosen log
scales.  This is a proof-engineering tool that can replace informal `O(.)`
propagation in the Common--Roy height ledger.

## 5. Schanuel migration

The direct analogue of the twisted-lattice theorem would fix the actual
Schanuel endpoint space `V_N`, its literal integral lattice and a common
nonzero determinant line.  For each finite place `v`, it would then select a
theta/Hasse lift `L_(v,N)` adapted to that place.  The required fields are:

```text
SR-AT1 common actual endpoint and integral lattice;
SR-AT2 one fixed independent family y_N,z_N;
SR-AT3 an allowed place-dependent lift L_(v,N);
SR-AT4 injectivity/nonvanishing of every selected lift;
SR-AT5 v-integrality after a scalar gamma_(v,N);
SR-AT6 uniform archimedean shortness of the untwisted family;
SR-AT7 global height bounds for gamma_(v,N)^(-2) and det(L_1)/det(L_v);
SR-AT8 a net-negative Common--Roy consumer after index and covolume costs.
```

`SR-AT1` is downstream of CRC-1.  `SR-AT4` contains the current central and
bottom actual-orbit nonvanishing gates.  The RH theorem therefore offers a
strictly more flexible local-to-global architecture, but does not by itself
close those gates.

The one-sided polar-zero criterion is specific to the RH analytic consumer.
For Schanuel it is replaced by the algebraic product formula: a nonzero
algebraic determinant cannot have total logarithmic size strictly negative.

## 6. Current conclusion

The reduction layer contributes a concrete new Schanuel strategy:

```text
one actual endpoint
  + different theta/Hasse choices at different finite primes
  + one common untwisted Gram determinant
  + controlled volume-ratio heights
  -> one global product-formula contradiction.
```

This may remove an unnecessary “one twist works everywhere” requirement.  It
does not remove CRC-1, actual nonvanishing, or the need for a strict net gain.
Schanuel remains open.

