# T2 central transversality: 2-adic frontier

## Outcome

The all-parameter central transversality statement has not been proved or
refuted.  No legal integer parameter with

```text
rank(K_B U_B)<2
```

was found.  The new exact observation is arithmetic rather than oriented:
all six homogeneous central Plucker coordinates have odd reduced numerators
through a substantially larger finite window.  This suggests a 2-adic unit
certificate that would survive the real sign changes which invalidated the
old fixed-sign proof.

This report records a precise next lemma and strict finite evidence.  It does
not promote the evidence to an all-B theorem.

## Homogeneous packet

Let `V_B` be the exact, unnormalized pre-defect frame obtained from the top
cap followed by all ordinary local solves, and put

```text
M_B=K_B V_B in Mat_(2 x 4)(Q).
```

For `0<=i<j<4`, let

```text
h_ij(B)=det(M_B[:,{i,j}]).
```

Right multiplication of `V_B` by any invertible graph normalization changes
all six coordinates by the same nonzero determinant.  Therefore

```text
rank(K_B U_B)=2  iff  some h_ij(B) is nonzero.          (2.1)
```

The homogeneous packet avoids assuming that a particular graph chart is
legal.  It is also the correct object for valuations.

## Exact finite 2-adic observation

For every integer `5<=B<=80`, exact rational arithmetic gives

```text
h_ij(B) != 0 for all six pairs (i,j),
numerator(h_ij(B) in lowest terms) is odd for all six pairs.   (3.1)
```

This is stronger than a floating rank check, but it remains finite.  At the
separate exact high point `B=500`, the fixed coordinate `h_01(500)` again has
an odd reduced numerator.  Exact rank-two checks at B=100,150,200,300,500
found no counterexample; their common stabilized real sign packet was

```text
(+,-,+,-,+,+).
```

The real sign packet is diagnostic only.  The useful feature is that an odd
reduced numerator cannot vanish.

## Why this is not already a proof

Writing a nonzero rational in lowest terms always makes its 2-adic leading
coefficient a unit after extracting its valuation.  Thus (3.1) becomes a
proof only after the valuation and leading unit are derived without first
assuming nonvanishing.  The missing statement is:

```text
TwoAdicCentralUnit:
  for every integer B>=5, at least one homogeneous minor h_ij(B) has a
  finite explicitly computed 2-adic valuation and odd leading unit.    (4.1)
```

A sufficient implementation is a fraction-free top-to-defect propagation
with row and column powers of two extracted at every local solve, followed
by a proof that one minimal-valuation determinant term is unique, or that
the sum of all minimal terms is 1 modulo 2.  Because the observed valuations
depend irregularly on the powers of two dividing the color and mode factors,
a proof must retain valuation data; reducing the rational matrices naively
modulo 2 loses the required divisions.

If (4.1) is proved, then (2.1) immediately gives `G_B>0` for every B.  No
real sign invariant, strong approximation, or finite shear selector is then
needed.

## Recurrence search boundary

The six parity-separated sequences were also tested modulo `p=1000003` on
`B=5,...,90`.  Every Ore ansatz

```text
sum_(k=0)^r P_k(B) h_ij(B+2k)=0,
1<=r<=10, deg P_k<=8,
```

having enough rows to be overdetermined had full column rank.  Thus no
candidate of order at most 10 and degree at most 8 was found in this search.
This is a finite template exclusion, not a proof that the sequence is not
holonomic.  It makes a small scalar recurrence less plausible and favors
the fraction-free valuation or full enlarged-state route.

## Structural attempts ruled out

The actual regular step has full-rank coupling across all four natural
coordinate blocks in the raw ten-dimensional state.  Existing exact audits
already prove that:

- the current `2 x 4` packet does not determine the next packet;
- a two-packet quotient transfer fails at B=5;
- fixed real sign cones fail;
- the five-packet state closes only after retaining the full ten-dimensional
  hidden fibre, and its uniform observability is still open.

Therefore a proof of (4.1) must use the distinguished cap-generated orbit
and cannot follow from local defect rank or the current packet alone.

## Exact status

```text
FINITE_ODD_NUMERATOR_WINDOW: B=5..80
B500_FIXED_MINOR_NUMERATOR: ODD
ORDER10_DEGREE8_ORE_SEARCH: NO_CANDIDATE
TWO_ADIC_ALLB_UNIT: NOT_PROVED
ALLB_CENTRAL_TRANSVERSALITY: OPEN
EXACT_COUNTEREXAMPLE: NOT_FOUND
UNCONDITIONAL_HERMITE_BEZOUT_SELECTOR: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Fast exact audit:

```powershell
python computations/check_t2_central_transversality_2adic_frontier.py
```

Deeper recurrence audit and high-point check:

```powershell
python computations/check_t2_central_transversality_2adic_frontier.py --deep --high
```
