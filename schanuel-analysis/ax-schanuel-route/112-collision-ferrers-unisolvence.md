# Ferrers geometry of the leading collisions

## 1. Exact collision polygon

A Hahn--Newton column `(e,r,k,l)` has leading label

```text
w=r+k+l,       m=e+k-l,                          (1.1)
```

with

```text
0<=r,       r+|e|<=L,       0<=k,l<=2L.         (1.2)
```

Fix `(w,m)`.  Equations (1.1) give

```text
r=w-k-l,       e=m-k+l.                          (1.3)
```

### THEOREM 1.1 -- COLLISION-FERRERS-POLYGON

The allowed spectral pairs `(k,l)` in the collision class `(w,m)` are
exactly

```text
0<=k,l<=2L,
k>=ceil((w+m-L)/2),
l>=ceil((w-m-L)/2),
k+l<=w.                                          (1.4)
```

After translating the two lower bounds to zero, (1.4) is a lower Ferrers
triangle, possibly clipped by upper coordinate bounds.  In particular it is
a finite lower set in the product order.

### Proof

The condition `r>=0` is `k+l<=w`.  Splitting

```text
w-k-l+|m-k+l|<=L                                (1.5)
```

into its two linear inequalities gives

```text
2k>=w+m-L,       2l>=w-m-L,                     (1.6)
```

which is (1.4).  Conversely (1.4) implies (1.5), so (1.3) reconstructs an
allowed amplitude pair.

The largest class is the unshifted triangle `k,l>=0`, `k+l<=L`, and has

```text
binom(L+2,2)                                     (1.7)
```

columns.  The exact collision enumerator confirms sizes
`3,6,10,15,21` for `L=1,...,5`.

Indeed the two translated lower bounds in (1.4) have sum at least `w-L`,
so the translated triangle has depth at most `L`; equality is attained at
`(w,m)=(L,0)`.  Upper clipping can only decrease its size.

## 2. Cartesian lower-set interpolation

### THEOREM 2.1 -- FERRERS-NEWTON-UNISOLVENCE

Let `D` be a finite lower set in `N^2`, and let `x_i` and `y_j` be pairwise
distinct node sequences.  Evaluation of the polynomial space

```text
span{X^pY^q:(p,q) in D}                          (2.1)
```

on the Cartesian lower set

```text
{(x_i,y_j):(i,j) in D}                           (2.2)
```

is an isomorphism.

### Proof

Replace the monomial basis by the Newton basis

```text
N_(p,q)(X,Y)=product_(s<p)(X-x_s)
             product_(t<q)(Y-y_t).              (2.3)
```

The change from (2.1) to (2.3) is unitriangular.  Moreover
`N_(p,q)(x_i,y_j)=0` unless `i>=p` and `j>=q`, while its diagonal value at
`(i,j)=(p,q)` is a product of nonzero node differences.  Any linear
extension of the product order therefore makes the evaluation matrix
triangular with nonzero diagonal.

## 3. Application to Hahn collision classes

Both candidate node sequences

```text
lambda_k=k(k+1),       A_(N,k) from note 111     (3.1)
```

are pairwise distinct.  Theorem 2.1 therefore proves every collision-class
interpolation determinant once the available row jets are triangularly
identified with the matching Ferrers monomial lower set.

The natural choice is the joint Hahn difference spectrum
`(lambda_k,lambda_l)`: repeated bispectral operators produce the exact
monomials `lambda_k^p lambda_l^q`, whereas raw Taylor coefficients need not
be powers of the first jet `A_(N,k)`.

### REDUCTION 3.1 -- COLLISION-CASIMIR-LIFT

Suppose the two Hahn difference operators admit filtered lifts to the
central-row quotient such that, on the associated graded collision class
`(w,m)`, they act by

```text
(k,l) -> (lambda_k,lambda_l),                    (3.2)
```

and the surviving operator monomials are indexed by the translated lower
set in (1.4).  Then every collision block is nonsingular by Theorem 2.1.
Ordering the leading labels by radial order then proves the full centered
parity determinants and finite-source saturation.

Thus the all-degree unpointed problem has been reduced to constructing the
filtered Casimir lift; its diagonal nonvanishing and collision combinatorics
are now proved.

The raw scalar conjugation does not provide this lift.  Note 113 gives exact
counterexamples to radial triangularity and refines the target to
`AMPLITUDE-COMPENSATED-CASIMIR-LIFT` on the cone/Koszul complex.
