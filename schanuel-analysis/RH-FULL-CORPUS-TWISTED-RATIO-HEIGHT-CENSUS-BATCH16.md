# RH full-corpus semantic census, batch 16: twisted-ratio heights

Date: 2026-11-26

## Scope

This batch reads the three remaining modules in `src/New/OneLift/HeckeValues`:

```text
PeriodAtOne.lean          300
TwistedRatio.lean         442
TwistedValueHeights.lean 1091
```

The batch contains 1,833 physical UTF-8/LF lines.  Cumulative coverage is
`85/803` modules and `50,165/477,124` lines.  The HeckeValues directory is
now complete, but `full_census=false`; Gate I and Schanuel remain open.

## 1. The rank-one endpoint has an exact local insertion law

`PeriodAtOne.lean` treats the determinant theta period needed at the endpoint
`z=1`.  It unfolds the period into explicit residue-matrix sums and proves
`detPeriod_insert`: adjoining one prime to the modulus multiplies the period
by the corresponding finite Hecke polynomial

```text
product_(l<rank) (1-q^l X).
```

Thus endpoint local factors are tracked exactly rather than absorbed into an
unspecified nonzero constant.

## 2. Twisted ratios use one positive algebraic part

`TwistedRatio.lean` proves the normalized algebraic part of the character
lift is positive and is one nonzero twist-independent constant times the
appropriate Hecke `L`-value.  Consequently the twisted/untwisted ratio is the
ratio of two values of the same integral algebraic part.  The ratio is real
and nonzero, and products of critical values factor into explicit conductor
powers and squared ratios.

This is stronger than separate nonvanishing of numerator and denominator:
it places both values in one integral/Galois-compatible family.

## 3. Test forms turn divisibility into a height saving

`TwistedValueHeights.lean` constructs an actual test form from four block
class sums.  It is integral at the selected prime and orthogonal to the false
lifts.  Its pairing with the main character lift has a controlled small
valuation, using an injective test column and explicit kernel evaluation.

Combining this lower pairing, the projection denominator, integrality of the
algebraic part and its archimedean bound gives `heightLe_inv_ratio`.  The
bound has the form

```text
denominator cost - directionAmount,
```

where `directionAmount` is the guaranteed valuation/divisibility contributed
by the selected jets.  The final theorem
`heightLe_inv_heckeValueProd_div` assembles the three exchange ratios.

The subtraction is the useful mechanism: a height estimate without a
strict direction surplus does not advance the transcendence exponent.

## 4. Transfer to Common--Roy

The corresponding contract is `RoyTwistedRatioHeight`:

```text
construct a regular family of label-sensitive twists;
identify twisted/untwisted scalar values inside one integral measure line;
give exact local insertion factors at every endpoint;
construct an integral false-relation-orthogonal test vector on the Z^24 endpoint;
prove a pairing valuation with a direction surplus;
combine it with the positive comparison projection denominator;
deduce a uniform inverse-ratio height bound below the Roy smallness exponent.
```

The finite comparison operator supplies a denominator and selected quotient,
but no regular twist family, exact local character factors or positive
`directionAmount`.  Therefore it cannot yet yield the subcritical height
needed by Gate I.

## 5. Supplier boundary

```text
RH EXACT ENDPOINT LOCAL INSERTION FACTOR                  CLOSED
RH TWISTED RATIO REAL AND NONZERO                         CLOSED
RH INTEGRAL TEST FORM WITH CONTROLLED PAIRING             CLOSED
RH INVERSE-RATIO HEIGHT WITH DIRECTION SAVING             CLOSED
COMMONROY RoyTwistedRatioHeight                           OPEN
COMMONROY REGULAR LABEL TWISTS / DIRECTION SURPLUS        OPEN
G1 / CRC-1 / GATE I / SCHANUEL                            OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_twisted_ratio_height_census_batch16.py
```
