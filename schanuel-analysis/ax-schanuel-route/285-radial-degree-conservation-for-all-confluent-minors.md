# Radial degree conservation for all confluent minors

## Status

- `THEOREM`: every exponential-polynomial Taylor minor obeys an exact
  conservation law between Taylor collision degree, polynomial confluence
  degree, and node/Vandermonde degree.
- `BARRIER`: choosing different columns from the abundant source, including
  high confluence columns, cannot by itself turn the critical determinant
  of Note 269 into a strict arithmetic surplus.

## 1. Arbitrary Taylor rows and confluent columns

Let

```text
f_j(z)=z^(b_j) exp(lambda_j z),       1<=j<=M,
0<=q_1<...<q_M,
Q=sum_i q_i,                         B=sum_j b_j.          (1.1)
```

The matrix of divided Taylor coefficients at zero is

```text
A_(i,j)=[z^(q_i)]f_j
       =lambda_j^(q_i-b_j)/(q_i-b_j)!                     (1.2)
```

when `q_i>=b_j`, and zero otherwise.  Put `Delta=det A`.

### THEOREM 1.1 -- EXACT HOMOGENEITY

If `Delta` is nonzero, it is a homogeneous polynomial in the nodes
`lambda_1,...,lambda_M` of total degree

```text
deg_lambda Delta=Q-B.                                    (1.3)
```

In particular `B<=Q`.

### Proof

Replace every node by `c lambda_j`.  Every nonzero entry in row `i` and
column `j` is multiplied by `c^(q_i-b_j)`.  Factoring `c^(q_i)` from each
row and `c^(-b_j)` from each column gives

```text
Delta(c lambda_1,...,c lambda_M)=c^(Q-B)Delta(lambda).    (1.4)
```

Since (1.2) is polynomial and `Delta` is nonzero, its degree is the
nonnegative integer `Q-B`. `square`

For consecutive rows `q_i=i-1`,

```text
Q=binom(M,2).                                             (1.5)
```

The ordinary confluent Vandermonde of Note 269 is the special case where,
at each distinct node, the selected `b`'s form an initial interval.  The
Barnes-`G` formula is a factorization of this same homogeneous polynomial;
(1.3) does not require initial intervals or distinct nodes.

## 2. The analytic conservation law

On the circle `|z|=R`,

```text
|f_j(z)|<=R^(b_j) exp(|lambda_j|R).                       (2.1)
```

Extracting the Taylor rows contributes `R^(-Q)`, while the polynomial
prefactors contribute `R^B`.  The net radial power is therefore

```text
R^(-(Q-B))=R^(-deg_lambda Delta).                         (2.2)
```

Thus the three ledgers are the same identity:

```text
Taylor collision degree Q
 = polynomial/confluence growth B
 + node/Vandermonde degree (Q-B).                         (2.3)
```

Moving a selected column from confluence order `b` to `b+r` lowers the
node degree by exactly `r`, but raises its circle growth by exactly `R^r`.
No choice of confluence indices changes the total `Q`.

Using divided source columns `z^b/b!` multiplies column `j` by `1/b_j!`.
It leaves (1.3) unchanged and adds the corresponding finite-place/height
content; it cannot improve (2.3).

## 3. Application to the abundant two-frequency source

In Note 266 the radial source contains

```text
(U+1)n
```

columns per tangent fibre but only `T=xn` radial rows are selected.  One
might try to avoid the critical minor of Note 269 by using fewer frequency
nodes and much larger confluence indices.  Theorem 1.1 shows exactly what
happens:

1. using many low-`b` columns keeps `B` small and places almost all of `Q`
   in the node/Vandermonde determinant, reproducing Note 269;
2. using high-`b` columns reduces the node determinant only by transferring
   the same amount to polynomial growth on the analytic circle;
3. using a single node can make the ordinary Taylor matrix unitriangular
   when `U>=T-1`, but then `B=Q` and all collision decay has been consumed
   by polynomial degree.

For the full two-dimensional minor the identity is repeated independently
over the `n` tangent groups.  Hence its conserved scale is `nQ`, of order
`nT^2`; changing the radial allocation cannot create the required positive
fraction of `nT^2 log x`.

### COROLLARY 3.1 -- SOURCE ABUNDANCE IS NOT A SECOND SMALLNESS MECHANISM

The power margin between source columns and interpolation rows proves
nonvanishing and permits many choices of minors, but it does not supply an
arithmetic surplus.  Any gain in the node/factorial normalization obtained
by selecting high confluence columns is paid exactly in the analytic growth
of those columns.

## 4. Relation to the collision lemma

The abstract bound of Note 254 records the forced distinct Taylor degrees
through a term comparable to `Q log R`.  For exponential polynomials with
polynomial prefactors, a sharp application must also retain the column
growth `B log R`.  The true collision term available from the radial block
is therefore

```text
(Q-B)log R,                                               (4.1)
```

unless a separate arithmetic approximation makes the high-`b` columns
small.  This is precisely what the second alternative in the `pi` proof
does and what the Schanuel packet currently lacks.

Theorem 1.1 therefore extends the criticality result of Note 269 from one
aligned initial-segment minor to every choice of radial confluence indices
at the level of degree bookkeeping.

## 5. What could break the conservation law

Only an input not present in (1.1)--(2.1) can yield strict surplus:

1. additional small coefficients attached to high `b`, from arithmetic
   approximation at another place;
2. exact equations forcing a positive-density set of columns to vanish or
   become dependent **without** replacing node degree by polynomial growth;
3. evaluation at several places whose gains add while the same global
   determinant content is paid once; or
4. a primitive pointed quotient not represented by a square confluent
   Taylor minor.

Ordinary column selection, Newton transforms, Galois symmetrization, and
frequency inversion all preserve the conservation ledger.
