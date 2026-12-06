# 763. A Farey-neighbour chain carries five sixths of the degree scale

> **Arithmetic audit (Note 764).**  The product in this note is the product
> of the two *separate* univariate resultants.  It is not the primitive CRT
> content of the simultaneous double Kummer ideals.  For a Farey edge the
> latter has order only `2^min(n,n')`, so the `5/6` scale below does not enter
> the primitive Hermite determinant without an additional construction.

Cross-time resultants become especially simple on consecutive Farey
fractions. Their aggregate leading exponent has an explicit asymptotic and
is exactly `5/6` of the cusp packet's Kummer-degree sum at leading order.

## 1. Exact resultant on one Farey edge

Let

```text
m/n < m'/n'
```

be consecutive fractions in the Farey sequence of order `H`. Then

```text
m'n-m n'=1.                                                    (1.1)
```

The determinant-one identity forces

```text
gcd(n,n')=gcd(m,m')=1.                                        (1.2)
```

Using Note 762 and the ordering of the two exponents gives

```text
|Res(X^n-2^m,X^(n')-2^(m'))|
 =|2^(m n')-2^(m'n)|=2^(m n'),

|Res(Y^m-3^n,Y^(m')-3^(n'))|
 =3^(m'n)-3^(m n')=2*3^(m n').                               (1.3)
```

Therefore the product of the two cross-time resultants is exactly

```text
2*6^(m n').                                                    (1.4)
```

Here `m/n` is the smaller fraction and `n'` is the denominator of the larger
fraction.

## 2. Cusp Farey chain

Let `F_H(epsilon)` be the increasing list of reduced fractions in
`(0,epsilon)` with denominator at most `H`, and put

```text
E_H(epsilon)=sum_edges m_i n_(i+1).                            (2.1)
```

Internal neighbours in this list are neighbours in the full Farey sequence.
The standard Farey-triangle parametrization identifies their denominator
pairs with

```text
1<=n,n'<=H,
n+n'>H,
gcd(n,n')=1.                                                   (2.2)
```

The edge locations are equidistributed in the fraction coordinate. For
fixed `epsilon`, weighted Farey equidistribution gives

```text
E_H(epsilon)
 ~ (6/pi^2) H^4
    * integral_(x,y in (0,1], x+y>1) xy dxdy
    * integral_0^epsilon r dr.                                 (2.3)
```

The two elementary integrals are

```text
integral_(x+y>1)xy dxdy=5/24,
integral_0^epsilon r dr=epsilon^2/2.
```

Hence

```text
E_H(epsilon)
 ~[5/(8pi^2)] epsilon^2 H^4.                                  (2.4)
```

For shrinking `epsilon`, the same formula is uniform once the main term
dominates the incomplete-Kloosterman boundary error. It is enough for the
present route to choose `H` as a sufficiently high polynomial power of
`epsilon^(-1)`.

## 3. Comparison with the node degree sum

Note 750 gives

```text
sum_(m/n in F_H(epsilon)) mn
 ~[3/(4pi^2)]epsilon^2H^4.                                    (3.1)
```

Dividing (2.4) by (3.1) yields

```text
E_H(epsilon)/sum mn ->5/6.                                    (3.2)
```

Thus a nearest-neighbour resultant chain retains a fixed positive fraction
of the full Kummer-degree scale while using only linearly many inter-time
edges.

## 4. Aggregate finite-place mass

Multiplying (1.4) over the chain gives

```text
log R_chain
 =E_H(epsilon)log 6
  +(number of edges)log 2.                                    (4.1)
```

Since the edge count is `asymp epsilon H^2`, its contribution is lower order
than (2.4) whenever `epsilon H^2` tends to infinity. Therefore

```text
log R_chain
 ~[5 log 6/(8pi^2)]epsilon^2H^4.                              (4.2)
```

This is precisely the favorable degree scale from Note 750, not the naive
height scale `epsilon H^4`.

## 5. What remains before calling it a gain

The resultant chain is the determinant of a full conjugate Chinese-remainder
comparison along adjacent Kummer blocks. To enter Philippon's criterion one
must still show that the actual primitive interpolation minor contains this
chain factor, or a controlled power of it, after:

- imposing trajectory multiplicities;
- selecting the positive real branches;
- dividing the individual branch-projector/discriminant factors;
- applying the two unimodular Newton transforms.

The ECT theorem guarantees nonvanishing of the selected real determinant,
but divisibility by `R_chain` is an integral module statement and is not a
consequence of the real sign alone.

The next exact target is therefore a block-tridiagonal Chinese-remainder
minor whose Smith determinant contains the adjacent resultant product (4.1).

## Machine check

`tools/check_farey_resultant_chain.py` enumerates exact Farey cusp chains,
verifies every neighbour determinant is one, verifies (1.4), and compares
the normalized sums in (2.4) and (3.1).

## Status

- `THEOREM`: every Farey edge carries the exact resultant product (1.4).
- `ASYMPTOTIC`: fixed-window Farey equidistribution gives (2.4), hence the
  exact leading ratio `5/6` in (3.2).
- `UNIFORMITY REQUIREMENT`: a shrinking cusp uses the standard incomplete
  Kloosterman error and requires `H` sufficiently polynomially larger than
  `epsilon^(-1)`.
- `NO-GO BY NOTE 764`: the simultaneous double-ideal CRT cokernel retains
  only the common finite-prime part of the two resultants; on a Farey edge
  its order is `2^min(n,n')`, not the product (1.4).
- `REVISED TARGET`: any usable inter-time construction must prove that its
  integral complex keeps the two univariate resultant channels separate;
  ordinary double-ideal CRT does not.
