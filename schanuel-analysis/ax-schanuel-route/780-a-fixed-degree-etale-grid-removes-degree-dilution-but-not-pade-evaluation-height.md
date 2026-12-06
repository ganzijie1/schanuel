# 780. A fixed-degree etale grid removes degree dilution but not Pade evaluation height

Note 773 gives algebraic points on a fixed finite circuit cover, with bounded
algebraic degree over the base, height `O(log Q)`, and all archimedean sheets
in compact sets.  This removes the growing-root-degree obstruction in Note
276.  It is natural to ask whether diagonal Pade approximation to the
exponential now produces the missing algebraic normal-function column.

## 1. Algebraic Pade residual at the etale lift

Let `P_N,Q_N` be the integral diagonal Pade polynomials of Note 276, so on a
fixed compact set avoiding the zeros of `Q_N`,

```text
|exp(x)-P_N(x)/Q_N(x)|
 <=exp(-2N log N+O(N)),                                  (1.1)
```

while

```text
deg P_N,deg Q_N <=N,
h(P_N:Q_N)=N log N+O(N).                                (1.2)
```

At an algebraic selected lift `z_Q` from Note 773 put

```text
A_(N,Q)=y(z_Q)-P_N(x(z_Q))/Q_N(x(z_Q)).                  (1.3)
```

This is an algebraic number.  Since `z_Q` is `O(Q^-1)` from the selected
exponential point and the rational approximants have uniformly bounded
derivatives on a slightly smaller compact set,

```text
log |A_(N,Q)|_(selected)
 <=-min(log Q,2N log N)+O(N).                            (1.4)
```

## 2. Exact global height scale

Finite-map functoriality gives

```text
h(x(z_Q))+h(y(z_Q))=O_W(log Q).                          (2.1)
```

The standard height inequality for evaluating a degree-`N` rational
function gives

```text
h(A_(N,Q))
 <=C_W[N log Q+N log N].                                (2.2)
```

The term `N log Q` is the generic/raw denominator scale: if `x(z_Q)` has
denominator of scale `Q`, then a homogeneous degree-`N` evaluation initially
carries denominator scale `Q^N`.  Special numerator--denominator congruences
can reduce the primitive height, but such a reduction is additional
arithmetic content and must be proved; bounded archimedean conjugates alone
do not provide it.

### LEDGER 2.1 -- THE UNSATURATED SINGLE-ROW BOUND IS SUBCRITICAL

For every joint choice of `N,Q -> infinity`, the selected saving in (1.4)
does not dominate the standard unsaturated height estimate (2.2) with a
strict asymptotic margin.  Therefore a proof must establish a primitive
cancellation beyond (2.2).

### Proof

If `log Q<=2N log N`, the saving is at most `log Q+O(N)`, while the height
contains `N log Q`.  If `log Q>=2N log N`, the saving is at most
`2N log N+O(N)`, while `N log Q>=2N^2 log N`.  In either range the ratio of
the available saving to the degree-evaluation term tends to zero as
`N->infinity`.  QED.

This is separate from the algebraic-degree dilution in Note 276: the cover
degree is fixed here, but the available general bound for evaluating a
growing-degree rational function at a growing-height point is still too
expensive.  The calculation is not a lower bound for every specially
cancelled value.

## 3. Repetition does not help without shared saturation

Taking the `T`-th power of (1.3), or a direct sum of `T` independent Pade
rows, multiplies both (1.4) and (2.2) by `T`.  An external theta block is
equally neutral by Notes 428 and 568.

A possible surplus requires a joint determinant with the asymmetric
ledger

```text
selected Pade collision:       T * 2N log N,
primitive global evaluation:   o(TN log N),               (3.1)
```

where the `N log Q` evaluation denominator is paid collectively rather than
once per small row.  This is precisely a saturated same-line statement, not
a consequence of bounded cover degree.

## 4. Interaction with the multilevel cofactor carrier

Note 779 embeds `T+1` arithmetic channel modules in one scalar cofactor
Hasse packet with determinant one.  Therefore it removes channel-allocation
factorials and distance determinants from a candidate joint Pade--theta
matrix.  It does not by itself improve (2.2): conjugating independent Pade
rows through the Hasse carrier remains an integral gauge.

The remaining positive target is now exact.  Construct a nonsplit
Pade--Kummer comparison complex in the primitive cofactor-Hasse basis such
that:

1. its selected complex column is the vector of Pade exponential residuals;
2. its finite differential contains a separated Kummer/theta divisor on the
   same linking line;
3. denominator clearing is performed after the full determinant, with total
   evaluation height strictly smaller than the left side of (3.1); and
4. eliminating the Pade certificate variables leaves the actual circuit
   residual minor rather than an external comparison determinant.

## Status

- `THEOREM`: fixed-degree etale approximation removes the root-degree loss
  of Note 276.
- `BARRIER`: without a separately proved primitive cancellation, one Pade
  residual loses in the standard ledger by the degree-times-centre-height
  term `N log Q`; powers and direct sums remain critical.
- `TARGET`: a joint saturated Pade--Kummer determinant sharing evaluation
  height across `T` small rows.
