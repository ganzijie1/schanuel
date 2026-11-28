# Confluent exponential determinant on the logarithmic axis

## 1. Evaluation matrix

Put `L=log 2`.  For integers `r,R>=1`, use the exponential-polynomial basis

```text
f_(i,j)(t)=t^i exp(jt),
0<=i<r, 0<=j<R,
```

and the confluent evaluation rows

```text
(m,k): f |-> f^(k)(mL),
0<=m<R, 0<=k<r.
```

The resulting square matrix `M_(r,R)` has dimension `D=rR` and entries

```text
M[(m,k),(i,j)]
 = 2^(mj) sum_(a=0)^min(k,i)
     binom(k,a) j^(k-a) i!/(i-a)! (mL)^(i-a).   (1)
```

These are exactly the invariant jets of the monomials `Z^i W^j` at the axis
grid `(m log 2,2^m)`.

## 2. Positivity and an explicit lower bound

Let

```text
F_n = product_(q=0)^(n-1) q!,
V_R = product_(0<=a<b<R) (b-a) = product_(q=1)^(R-1) q!.
```

Then

```text
det M_(r,R) > 0
```

and

```text
det M_(r,R)
 >= F_r^(2R) V_R^(2r^2)
      L^(r^2 R(R-1)/2) / F_D.                 (2)
```

### Proof

Start from the kernel `K(x,y)=exp(xy)`.  For strictly increasing nonnegative
tuples `x_1<...<x_D` and `y_1<...<y_D`, expand the determinant by the power
series of the kernel and Cauchy--Binet:

```text
det(exp(x_a y_b))
 = sum_(0<=n_1<...<n_D)
     det(x_a^n_b) det(y_a^n_b) / product_b n_b!.
```

Each generalized Vandermonde determinant is an ordinary Vandermonde times a
Schur polynomial with nonnegative coefficients.  Every summand is therefore
nonnegative.  Keeping only `(n_1,...,n_D)=(0,...,D-1)` gives

```text
det(exp(x_a y_b)) >= Vandermonde(x) Vandermonde(y) / F_D.  (3)
```

Now coalesce the `x` points into the `R` clusters `mL`, each of multiplicity
`r`, and independently coalesce the `y` points into the `R` clusters `j`,
again with multiplicity `r`.  Dividing by the within-cluster Vandermonde
factors and taking the limit turns the kernel matrix into the mixed derivative
matrix

```text
partial_x^k partial_y^i exp(xy),
```

which is (1).  Taylor normalization contributes `F_r` for each cluster on
each side.  The cross-cluster Vandermonde factors are

```text
L^(r^2 R(R-1)/2) V_R^(r^2)
```

on the `x` side and `V_R^(r^2)` on the `y` side.  Taking the confluent limit
in (3) proves (2), including strict positivity.

## 3. Small exact checks

Direct symbolic expansion gives

```text
det M_(2,2) = 1-2L^2,
det M_(2,3) = 4(4L-3)(12L^2-4L-3).
```

Both are positive at `L=log 2`, as guaranteed by Section 2.  Formula (2)
gives `L^4/12` for the first example, a valid lower bound smaller than the
exact determinant.

## 4. Why this is a genuine tool

This determinant simultaneously provides:

1. a bidegree-preserving exact-zero theorem on one logarithmic axis;
2. a nonvanishing certificate independent of algebraic independence of
   `log 2,log 3`;
3. a cancellation-free lower bound, avoiding a high-degree transcendence
   measure for `log 2`;
4. a concrete integer/factorial/Vandermonde expression suitable for formal
   verification and slope estimates.

It is the collective version of the pointwise baseline in
`TWO-LOG-AXIS-TRANSCENDENCE-BASELINE.md`.

## 5. Asymptotic cost

Using

```text
log F_n = (n^2/2) log n - 3n^2/4 + O(n log n),
```

the logarithm of the right side of (2), with `D=rR`, has leading scale

```text
(D^2/2) log(L R/r) - 3D^2/4
```

up to lower-order terms (including `O(R r^2 log r)`).  In the relevant
unbalanced range `R<r`, this is a negative cost of order

```text
D^2 log(r/R).
```

For the full Roy coefficient box,

```text
r about N^1.2, R about N^0.5, D about N^1.7,
```

so the raw determinant lower bound costs order `N^3.4 log N`.  Even choosing
the largest available axis grid `R about N^0.7` and enough derivative rows to
span all `D about N^1.7` columns leaves `r about N`, hence the same quadratic-
dimension phenomenon.

## 6. Corrected readiness verdict

The positivity formula closes qualitative nonvanishing of the axis evaluation
map.  It must not be used to claim that a Roy-small coefficient vector cannot
exist: Waldschmidt's theorem proves that such vectors do exist, and the norms
of the other columns necessarily prevent that false contradiction.

Under corrected D1-EAAC, this determinant can instead serve as a block in the
new object formed after assuming low transcendence degree.  A useful next
construction would need one of:

- an algebraic-locus quotient on which the confluent block remains nonzero;
- a saturated complex coupling the Roy-small vector to the Khovanskii
  Jacobian, rather than testing the vector alone;
- a multiaxis transform whose arithmetic normalization exposes an additional
  factor forced by the contradiction hypothesis;
- an intersection determinant in which the positive confluent minor certifies
  multiplicity while a different factor carries the smallness.

This is the corrected interface between the confluent determinant and the RH
quotient-lattice/slope machinery.
