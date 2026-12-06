# The natural node staircase is evidence, not yet a central-minor proof

Status: exact transformation and exact obstruction in degree `L=2`; finite
evidence for a useful source-column staircase in `L=1,2,3`.  This note does
**not** prove the all-degree nonvanishing required by Note 1022, because the
observed staircase is presently selected by row reduction of the matrix
whose rank is to be proved.

## 1. From Stirling columns to frequency nodes

Use

```text
a! S(p,a)=sum_(0<=u<=a)(-1)^(a-u) binom(a,u) u^p.
```

Equivalently, the triangular change

```text
exp(u x y)=sum_(0<=a<=u) binom(u,a)(exp(xy)-1)^a
```

and its second-variable copy replace the source labels `(i,j,a,b)` by
`(i,j,u,v)`.  This is an integral unimodular column change.  The generating
function of the transformed column is

```text
y^(i-j) (1+x)^(i+j) exp(x(uy+v/y)).                 (1.1)
```

Thus the remaining matrix of Note 1022 is a concrete two-node confluent
interpolation matrix, but the amplitude factor `(1+x)^(i+j)` couples its
confluence orders.

## 2. The observed lower staircase

Order `(i,j,u,v)` lexicographically.  In degrees `L=1,2,3`, take the
lexicographic pivot columns of the actual last-preterminal central matrix in
the node basis.  The selected columns have sizes

```text
L=1: 27 of 36,
L=2: 208 of 225,
L=3: 761 of 784.                                  (2.1)
```

In every case the selected set is a lower set for the product order on
`(i,j,u,v)`: decreasing any one coordinate retains a selected column.  The
omitted columns form the complementary upper set.  This is strong evidence
that an explicit staircase minor exists.

It is not yet a proof.  The staircase above was discovered by RREF after
the finite-degree rank was already known.  Therefore saying that its pivot
minor is nonzero would be circular.  What is missing is a closed formula
`Lambda_L` for the same-size lower set, defined without inspecting `C_L`,
together with a determinant argument for `C_L[:,Lambda_L]`.

## 3. Why the first naive confluent Vandermonde is insufficient

Introduce a deformation

```text
(1+x)^(i+j) -> (1+lambda x)^(i+j).                 (3.1)
```

After extracting the largest allowed lambda power, an even row `(q,n)` has
the standard bivariate Hermite entry

```text
q! u^p v^s/(p!s!),
p=(q+n)/2-i,  s=(q-n)/2-j.                         (3.2)
```

For an odd row the parity constraint lowers the largest power by one and
gives

```text
(i+j) q! u^p v^s/(p!s!),
p=(q+n+1)/2-i,  s=(q-n+1)/2-j.                     (3.3)
```

Call this highest-power matrix `V_L`.  On the observed staircase its ranks
are

| `L` | size | `rank V_L` | defect |
|---:|---:|---:|---:|
| 1 | 27 | 27 | 0 |
| 2 | 208 | 196 | 12 |
| 3 | 761 | 719 | 42 |

The `L=2` rank `196` was recomputed exactly over the integers, so the first
defect is not a bad-prime artifact.  Hence the hoped-for proof by taking
only the top confluent-Vandermonde term already fails at `L=2`.

Allowed powers decrease by two.  Projecting the first correction
`k=k_max-2` from `ker V_2` to `coker V_2` has rank only `3` modulo each of
the two tested primes.  Thus even the first correction does not remove the
12-dimensional residual space; at least nine directions require deeper
terms or their Schur interactions.  This is the first explicit structural
obstacle, and it is much smaller than the original `208 x 208` determinant.

Note 1026 computes the honest block-Toeplitz/Smith filtration rather than
repeating this first projection.  For the discovered `L=2` staircase its
residual dimensions are `12,9,8,1,0`; hence all twelve directions do
eventually resolve, with positive Smith exponents
`1^3,2^1,3^7,4^1`.  The obstruction here is therefore to the *one-leading-
term proof*, not to nonvanishing of the full deformed minor.

## 4. The exact remaining target

The natural node route can close Note 1022 only after proving both:

1. **Uniform staircase:** give a non-circular closed lower set `Lambda_L`
   of cardinality `G_L(Q_L)`.
2. **Unique leading expansion:** choose a weight refining the lambda gaps
   such that the Cauchy--Binet expansion of
   `det C_L[:,Lambda_L]` has one nonzero extremal term, or prove that all
   extremal terms have one sign.

A plain product-order lower set does not supply item 2: the rank defects of
`V_2,V_3` show that several amplitude/parity paths collide at the highest
weight.  The correct proof must refine the staircase by the parity-dependent
`k_max,k_max-2,...` filtration and show that its successive Schur residuals
are poised.

## 5. Verification

Run

```text
python tools/check-central-minor-vandermonde-obstruction.py 1 2 3
```

The checker performs the integral node transform, records the RREF-discovered
lower sets, constructs (3.2)--(3.3), checks the exact integer rank in
`L<=2`, and computes the first residual correction over a finite field.
