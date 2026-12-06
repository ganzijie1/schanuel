# Direct ramified DVR elimination

## 1. Divisibility in the quadratic DVR

Work in

```text
O_P=(Z/3^P Z)[rho]/(rho^2-3).                   (1.1)
```

For `x=a+b rho`, the two possible component valuations have opposite
parity, so no cancellation is possible:

```text
v_rho(x)=min(2 v_3(a), 2 v_3(b)+1).             (1.2)
```

If this value is `2q`, division by `rho^(2q)` sends `(a,b)` to
`(a/3^q,b/3^q)`.  If it is `2q+1`, division by `rho^(2q+1)` sends it to

```text
(b/3^q, a/3^(q+1)).                             (1.3)
```

The result has unit first component.  Its inverse is explicit:

```text
(a+b rho)^(-1)=(a-b rho)/(a^2-3b^2).           (1.4)
```

Thus if `v_rho(y)>=v_rho(x)`, the quotient `y/x` can be computed exactly
modulo the working precision.

## 2. Valuation-pivot elimination

In each column choose a remaining entry of minimum `rho`-valuation as the
pivot.  It divides every entry below it in the DVR.  Subtracting the exact
quotient times the pivot row therefore triangularizes the matrix without
row scaling.  The determinant is the signed product of the pivots.

The implementation additionally checks, before overwriting an eliminated
entry, that

```text
quotient * pivot = entry mod 3^P.                (2.1)
```

This makes loss of precision at a nonunit pivot detectable rather than
silent.

### PRECISION LEMMA

Knowing both components of `a+b rho` modulo `3^P` is equivalent to knowing
the element modulo `rho^(2P)`.  Hence a computed determinant with

```text
v_rho(det)<2P                                   (2.2)
```

is rigorously nonzero.  This is twice the ramified precision visible after
first taking the quadratic norm to `Z_3`; the earlier conservative test
`v_rho(det)<P` unnecessarily discarded half the information.

## 3. Certificates through degree three

The direct algorithm reproduces the norm-matrix certificates:

```text
L=1: sector valuations 2,4;       total 6;
L=2: sector valuations 146,146;   total 292.     (3.1)
```

It then reaches the previously inaccessible degree:

```text
L=3, angular-even, size 392:
 P=800,  available rho precision=1600,
 v_rho(det)=1452, leading unit=1 mod 3;

L=3, angular-odd, size 392:
 P=1200, available rho precision=2400,
 v_rho(det)=1448, leading unit=1 mod 3.          (3.2)
```

Therefore the full `L=3` terminal determinant is nonzero and has

```text
v_rho(det)=2900.                                (3.3)
```

These are exact mixed-characteristic certificates, not finite-field ranks
or equal-characteristic approximations.

## 4. Structural use

The pivot valuations and quotient maps now provide a concrete carry-aware
filtration of the terminal complex.  The all-degree task can be sharpened:

### TARGET PIVOT-STRING FORMULA

Derive the multiset of direct-DVR pivot valuations from the four-state
Koszul--Veronese complex and prove that every pivot string terminates before
precision exhaustion.  A closed formula for the total valuation is useful
but not sufficient; the chain-level formula must also show that no terminal
zero pivot occurs for arbitrary `L`.

The direct eliminator supplies exact data for discovering this formula
without the mixed-characteristic error of the equicharacteristic Cartier
diagnostic.
