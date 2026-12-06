# Logarithmic elimination in the even transition block

## 1. Primitive versus iterated transition terms

Write the exact gauge transition as

```text
G=exp(D),       D=D_1+D_2+... ,                  (1.1)
```

where `D_m` raises binary-form degree by `2m`.  The transition matrix itself
contains, in degree four,

```text
D_2+D_1^2/2.                                    (1.2)
```

Only terms of the logarithm `D` are primitive extension data.  The term
`D_1^2/2` is an iterate of the block-three chain map and is removed by the
same triangular chain elimination which installed `D_1`.

### LEMMA 1.1 -- LOGARITHMIC ELIMINATION

Modulo filtered degree greater than four, conjugating the transition
mapping cone by `exp(-D_1)` removes every occurrence generated solely by
`D_1`, leaving `D_2` as the next possible primitive transition symbol.

### Proof

All homogeneous pieces of `D` commute with the Koszul differential by
Theorem 2.1 of note 90, so filtered Gaussian elimination may be carried out
at chain level.  The pieces need not commute with one another.  However,
their commutator adds filtered degrees; the first commutator involving
`D_1` and `D_2` has degree six.  Hence the Baker--Campbell--Hausdorff
logarithm of `exp(-D_1)exp(D)` is `D_2` through degree four.  Equivalently,
the decomposable term `D_1^2/2` disappears while the primitive logarithmic
term `D_2` remains.

## 2. Boundary degree of the next primitive

By (4.1) of note 89,

```text
D_m is proportional to
x^(2m+1)partial_x-y^(2m+1)partial_y.             (2.1)
```

After the smaller tails are removed, it represents boundary degree

```text
b=2m-1.                                         (2.2)
```

Proposition 2.1 of note 58 places such a tail first in relation block

```text
b+2=2m+1.                                       (2.3)
```

Thus `D_1` first contributes in block three, while `D_2` cannot contribute
before block five.  There is no primitive transition residue in block four.

## 3. Exact twelve-state block

### THEOREM 3.1 -- TWELVE-STATE BLOCK

For every `L` and every `4B<=T<=5B` before source saturation for which this
block is nonempty,

```text
dim Rel_L(T)=20B+12(T-4B),                       (3.1)
rank J_L(T)
 =sum_(q<T)(B+2q)-20B-12(T-4B).                (3.2)
```

### Proof

At `T=4B`, notes 88, 91, and 92 give

```text
dim Rel_L(4B)=4B+6B+10B=20B.                    (3.3)
```

The ten earlier chains remain active.  Corollary 3.1 of note 73 supplies
one new polynomial-thickening chain on each chart, so the associated-graded
upper bound is twelve.  Lemma 1.1 and Section 2 exclude a new transition
residue in this block; grid Koszul, Cech, and vertex exactness exclude the
other possible classes as in notes 91--92.

Theorem 3.3 of note 56 supplies the two actual baseline chains beginning at
order `4B`.  Their top symbols add one new extreme angular position on each
side, so the twelve active relations are independent modulo lower radial
orders.  This proves (3.1), and row counting gives (3.2).

### COROLLARY 3.2 -- CENTRAL INTERVAL FOR `r=4`

At every unsaturated order `4B<=q<5B`, the coefficient image is exactly

```text
span {ell_(q,n): -L-q+6<=n<=L+q-6}.              (3.4)
```

The codimension is twelve, agreeing with Theorem 3.1.

## 4. Next primitive block

At block five the homogeneous logarithmic term `D_2` can contribute.  Its
coefficient is `K_2/(2*3!)=-1/24`, and its expected residue is the pair of
`b=3` odd tails isolated computationally in note 58.  Proving its
two-dimensional Koszul residue is the next finite step.
