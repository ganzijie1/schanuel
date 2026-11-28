# Adjacent Laplace reversal target

## 1. One inclusion is formal

Let `M` be the orbit--jet matrix, let `B` be obtained by deleting its
constant row, and let `R=rank(M)=rank(B)+1` on the relevant stratum. Every
entry of `M` is linear in the coefficient variables `p`, whose homogeneous
maximal ideal is `m`.

Expanding an `R`-minor of `M` along the constant row gives

```text
I_R(M) subset m I_(R-1)(B).                            (1)
```

This requires no Hankel hypothesis. Consequently the adjacent
integral-closure target is reduced to the reverse statement

```text
m I_(R-1)(B) subset overline(I_R(M)).                   (2)
```

Equivalently, every divisorial valuation must satisfy the reverse of the
automatic Laplace inequality. Proving actual ideal containment in (2) would
be stronger and would give coefficient-prime strictness without a cutoff
loss.

## 2. Exact base case

For the quadratic-curve model with additive bound `A=1`, three orbit nodes,
two jets per node, and multipliers `{1,V}`, the matrices have shapes

```text
M: 4 x 12,      B: 3 x 12.
```

Both ideals in (1) are generated in coefficient degree four. Therefore
their equality can be checked by equality of their degree-four vector spaces.
The exact calculation in `computations/adjacent_ideal_span_scan.py` gives

```text
nonzero 4-minors of M                         408
nonzero 3-minors of B                         148
dimension of all quartics in four variables   35
rank of span I_4(M)                            22
rank of span m I_3(B)                          22
rank of the joint span                         22
```

Hence

```text
I_4(M) = m I_3(B)                              (3)
```

exactly in the first nontrivial case. This is stronger than all previous
DVR arc tests at `A=1`.

## 3. What the Hankel literature does and does not supply

Nam's primary-decomposition theorem describes products of extended-Hankel
determinantal ideals through symbolic powers and chain functions. Jafari's
Sagbi theorem proves product-compatible initial ideals only for four close
Hankel cuts; the paper explicitly records failure for more distant cuts.

Thus normality of a generic Hankel multi-Rees algebra does not by itself
prove (2) after the orbit/curve linear specialization. A valid use of those
theorems must establish one of the following:

1. the specialized pair in (1) is the image of an allowed close-cut product
   and its chain-valuations survive the specialization; or
2. the orbit derivative relations directly lift every generator of
   `m I_(R-1)(B)` to an `R`-minor combination.

The exact identity (3) favors the second, stronger possibility. The next
test is a modular degree-six span computation at `A=2`, followed by extraction
of a degree-uniform lifting relation rather than enumeration at higher `A`.

## 4. Complete modular `A=2` scan

`computations/adjacent_ideal_modular_a2_scan.py` enumerates every maximal
minor at `A=2` and performs batched row reduction over the prime field of
order `1000003`. It retains only the current reduced basis, so the calculation
does not store the full generator matrix. The result is

```text
nonzero 6-minors of M                         17248
nonzero 5-minors of B                          7245
rank of span I_6(M)                             211
rank of span m I_5(B)                           211
rank of the joint span                          211
```

Thus the two degree-six generator spaces coincide after reduction modulo
`1000003`. This is complete at that prime, not a random sample. It is not by
itself a characteristic-zero proof: rank can drop at a prime. Together with
the exact rational `A=1` identity and the formal inclusion (1), it makes a
uniform reverse-Laplace lifting relation the preferred proof target.

## 5. Flag-ideal identification

The ranks 22 and 211 have an exact combinatorial explanation. Let `J_d` be
the ideal of coefficient variables of additive degree greater than `d` and
put `R=2A+2`. Determinantal rank defect gives the formal upper bound

```text
I_R(M) subset m I_(R-1)(B)
         subset m^R intersect intersection_d J_d^(2(A-d)).
```

The degree-`R` part of the right side has dimension 22 at `A=1` and 211 at
`A=2`, exactly the computed span ranks. The proof target is therefore a
uniform leading-minor basis for this nested-tail polymatroidal ideal. See
`NESTED-TAIL-POLYMATROID-TARGET.md`.

The exact `A=1` comparison also shows why rank alone is insufficient. Two
nodes give full row rank but only an 18-dimensional full-minor span, versus
the 22-dimensional boundary-product span. Three nodes give 22 on both sides.
The uniform proof must therefore establish exterior-power observability, not
just pointwise observability.
