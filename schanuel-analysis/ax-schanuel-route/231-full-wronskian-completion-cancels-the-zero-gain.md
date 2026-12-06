# Completing the terminal block to a full Wronskian cancels the zero gain

## 1. The tempting completion

Use the notation of note 229.  Let `F` be the full trajectory coefficient
space of dimension

```text
R=(U+1)(2V+1)^m,                                           (1.1)
```

and let `M subset F` be the terminal image of rank `r=(1-o(1))R`.  Every
function in `M` has Taylor rows `0,...,T-1` equal to zero.  Complete a basis
of `M` by `q=R-r` columns to a basis of `F` and form the full confluent
Wronskian using rows

```text
0,1,...,R-1.                                               (1.2)
```

The full determinant has the explicit factorial/discriminant saturation of
note 176, so it is natural to hope that the zero gain of the `M` columns
survives in this determinant.

### THEOREM 1.1 -- FULL-COMPLETION CANCELLATION

The full Wronskian does not retain an additional analytic gain from the
order-`T` zeros of `M`.

### Proof

Expand the determinant by the `r` columns from `M`.  Since their first `T`
rows vanish, a nonzero term assigns them a set

```text
S={S_1<...<S_r} subset {T,...,R-1}.                         (1.3)
```

The complementary columns receive the complementary row set `S^c`.
For every term,

```text
sum_(i in S)i+sum_(j in S^c)j=R(R-1)/2.                    (1.4)
```

In a common-radius Cauchy estimate, the radial power is therefore always
`R(R-1)/2`, exactly the power already present in the ordinary full
Wronskian.  Moving the high rows to the zero columns moves the low rows to
the completing columns and changes no total exponent.  The explicit
Wronskian slope identity in note 176 is precisely (1.4) in determinant-line
form. QED.

Thus abundance of the terminal image is necessary but does not by itself
turn the full determinant saturation into a contradiction.

## 2. What a valid partial determinant must retain

For a pivot set `S` as in (1.3), the terminal minor alone has analytic
power

```text
sum_(i in S)i,                                              (2.1)
```

and hence the desired gain

```text
sum_(i in S) i log(i/V)                                    (2.2)
```

after divided-power normalization.  Unlike the full Wronskian, its
arithmetic content is a partial confluent Vandermonde/Plucker ideal.  The
full determinant formula determines only the product with the complementary
minor; it gives no maximum-slope bound for the terminal factor separately.

### TARGET 2.1 -- PARTIAL CONFLUENT PLUCKER SATURATION

For every terminal image `M` supplied by Theorem 4.1 of note 229, find a
nonzero pivot set `S` and prove that the primitive terminal Plucker
coordinate has height

```text
o(sum_(i in S)i log(i/V)).                                  (2.3)
```

The estimate must be stable under the global jet-kernel lattice and the
fixed all-arity normal divisor of note 228.

This is exactly Target 4.2 of note 229.  It is a partial-minor statement;
neither the total Wronskian determinant nor its alternating determinant
line implies it.

## 3. Relation to the rank-two solution

In rank two, notes 193--195 and 221 solve the analogous partial-minor
problem by identifying the terminal quotient with a consecutive scalar
Jacobi band.  The explicit Jacobi Smith factors control every primary
quotient, not merely their product.

For the high-envelope all-arity block, an appropriate replacement would be
one of:

1. a multivariate/block-Jacobi Smith theorem for the terminal Plucker flag;
2. a determinantal-ideal formula for partial confluent Vandermonde matrices;
3. a slope inequality showing that all but `o(R)` quotients of the saturated
   radial jet flag have height `o(i log(i/V))`.

Any argument using only the full determinant necessarily loses the zero
gain by Theorem 1.1.

