# RH full-corpus semantic census, batch 12: exchange and peak separation

Date: 2026-11-26

## Scope

This batch reads the four remaining modules in
`src/New/OneLift/ComparisonOperator`:

```text
OneExchange.lean             566
ProductsSpan.lean            911
ThetaKernelEstimates.lean   1054
ThreeExchanges.lean         1026
```

The batch contains 3,557 physical UTF-8/LF lines.  Cumulative coverage is
`75/803` modules and `44,247/477,124` lines, so `full_census=false`.  This
finishes this directory, not the full corpus, and proves neither Gate I nor
Schanuel.

## 1. Exchange preserves a finite concrete test family

`OneExchange.lean` unfolds a class sum at full level to a class sum at a row
stabilizer.  For an invariant datum the row-stabilizer condition makes the
datum a product, and `integrable_and_mul_stdClassSum_eq_integral_mul` converts
the matched exchange into an exact integral identity.  This retains the
finite congruence datum rather than replacing it by an abstract functional.

`ThreeExchanges.lean` applies this mechanism three times.  The first two
exchanges identify a twisted square-kernel class sum with the fixed
holomorphic rapidly decreasing carrier form.  The third identifies a scalar
multiple of the remaining double class sum with one of finitely many
`choiceFn` test functions.  Twist dependence is confined to a number whose
modulus is expressed through a product of Hecke values and conductor powers.

This is not scalar nonvanishing from a formal square: it consumes explicit
matched exchange data, tame characters, stable-range theta kernels and the
carrier form.

## 2. Sparse theta kernels approximate a nonzero peak model

`ThetaKernelEstimates.lean` supplies the analytic engine.  Homogeneous Fock
matrix coefficients decay faster than any prescribed power.  If the Hom
lattice has a sufficiently large first minimum, a finite-datum theta sum is
close to its zero term.  Peaks of the relevant holomorphic forms are kept
away from the cusp, and an isolation inequality compares the value at the
identity with integrals against functions attached to all peaks.

The estimates are quantitative.  They depend on rank, weight gaps, first
minima, operator norms and the large admissible scale.  The proof does not
say that an arbitrary finite integral family is separating.

## 3. Products span by a finite peak-separating family

`ProductsSpan.lean` combines four exact steps:

```text
express carrier integrals as combinations of finitely many choiceFn;
transfer assumed orthogonality to every such combination;
at each peak approximate a fixed bounded F0 with F0(1) != 0;
use the isolation inequality and reproduction formula to force F0(1)=0.
```

The contradiction proves
`eq_zero_of_integral_choiceFn_thetaKernelPairing`: a good form orthogonal to
all products of `choiceFn` with complementary theta kernels is zero.  This is
the injectivity input used by the nonvanishing argument in batch 10.

The theorem is restricted to the declared good-form subspace and consumes
principal level, an idempotent image, holomorphic gaps, stable-range rank
inequalities, rapid decay and the explicit finite choice family.

## 4. Transfer contract for Common--Roy

The finite changed-owner square needs an injective same-object analytic
consumer, not only the algebraic equality `j0 g0=j1 g1`.  Batch 12 suggests
the contract `RoyPeakSeparation`:

```text
declare the actual normed Roy endpoint space and its selected subspace;
construct finitely many integral test functionals from the square data;
prove an exact exchange/unfolding identity for those functionals;
construct a nonzero local model near every norm peak;
prove a uniform approximation error strictly below the isolation margin;
prove a reproduction identity spanning the endpoint;
deduce that vanishing of every test pairing forces the endpoint to vanish.
```

The current `Z^24` square supplies the finite algebraic maps and a nonzero
literal path, but no peak space, reproducing kernel, isolation margin or
uniform test family.  Therefore `RoyPeakSeparation` is a concrete analytic
target, not a completed transfer.

## 5. Supplier boundary

```text
RH ROW-STABILIZER EXCHANGE/UNFOLDING                     CLOSED
RH THREE-EXCHANGE FINITE CHOICE FAMILY                   CLOSED
RH SPARSE-THETA PEAK APPROXIMATION                       CLOSED
RH PRODUCTS-SPAN INJECTIVITY ON GOOD FORMS               CLOSED
COMMONROY RoyPeakSeparation                              OPEN
COMMONROY SAME-OBJECT ANALYTIC INJECTIVITY               OPEN
G1 / CRC-1 / GATE I / SCHANUEL                           OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_peak_separation_census_batch12.py
```
