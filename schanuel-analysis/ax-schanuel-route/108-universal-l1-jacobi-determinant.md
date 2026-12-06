# The universal degree-one Jacobi determinant

## 1. Keep the spectral edge weights free

For `L=1`, replace the numerical centered-Hahn coefficients by independent
positive variables

```text
beta_1, beta_2.                                  (1.1)
```

The finite Jacobi operator is

```text
J = [0       1       0
     beta_1  0       1
     0       beta_2  0]                          (1.2)
```

in the monic basis.  Its spectrum is

```text
0, plus_or_minus sqrt(beta_1+beta_2).            (1.3)
```

## 2. Exact symbolic terminal determinant

### THEOREM 2.1 -- UNIVERSAL-L1-TERMINAL-DETERMINANT

In the Hahn--Newton basis and the row/column order used by
`factor-hahn-newton-l1.py`, the complete `36` by `36` terminal determinant is

```text
(beta_1+beta_2)^10 / 202890819089203200.         (2.1)
```

The parity blocks have size `18` and determinants

```text
D_even=-(beta_1+beta_2)^6/2388787200,
D_odd=  (beta_1+beta_2)^4/84934656.              (2.2)
```

The sign difference between the product of (2.2) and (2.1) is the fixed
permutation sign from interleaving even and odd rows and columns.

### Verification

The script constructs every entry from the polynomial recurrence (1.2), the
positive formula of note 107, and the exact terminal row set.  Fraction-free
symbolic elimination gives (2.1)--(2.2).  No numerical interpolation or
floating-point calculation is used.

For the actual Hahn values `beta_1=2/3`, `beta_2=1/3`, the spectral factor
in (2.1) equals one.

## 3. Consequence for the general mechanism

The first terminal determinant is nonzero for every irreducible positive
three-state Jacobi operator.  More strongly, after orienting the even block,
both parity determinants are positive polynomials in the edge weights.

The only invariant that occurs is the square of the nonzero spectral gap,
`beta_1+beta_2`.  This supports two possible all-degree formulations:

1. a coupled LGV partition function with positive edge-weight coefficients;
2. a product of spectral discriminants and positive flagged-Schur factors.

The first alternative matches the entrywise path formula already proved.
The second explains why a final factorization may be spectral even though
the original factorial-scaled determinant in note 98 was not a pure product
of elementary grid differences.

## 4. A flag observation and its limit

A Hahn--Newton column `(e,r,k,l)` first appears at radial order

```text
w=r+k+l.                                         (4.1)
```

The selected row flag satisfies the necessary inequality

```text
number of columns with w<=q >= number of rows of order <=q              (4.2)
```

in every computation through `L=20`.  Equality occurs only at `q=0` and at
the terminal order.  This is evidence for a general flag inequality, but it
also shows that the determinant does not split into many independent radial
shells.  The coupled path argument must control the entire interval between
the initial and terminal equalities.

### SUPERSEDED TARGET SPECTRAL-DISCRIMINANT-OR-LGV-FACTOR

The arbitrary-positive-weight version is false: note 109 gives exact `L=2`
examples with all four parity sign profiles.  The remaining valid target is
the centered-Hahn specialization, now refined by its extra bispectral
difference equation.
