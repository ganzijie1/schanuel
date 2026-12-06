# The rectangle amplitude is an integral perfect system

## 1. The amplitude subsystem

Before inserting either centered exponential factor, the lower-chart
rectangle columns are

```text
A_(i,j)(s,z)=s^(L+i-j)(1+sz)^(i+j),
0<=i,j<=L.                                        (1.1)
```

Their `z^q` coefficient is

```text
[z^q]A_(i,j)=binom(i+j,q)s^(L+i-j+q).             (1.2)
```

Fix the angular weight

```text
e=i-j.                                            (1.3)
```

There are

```text
m_e=L-|e|+1                                      (1.4)
```

columns of this weight.  Writing them in increasing distance `k` from the
appropriate rectangle edge gives

```text
i+j=|e|+2k,       0<=k<m_e.                       (1.5)
```

For fixed `q,e`, equation (1.2) has the unique angular exponent
`L+e+q`.  Hence different weights do not mix after the row label `(q,n)` is
retained.

## 2. Exact determinant

### THEOREM 2.1 -- RECTANGLE-AMPLITUDE PERFECTNESS

For every weight `e`, the first `m_e` radial coefficient rows form the
square matrix

```text
B_e=(binom(|e|+2k,q))_(0<=q,k<m_e),               (2.1)
```

and

```text
det B_e=2^(m_e(m_e-1)/2).                         (2.2)
```

Consequently the full amplitude family (1.1) has rank `(L+1)^2` using
orders `0<=q<=L`.

### Proof

The polynomial `binom(x,q)` has degree `q` and leading coefficient `1/q!`.
Therefore its evaluation determinant at nodes

```text
x_k=|e|+2k
```

is

```text
det B_e
 =product_(k<l)(x_l-x_k)/product_(q=0)^(m_e-1)q!
 =2^(binom(m_e,2))
  product_(k<l)(l-k)/product_(q=0)^(m_e-1)q!.
```

The last numerator is `product_(j=1)^(m_e-1)j!`, equal to the denominator.
This proves (2.2).  The angular-weight blocks are disjoint, so their direct
sum has the claimed full rank.

The checker

```text
tools/check-rectangle-amplitude-perfectness.py
```

verifies (2.2) over the integers through the requested range.

## 3. Binary-form bundle decomposition

Put `x=s^2` and `d=i+j`.  For fixed `d`, the coefficient lattice in (1.1)
is

```text
(1+sz)^d s^|L-d| K[x]_(<=min(d,2L-d)).            (3.1)
```

Thus the rectangle is the direct sum of the binary-form strings

```text
H^0(P^1,O(min(d,2L-d))),       0<=d<=2L,          (3.2)
```

with the parity/twist recorded by `s^|L-d|`.  The dimension identity

```text
sum_(d=0)^(2L)(min(d,2L-d)+1)=(L+1)^2             (3.3)
```

recovers the source rectangle exactly.  This is the bundle form of the
Hamiltonian weight decomposition from note 59.

## 4. Determinant ledger for the iterated route

The two perfect pieces now have explicit determinants:

```text
rectangle amplitude blocks: powers of 2,          note 82;
constant v-frequency packet: product_(j<B)j!,     note 81.             (4.1)
```

Neither determinant has a finite `s`-collision divisor.  The remaining
factor

```text
(exp(s^2z)-1)^U
```

is unitriangular over its Rees symbol `s^(2U)z^U`.  Hence every individual
factor in the iterated construction is now perfect with a controlled
integral determinant.

## 5. The remaining convolution

The radial order `q` is shared by all three factors.  Perfectness of the
factors separately does not automatically make their filtered product
strict: different allocations of `q` can cancel, and those cancellations
are precisely the two-periodic cone relations already observed.

### TARGET FILTERED-PRODUCT-STRICTNESS

Take the Rees modules of:

1. the amplitude filtration from Theorem 2.1;
2. Mahler's constant-frequency Appell filtration;
3. the `U`-box `s^(2U)z^U` filtration.

Prove that their derived tensor product has no homology beyond the odd
Veronese matrix-factorization classes and the finite rectangle Koszul vertex
module computed in notes 63--64.  Equivalently, its Hilbert function must be

```text
min(M^2,G_L(T)).                                  (5.1)
```

Theorem 2.1 removes the amplitude determinant from this target: only the
shared-order derived tensor product remains.  This is a more precise form of
`ITERATED-MAHLER-CONE-TRANSFER`.
