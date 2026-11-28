# T4 actual endpoint: primitive-constant rank-one certificate

Date: 2026-11-26

## 1. Verdict

Let

```text
M=Phi_actual : Z^1164 -> Z^144
```

be the literal endpoint of
`T4-ACTUAL-LABELLED-MULTIGENERATOR-FOUR-FACE-ENDPOINT.md`.  Take the
primitive constant to be

```text
E=e_(K-constant) tensor e_(t,j,r)=(0,0,0).
```

Then the same matrix has the exact certificate

```text
rank ker_Q(M)                                      = 1022,
rank M^(-1)(Q E)                                   = 1023,
rank_Q(M^(-1)(Q E)/ker_Q(M))                       = 1,
im(M) intersect Z E                               = 3 Z E,
Delta_142(M)/Delta_141(M with the E-row deleted)   = 3.       (1.1)
```

Thus the finite actual-labelled object does contain a genuine rank-one
primitive-constant quotient, with positive generator `a=3`.  The free rank
two in `coker(M)` is not an obstruction: its two rational functionals both
annihilate `E`.

The earlier order-three *consumer* is exactly the right constant consumer.
The earlier distinguished order-three *class* `v`, however, is not the
constant class.  The minimal correction is to replace `v` by `E` and replace
its one-column lift by the explicit six-column lift below.  This repairs the
finite CRC-2/CRC-3/finite-place part of CRC-7 on this object; it does not
provide Roy smallness or the T2 metric and does not close Gate I.

## 2. Visible integral Schur complement

Write the endpoint in its actual degree-one order.  The checker verifies the
literal identity

```text
M = [ I_9 tensor a1 | d_K tensor I_16 ],             (2.1)
```

where `a1:Z^108->Z^16` is the evaluated conormal production endpoint and
`d_K:Z^12->Z^9` is the complete four-face differential.  The constant row
of `d_K` is zero.  Its other eight rows contain distinct unit pivots.
Consequently `d_K tensor I_16` supplies a visible rank-128 unit block.
Integral row and column elimination leaves

```text
Schur_E(M)=a1.                                       (2.2)
```

Deleting the single row `E` before the same elimination leaves `a1` with
its `(0,0,0)` row deleted.  Their small Smith factors are

```text
a1:                 3 (13 times), 6 (once),
a1 without E-row:   3 (12 times), 6 (once).          (2.3)
```

Hence the already known large Smith list is recovered without repeating a
`144x1164` Smith calculation:

```text
M:                 1^128,3^13,6,
M without E-row:   1^128,3^12,6.                    (2.4)
```

In particular

```text
Delta_142(M)=2*3^14=9565938,
Delta_141(M without E-row)=2*3^13=3188646,
a=Delta_142/Delta_141=3.                             (2.5)
```

This is the required same-matrix Smith/Schur computation, not an abstract
comparison with another presentation.

## 3. Free quotient and the constant line

The two rational left-kernel vectors of `a1` are exactly the coordinate
functionals at

```text
(t,j,r)=(3,0,0), (3,1,0).                            (3.1)
```

Both take value zero on `e_(0,0,0)`.  Therefore adjoining the constant
column does not increase the rank:

```text
rank[a1|e_(0,0,0)]=rank(a1)=14.                      (3.2)
```

The primitive constant is in the rational image even though the full
endpoint has free cokernel rank two.  From the unit Schur block,

```text
rank(M)=128+14=142,
rank(M with E-row deleted)=128+13=141.               (3.3)
```

Since the source rank is 1164, (3.3) gives the kernel and preimage ranks in
(1.1), and hence the exact rational rank-one quotient.

## 4. Oriented integral preimage

Order the first six production labels as

```text
(s,m,k)=(0,0,0),(0,0,1),(0,0,2),(0,1,0),(0,1,1),(0,1,2).
```

For the actual `16x18` production matrix `Phi`, the integer vector

```text
x=(1,2,-3,0,-2,2,0,...,0)^T                         (4.1)
```

satisfies

```text
Phi x=e_(0,0,0).                                     (4.2)
```

The first conormal role has coefficient `3`.  Put the six coefficients of
`x` in source columns `0,6,12,18,24,30` of `M`, and put zero in all other
columns.  The resulting explicit vector `z in Z^1164` obeys

```text
M z=3E.                                              (4.3)
```

Let `chi` be the `E`-coordinate reduced modulo 3.  The constant row of the
four-face block is zero and every entry of `a1` is divisible by 3, so

```text
chi M=0,                 chi(E)=1 in Z/3Z.            (4.4)
```

Equations (4.3)--(4.4) prove exactly

```text
im(M) intersect Z E=3 Z E.                           (4.5)
```

Thus `z mod ker(M)` is the oriented generator of the rank-one preimage
quotient and maps to `aE=3E`.

## 5. Relation to the old three-torsion class

The old class was

```text
v=e_(K-constant) tensor Phi[:,0].
```

Its nonzero coordinates are `(0,0,0)` and `(0,1,0)`, both equal to one.
Therefore the old script's first unit witness row is precisely the primitive
constant row, and its consumer is exactly `chi` from (4.4).  So the consumer
does belong to the constant certificate.

But

```text
v-E=e_(K-constant) tensor e_(0,1,0)                  (5.1)
```

is nonzero modulo 3.  Projection to the constant `K` block sends every
boundary into `im(a1) subset 3 Z^16`; hence (5.1) is not a boundary.  Thus

```text
[v] != [E] in coker(M).                              (5.2)
```

The old class is a different three-torsion class detected by the same
functional.  It cannot itself be renamed the primitive constant.  The
replacement `(v, first-role-column)` by `(E,z)` is necessary and sufficient
for the finite constant-line certificate.

## 6. Remaining Gate I boundary

This audit closes, for this one finite endpoint only:

```text
primitive constant identification;
rank-one preimage quotient;
positive integral generator a=3;
same-matrix Smith and Schur ratio;
nontrivial constant consumer at the prime 3.
```

It does not prove that the endpoint is the large Roy/Waldschmidt object for
all cutoffs, does not give full-box Roy smallness, and does not place the
actual T2 weighted Gram and archimedean inverse estimate on this quotient.
It also does not extend the construction to arbitrary relation primes or
higher conormal jets.  Gate I and Schanuel's conjecture remain open.

## 7. Exact checker

Run

```text
python computations/t4_actual_constant_rankone_certificate.py
```

It emits

```text
T4_ACTUAL_CONSTANT_RANKONE_CERTIFICATE=PASS
```

only after checking the literal endpoint block form, the visible unit Schur
block, both small Smith forms, the kernel/preimage ranks, the explicit lift
`Mz=3E`, the constant consumer, and the strict distinction `[v]!=[E]`.
