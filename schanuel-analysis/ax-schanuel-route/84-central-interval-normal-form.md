# The central-interval normal form

## 1. Boundary depth

Put

```text
B=2L+1,
r=floor(q/B),
c_r=floor((3r+1)/2).                              (1.1)
```

Then

```text
2c_r=3r+(r mod 2)=delta_r.                        (1.2)
```

At radial order `q`, the raw angular rows have exponents

```text
-L-q<=n<=L+q.                                    (1.3)
```

The computed independent rows are exactly the central interval

```text
-L-q+c_r<=n<=L+q-c_r.                            (1.4)
```

Its length is

```text
B+2q-2c_r=B+2q-delta_r=g_L(q).                   (1.5)
```

## 2. Relation to the two-periodic boundary generators

The depth increments are

```text
c_r-c_(r-1)=2,1,2,1,... .                         (2.1)
```

Because there are two angular boundaries, (2.1) removes

```text
4,2,4,2,...                                      (2.2)
```

new rows at successive blocks.  This is exactly the generator profile of
the odd Veronese matrix factorization plus the layerwise chains.  Thus the
formerly empirical deficit formula has a geometric meaning: `c_r` is the
common vanishing depth at the two boundary points of the angular projective
line.

## 3. Bundle form

The order-`q` raw row space is

```text
H^0(P^1,O(2L+2q)).                                (3.1)
```

The central interval (1.4) is the embedded subspace

```text
(S T)^c_r H^0(P^1,O(2L+2q-2c_r)),                (3.2)
```

where `S=0` and `T=0` are the lower and upper angular boundaries.  Abstractly
the associated-graded image line is therefore

```text
O(2L+2q-2c_r),                                   (3.3)
```

whose section dimension is (1.5).

### THEOREM 3.1 -- CENTRAL-INTERVAL-STRICTNESS

After quotienting by all lower-order rows, the order-`q` image is
exactly (3.2) for every order before finite source saturation.

### Proof

The inclusion is supplied by the lower/upper boundary annihilator and
odd-tail relations.  The global filtered chain equivalence of Theorem 4.1
in note 94 computes the relation codimension as (1.1), so the interval has
the full possible dimension and there are no interior relations.

## 4. Consequences of strictness

Summing (1.5) immediately gives

```text
dim image through order T-1=G_L(T)                (4.1)
```

until the finite source dimension is reached.

Moreover multiplication by the two-dimensional angular linear system sends
the interval (1.4) to the interval with one extra exponent.  Hence it adds
exactly one dimension at every radial order:

```text
dim(W_(L,T)+sW_(L,T))=dim W_(L,T)+T.              (4.2)
```

Equation (4.2) is equivalent to the terminal kernel-bundle splitting

```text
K_(L,T)=O^c direct_sum O(-1)^(R-c)                (4.3)
```

from note 83.  Thus `CENTRAL-INTERVAL-STRICTNESS` proves both the stable
Hilbert formula and `KERNEL-BUNDLE-BALANCEDNESS` before saturation.

To obtain the full `min(M^2,G_L(T))` statement at and after the crossing, one
still needs injectivity of the source presentation when `G_L(T)>=M^2`.

## 5. Exact finite certificates

The checker

```text
tools/check-logproduct-central-interval-pivots.py
```

uses exact finite-field row reduction and compares the complete pivot set,
not only its cardinality.  At the last nonsaturated orders it verifies (1.4)
for `L=1,2,3,4` over the tested primes.  For example, at `L=3` the missing
rows in blocks `r=1,2,3` are respectively the outermost `2,3,5` rows on
each boundary, exactly as (1.1) predicts.

These computations independently certify the normal form in the displayed
finite cases; the all-degree characteristic-zero proof is note 94.

## 6. Pointed interface

The central-interval theorem controls the row image and the angular kernel
bundle.  It does not alone prove that the constant summand in (4.3) projects
base-point freely to the lowest Hamiltonian frequency box.  That final
pointed statement remains `BASEPOINT-FREE-LOWEST-WEIGHT` from note 80.
