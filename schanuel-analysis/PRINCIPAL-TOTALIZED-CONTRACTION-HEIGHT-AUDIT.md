# Principal totalized contraction height audit

Date: 2026-11-25

## 1. Verdict

For the degree-`T` relation presentation of `2X-t`, the integral contraction
used in the complete signed four-face totalization has an exact original-basis
norm formula:

```text
||h_rel||_1=2^T-1,
||h_tot,0||_1=2^T-1,
||h_tot,1||_1=||h_tot,2||_1=1.
```

Hence

```text
log ||h_tot||_1=log(2^T-1)<T log 2.
```

This is the same scale as the genuine endpoint modulus `a_T=2^T`, and it has
no multiplier coming from the dimensions `9(T+1)`, `21T+12`, or the number
of four-face cells.  It closes the labelled-contraction height obligation for
this principal family only.  It does not prove the corresponding bound for
an arbitrary Schanuel relation prime or close Gate I.

## 2. Explicit relation contraction

In the ordered degree-`T` basis

```text
e_k=t^(T-k)X^k,       0<=k<=T,
```

the relation boundary has columns `2e_(k+1)-e_k`.  The quotient is generated
by `e_T`, with `[e_k]=2^(T-k)[e_T]`.  The integral contraction is

```text
h_rel(i,j)=-2^(i-j)  if 0<=j<=i<T,
h_rel(i,j)=0         otherwise.
```

Its largest absolute column sum is the geometric sum `2^T-1`.  This formula
is in the original monomial bases; no Smith transition matrix or optimized
real basis is used.

## 3. Four-face totalization

Let `K` be the split four-face complex and let `pi_K,h_K` be its based
contraction.  The degree-zero homotopy of the signed total complex is

```text
h_tot,0 = [h_K tensor id ; pi_K tensor h_rel].
```

The two summands have disjoint active source columns on the constant
projection: `h_K` vanishes where `pi_K tensor h_rel` is active.  Exact column
sums therefore remain `2^T-1`, while the higher homotopies are partial
permutation matrices of norm one.  Direct multiplication verifies all four
contraction identities in degrees zero through three.

The resulting endpoint from the companion audit has

```text
coker(Phi_T)=Z/2^T Z.
```

Thus the finite primary label and the archimedean contraction height are
controlled on the same original-basis object.  They are different local
terms and may both occur in a product-formula budget, but neither is repeated
once per Hilbert basis vector or once per face.

## 4. Exact boundary

This family proves a useful quantitative pattern:

```text
geometric relation coefficient growth
  -> one primary endpoint modulus
  -> one contraction norm of the same logarithmic size
  -> no ambient-rank multiplication.
```

It does not supply the missing arbitrary-prime finite-stencil lift.  For a
multigenerator resolution one must still emit the actual returned arrows,
prove syzygy coherence, and bound their column sums in the production bases.
Nor does this audit identify the prototype Euclidean metric with the actual
T2 weighted metric or prove Roy smallness.

## 5. Checker

Run

```text
python computations/principal_totalized_contraction_height.py
```

It verifies the explicit entries, contraction identities, and norm formulas
for `1<=T<=4`; the displayed formulas themselves hold for every `T>=1`.
