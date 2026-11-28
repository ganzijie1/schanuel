# Distributed spectral-selector matrix

## 1. Joint node-jet restriction

Let `N=partial_Z`.  At node `m`, spectral color `j` contributes

```text
2^(mj) exp(m U N) (j+N)^k p_j(V)                       (1)
```

to invariant jet `k`; the harmless common factor `3^j` is omitted.  Thus the
finite Taylor restriction matrix for additive degree at most `A` is

```text
H[(j,r),(m,k)]
 =[N^r] 2^(mj) exp(m U N)(j+N)^k,                      (2)

0<=j<=B, 0<=r<=A, 0<=m<L, 0<=k<K.
```

This matrix records both operations that must be kept together:

- spectral separation through `2^(mj)` and `(j+N)^k`;
- recentering the translated additive argument through `exp(mUN)`.

Deleting the exponential factor would silently divide by the translation
geometry and is not valid on the relation curve.

The target has `(A+1)(B+1)` rows, while the optimized Roy subpacket has
`LK asymp AB` columns.  A dual row selecting `(J,d)` in (2) is exactly a
distributed version of the single-node selector.

## 2. Square charts are local

Exact determinants of minimal square charts include

```text
(A,B,L,K)=(1,1,2,2):  1-2U^2,
(2,1,2,3):           -(U^4-12U^3+12U^2-2)/2.
```

For `(2,2,3,3)`, `(3,2,2,6)`, and `(3,2,3,4)` the determinants also factor
as nonconstant polynomials in `U`.  Hence no one square chart gives a global
constant certificate.  The zero set is a chart artifact, not a failure of
the oversampled packet.

## 3. One extra node removes the common basepoint

Take all columns in lexicographic `(m,k)` order.  In every audited case, the
first nonzero maximal minor and the next nonzero maximal minor already have
gcd one in `Q[U]`:

| `(A,B,L,K)` | first chart | adjacent replacement | gcd |
|---|---|---|---:|
| `(1,1,3,2)` | nodes `0,1`, all jets | replace `(1,1)` by `(2,0)` | `1` |
| `(2,1,3,3)` | nodes `0,1`, all jets | replace `(1,2)` by `(2,0)` | `1` |
| `(2,2,4,3)` | nodes `0,1,2`, all jets | replace `(2,2)` by `(3,0)` | `1` |

Thus a single adjacent block exchange covers the local determinant zero in
these models.  This is direct evidence for a filtered mapping-cone proof of
the distributed selector.

## 4. Why determinant Bezout is still wrong

Applying generic polynomial `gcdex` to the two minors is already expensive.
For `(A,B,L,K)=(2,2,4,3)`, coefficients of the returned Bezout multipliers
are around `10^25`, although the input has tiny integer entries.  Taking
determinants first has discarded the paired Plucker cancellation.

The required proof must therefore perform the adjacent column exchange at
the matrix/module level.  Its primitive ratio should pay:

```text
one K!, one block-Hermite denominator, one orbit-collision factor,
and the O(A log B) selector ratio,
```

not the height of a resultant of two chart determinants.

## 5. Exact next lemma

The remaining statement can be formulated without full flag generation:

> For matrix (2), append one adjacent node block beyond a minimal square
> chart.  The primitive dual functional selecting the highest active
> `(J,d)` extends across the two adjacent charts with determinant-line anomaly
> bounded by the block-confluent Smith denominator and one collision factor,
> uniformly in the actual rank stratum.

This is a rank-one, two-chart mapping-cone lemma.  It is strictly smaller
than an inverse for all of `H`, and it matches the observed adjacent column
replacement.

Further exact work shows that constant-factor oversampling is quantitatively
better than forcing a two-chart Bezout identity.  The matrix is a
two-operator commuting Krylov matrix, and its selected polynomial right
inverse has sharply decreasing degree and norm as node blocks are added.
The revised target is a balanced minimal-basis/Popov estimate; see
`DISTRIBUTED-SELECTOR-KRYLOV-POPOV-REDUCTION.md`.

`computations/distributed_spectral_selector_matrix.py` constructs (2),
factors the square determinants, and verifies the two-minor gcd statements.
