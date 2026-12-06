# Partial confluent Vandermonde minors are Schur factors

## 1. Generalized row sets

Let `z_1,...,z_B` be frequency nodes, each repeated with confluence
multiplicity `U+1`, and put

```text
R=B(U+1).                                                   (1.1)
```

For an increasing set of `r` Taylor rows

```text
S={s_1<...<s_r},                                           (1.2)
```

and a compatible set of `r` confluent columns, the generalized confluent
Vandermonde determinant factors as

```text
det V_S=det V_base * s_lambda(z^[kappa]),                   (1.3)
```

where `s_lambda` is a Schur polynomial evaluated on the multiset with node
repetitions `kappa`.  This is the confluent bialternant formula; see
arXiv:2312.15680.

The partition is obtained from the row gaps:

```text
lambda_(r-j+1)=s_j-(j-1),                                  (1.4)
```

up to the harmless convention reversing the partition order.  In
particular,

```text
|lambda|=sum_j s_j-r(r-1)/2.                               (1.5)
```

## 2. Shape forced by an abundant terminal block

Use the abundant image of Theorem 4.1 in note 229 and write

```text
r=R-q,       q=o(R).                                       (2.1)
```

Every nonzero terminal pivot set lies in `{T,...,R-1}`.  Therefore its
partition satisfies

```text
lambda subset q^r,
rT<=|lambda|<=rq.                                          (2.2)
```

### Proof

Since `S` is an `r`-subset of an `R`-set, the displacement of its `j`-th
element from `j-1` is between zero and `q`, which gives the rectangle.
The lower bound follows from `s_j>=T+j-1`, and summing gives (2.2). QED.

Thus the high-envelope terminal minors are near-full confluent minors:
their residual partitions have small width `q=o(R)`, although their area is
at least `rT`.

## 3. What saturation removes

The factor `det V_base` in (1.3) contains exactly the factorial and pairwise
frequency-difference divisors of note 176.  Dividing by the saturated full
Wronskian lattice removes this common factor.  The remaining primitive
partial-minor contribution is

```text
s_lambda(z^[kappa]).                                       (3.1)
```

For algebraic nodes `z_nu=nu dot x(w)`, each of height `O_w(log(V+1))`, a
direct tableau estimate gives a bound involving

```text
|lambda| log(V+1)+log s_lambda(1^R).                        (3.2)
```

The second term is the representation-theoretic entropy of the partition.
The rectangle information alone does not make (3.2) smaller than the
analytic gain uniformly when `q/T` is large.

## 4. The remaining cancellation problem

The terminal image is not generally spanned by a subset of the standard
confluent columns.  Cauchy--Binet expresses its Plucker coordinate as a
linear combination of factors (3.1), weighted by the source-kernel Plucker
coordinates.  Even if every individual Schur value is bounded, cancellation
can make the chosen nonzero coordinate occur at a large arithmetic slope.

### TARGET 4.1 -- NEAR-FULL SCHUR--PLUCKER SLOPE

For the actual terminal kernel lattice, prove that some nonzero partition
coordinate `lambda subset q^r` has primitive height

```text
o(|lambda| log(R/V)),                                      (4.1)
```

including the kernel Plucker coefficient and the Schur factor, uniformly
for the abundant regime of note 229.

This is an exact symmetric-function reformulation of Target 2.1 in note
231.  The full Wronskian corresponds to `lambda=empty` and contains no
information about (4.1).  The rank-two Jacobi/Smith argument controls the
analogous family of Schur factors by a one-dimensional three-term
recurrence; an all-arity proof must control the near-full partition flag or
produce an equivalent block-Jacobi recurrence.

The script

```text
tools/verify-confluent-schur-factor.py
```

independently constructs the divided-derivative confluent matrices and
checks (1.3) against the Jacobi--Trudi formula in several repeated-node
examples.

### STATUS UPDATE

Notes 235 and 237 show that after directional polarization the entire
Schur--Plucker sum is one pivot coordinate of an upper-unitriangular tensor
Pascal map.  Reverse pivots and their primitive coordinate are preserved
for every subspace, so individual Schur heights and cancellations are not
intrinsic.  Note 238 bounds the remaining source pivot by the small kernel
codimension, and note 239 completes the product-formula contradiction.
