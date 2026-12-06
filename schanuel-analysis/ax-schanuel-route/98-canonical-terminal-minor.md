# Arithmetic of the canonical terminal minor

## 1. A basis-independent square certificate

At the last nonsaturated order `T_L`, take every central-interval row from
note 94 at orders `q<T_L`.  Their number is `G_L(T_L)`.  Append a consecutive
window of

```text
c_L=M^2-G_L(T_L)                                  (1.1)
```

rows at order `T_L`.  This gives an `M^2` by `M^2` square submatrix of the
original coefficient matrix.  Multiply each row of order `q` by `q!`; the
result is integral because every coefficient in the Stirling formula has
denominator dividing `q!`.

This determinant avoids the arbitrary denominators introduced by choosing a
row-reduced basis of the terminal kernel.  The finite binomial frequency
transform of note 97 is unitriangular, so it changes the determinant only by
a sign.

## 2. Exact first two determinants

### PROPOSITION 2.1 -- CANONICAL TERMINAL MINORS FOR `L=1,2`

For `L=1`, the window `[-4,4]` gives a positive determinant

```text
2^47 3^11 5^7.                                    (2.1)
```

The adjacent window `[-3,5]` gives determinant zero.

For `L=2`, the window `[-12,4]` gives a positive 791-decimal-digit
determinant.  Its factorization contains

```text
2^974 3^387 5^79 7^56 11^61 13^36
17 * 113 * 151 * 191                              (2.2)
```

and, after removing every prime factor at most `200`, a nontrivial
99-decimal-digit residual factor remains.  The adjacent window `[-13,3]`
has determinant zero.

### Proof

`tools/analyze-terminal-full-minor.py` constructs the exact rational matrix,
selects the rows above, performs the factorial scaling with exact divisibility
checks, and computes the integer determinant with FLINT.  Trial division is
used only to describe the arithmetic of the nonzero determinant; nonvanishing
itself is an exact integer calculation.

## 3. Consequence for the spectral proof

At `L=2`, all grid differences are at most `4` and all row factorials are at
most `14!`.  Hence the primes `113,151,191`, and the residual factor cannot
come from a formula consisting only of factorials and ordinary grid
Vandermonde differences.  The simple product version of
`PARITY-SPLIT-TERMINAL-WRONSKIAN` is therefore ruled out for the canonical
minor.

The positive determinant is instead consistent with the
`CONFLUENT-BESSEL-NETWORK` target of note 97: an LGV determinant is a sum of
weights of nonintersecting path families and can have large prime factors
after specializing the integer edge weights.  The proof should establish
positivity or a unique lowest monomial of that sum, not seek a complete
closed factorization.

## 4. The consecutive-window extrapolation fails

The first two exact cases suggested the following extrapolation: if
`D_L^0,D_L^1` are the two factorial-scaled maximal minors beginning at the
left endpoint of the predicted central interval and one step to its right,
then one might have

```text
{D_L^0,D_L^1}={0, positive integer}               (4.1)
```

after the parity-compatible orientation is fixed.  This matches every exact
or modular case through `L=4`, but it is false in general.  The Krawtchouk
trace theorem of note 99 gives parity quotas `58/56` at `L=6`, whereas any
length-114 consecutive window has `57/57` rows.  Both determinants in (4.1)
must therefore vanish.

The corrected target is `KRAWTCHOUK-COMB-POSITIVITY` in note 99: select the
required number of even and odd terminal rows from a base whose parity agrees
with the dominant Krawtchouk eigenspace, rather than force them into one
consecutive interval.  Merely taking each parity as far left as possible is
also false: for `L=2` that row set has determinant zero.
