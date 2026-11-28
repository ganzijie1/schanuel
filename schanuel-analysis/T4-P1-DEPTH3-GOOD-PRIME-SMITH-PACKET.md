# T4 punctured-line depth-three good-prime Smith packet

## 0. Result

For the path from tangential zero to `1/3` on
`P1-{0,1,infinity}`, retain all ordered words of length at most three in the
two-letter alphabet.  At every prime `p>=5`, the integral Frobenius path gives
the exact Smith profile

    (1, p,p, p^2,p^2,p^2,p^2,
        p^3,p^3,p^3,p^3,p^3,p^3,p^3,p^3).

Equivalently, the multiplicities by weight are

    weight 0: 1,
    weight 1: 2,
    weight 2: 4,
    weight 3: 8.

This supplies an integral good-prime arithmetic carrier for the
double-trilogarithm packet.  It does not supply a positive F/V surplus or a
strict transcendence terminal.

## 1. Why the full word packet is used

Let `T_<=3` be the truncated tensor algebra on the two logarithmic one-forms.
Its word basis has size

    1+2+4+8=15.

Chen concatenation is deconcatenation on word coefficients.  Translation by
a fixed integral path is therefore represented on this basis by an integral
unitriangular matrix.  No BCH, Eulerian-idempotent or Lyndon denominator is
needed.

The six-dimensional free step-three group has graded Lie multiplicities
`1,2,1,2` after adjoining the affine constant.  Passing directly to those
coordinates can introduce denominators `2` and `3` or nonlinear products of
lower coordinates.  They are units for `p>=5`, but the full word packet is
the cleaner integral source of truth.

## 2. Integral Frobenius factorization

Chatzistamatiou's Theorem 4.3 constructs an integral Frobenius-invariant
tensor path for the relevant good, bad and tangential fibre functors on
`P1`.  The construction is on the whole unipotent category; it is not
restricted to depth two.  Proposition 4.5 identifies it with the
Besser/Coleman Frobenius path.

On ordered words, the graded Frobenius dilation is

    D_p = diag(p^|w|)_(|w|<=3).

The endpoint and basepoint correction paths act by integral left and right
translations.  Hence the actual torsor Frobenius matrix factors as

    F_p = U_L D_p U_R,

where `U_L,U_R` are integral unitriangular, hence unimodular over `Z_p`.
Smith factors are invariant under such left and right multiplication, so
`F_p` has exactly the displayed profile.

The same argument works at every finite word depth `d`, with `p^n` repeated
`2^n` times.  Only depth three is asserted here because it is the current
trilogarithmic candidate.

## 3. Relation to the double-trilogarithm quotient

The two degree-three free-Lie label directions are detected by the iterated
cobrackets of `{1/3}_3` and `{2/3}_3`.  They are obtained from the integral
word packet by quotienting decomposable shuffle products.  For `p>=5`, all
degree-at-most-three symmetrizer denominators are units, so the rational
free-Lie projection is compatible with a `Z_p` direct summand.

This establishes a good-prime integral carrier and the expected weight-three
valuation.  It does not establish that the projected two-row nonlinear
terminal has a normalized gain greater than its support cost.  Nor does it
turn motivic nonvanishing into complex-period algebraic independence.

## 4. Scope

Closed here:

- ordered depth-three path integrality for every `p>=5`;
- exact full-word Frobenius Smith factors;
- absence of a new denominator at good primes when passing to degree-three
  Lie directions.

Still open:

- compatible integral lattices at `p=2,3`;
- exact nonlinear support/height normalization of the double-trilog packet;
- a positive post-return `gain-cost` inequality;
- attachment to the theta/Roy smallness object;
- complex-period transcendence.

## 5. Sources

- A. Chatzistamatiou, *On integrality of p-adic iterated integrals*,
  Theorem 4.3 and Proposition 4.5:
  https://arxiv.org/abs/1501.05760

## 6. Machine-readable status

    DEPTH3_ORDERED_WORD_PACKET_RANK: 15
    DEPTH3_WEIGHT_MULTIPLICITIES: (1,2,4,8)
    DEPTH3_GOOD_PRIME_FROBENIUS_SNF: (1,p[2],p^2[4],p^3[8])
    DEPTH3_CORRECTION_TRANSLATIONS_INTEGRAL_FOR_P_GE_5: TRUE
    DEGREE3_LIE_DENOMINATORS_UNITS_FOR_P_GE_5: TRUE
    DOUBLE_TRILOG_GOOD_PRIME_INTEGRAL_CARRIER: CLOSED
    DEPTH3_POST_RETURN_STRICT_GAIN: NOT_OBTAINED
    SCHANUEL_PROVED: FALSE

## 7. Reproduction

Run

    python computations/check_t4_p1_depth3_good_prime_smith.py

The checker constructs exact left and right word-translation matrices from
deconcatenation, verifies unimodularity, and checks the Smith factors for
several integral paths and good primes.
