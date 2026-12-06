# The height cost of lifting a Frobenius syzygy

## 1. The universal rank-one test

Take the characteristic-zero line

```text
W: Y=X+1.
```

Modulo a prime `p`, Frobenius gives the additional-looking relation

```text
Y^p-X^p-1=0.
```

In characteristic zero, restriction to `W` gives

```text
(X+1)^p-X^p-1
 = p F_p(X),
```

where

```text
F_p(X)=sum_(j=1)^(p-1) (binom(p,j)/p) X^j
```

is a nonzero polynomial with integer coefficients.

This is the simplest possible lift of a Cartier/Frobenius module relation.
It has genuine p-adic divisibility and does not lie in the
characteristic-zero ideal of `W`.

## 2. Exact height comparison

### THEOREM 2.1 (one-step Frobenius lift is height-supercritical)

For prime `p`, the logarithmic coefficient height of `F_p` satisfies

```text
h(F_p)=log max_(1<=j<p) binom(p,j)/p
      =p log 2-(3/2)log p+O(1).
```

The finite-place gain of the undivided relation is only

```text
log p.
```

Consequently

```text
h(F_p)/log p -> infinity.
```

### Proof

The maximum binomial coefficient is the central one. Stirling's formula
gives

```text
max_j binom(p,j)=2^p sqrt(2/(pi p))(1+o(1)).
```

Division by `p` yields the stated height. QED.

The checker

```text
python ax-schanuel-route/tools/check-frobenius-syzygy-height.py
```

computes the exact integral coefficients and the height/gain ratios for a
range of primes.

## 3. Interpretation

The Frobenius p-rank relations in `16` use coefficients from the p-th-power
subfield. When those functional coefficients are converted into a
constant-coefficient characteristic-zero polynomial, the missing mixed
binomial terms appear. Their common factor `p` is the desired finite gain,
but their archimedean size records all subsets of the binomial expansion.

This is a concrete instance of the determinant-conservation principle in
`24`: the arithmetic gain cannot be retained while silently discarding the
comparison height.

### BARRIER FROB-SYZYGY-1

Lifting individual Frobenius-linear syzygies by ordinary binomial or
p-derivation formulas cannot satisfy `RECTANGULAR-KERNEL`; already on the
line `Y=X+1`, its coefficient height is exponentially larger than its
p-adic gain.

## 4. What could improve the balance

The barrier does not exclude all Frobenius-based constructions. It rules out
termwise lifting. A viable construction must exploit at least one of:

1. determinant-level cancellation among many Frobenius relations;
2. a sparse Witt, divided-power, or exterior-power identity whose number of
   archimedean terms grows subexponentially in `p`;
3. an analytic evaluation point where the large binomial coefficients are
   offset by geometric contraction;
4. a multicenter capacity estimate whose gain is of order `p`, not merely
   `log p`;
5. fixed small primes iterated with a denominator ledger better than the
   degree growth.

## 5. Revised rectangular target

Any proposed Cartier kernel lift must first pass the rank-one test:

```text
archimedean height per lifted relation
  < finite divisibility + independent analytic gain.
```

For the ordinary Frobenius binomial lift, the left side is asymptotic to
`p log 2` and the finite term is `log p`. Therefore the required independent
analytic gain must itself be linear in `p` with leading constant exceeding
`log 2`, or the construction must use a different sparse lift.
