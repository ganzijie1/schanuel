# Integral Pascal--Jordan pencil factorization

## 1. Unimodular Stirling conjugacy

Let

```text
P_n[i,j]=binom(j,i),
K_n[i,j]=j if i=j-1, and 0 otherwise.
```

Thus `P_n=exp(K_n)` is translation by one on polynomials of degree `<n`,
while `K_n` is differentiation in the monomial basis.  Let `S_n` be the
upper-unitriangular matrix whose column `k` contains the monomial
coefficients of the rising factorial

```text
x^(overline k)=x(x+1)...(x+k-1).
```

Its entries are unsigned Stirling numbers of the first kind.  Both `S_n`
and `S_n^(-1)` are integral with determinant one.  Backward difference on
rising factorials gives

```text
(I-P_n^(-1)) S_n = S_n K_n,                            (1)
```

and hence

```text
I-P_n^(-1)=S_n K_n S_n^(-1).                           (2)
```

This is an integral equivalence, not a rational Jordan-normal-form argument.

## 2. Exact binary-pencil factorization

For every scalar `lambda`, equation (2) gives

```text
p I+lambda r P_n
 = P_n S_n ((p+lambda r) I-p K_n) S_n^(-1).            (3)
```

The two outer matrices are unimodular over `Z`.  Therefore all compound
coefficient lattices and Fitting ideals of the Pascal pencil are identical,
up to an integral change of Plucker coordinates, to those of the bidiagonal
Jordan pencil

```text
(p+lambda r) I-pK_n.                                   (4)
```

In (4), column `k` has only two possible edges:

```text
k -> k       with weight p+lambda r,
k -> k-1     with weight -p k.
```

There are no long Pascal jumps after the Stirling change of basis.

## 3. Application to the common spectral operator

The common operator `B=q^M exp(K)` is a direct sum of the six blocks
`lambda P_n`, with `lambda=1,q,q^2`, each repeated for the two multipliers.
Applying (3) blockwise rewrites

```text
A_i(p_i I+r_i B)
```

as a fixed integral column change followed by six bidiagonal pencils

```text
(p_i+q^m r_i) I-p_i K_n.                               (5)
```

Consequently:

- the local colour compound theorem is a path-minor statement for (5);
- the collision `q=1` makes the six diagonal forms equal but does not alter
  the lowering edges;
- every Cauchy--Binet term is indexed by vertex-disjoint paths using only a
  stay or one-step lowering move;
- the Stirling conversion adds no finite-place or Archimedean denominator.

## 4. New strictness interface

Put `C_i=A_i direct_sum(P_n S_n)`.  Right multiplication by
`direct_sum(S_n^(-1))` is unimodular and can be discarded when studying the
span or Fitting support of maximal minors.  The orbit pencil is therefore
equivalent to

```text
sum_i C_i direct_sum_m,epsilon
  ((p_i+q^m r_i)I-p_iK_n).                              (6)
```

The remaining additive strictness problem is now a finite nonintersecting
path problem coupled to the degree flag of the `C_i`.  Long-range Pascal
cancellation, previously the main local ambiguity, has disappeared.  A
uniform proof should order intermediate jet subsets by dominance.  In each
block, the bidiagonal path matrix is triangular for that order; the diagonal
terms are products of the linear forms `p_i+q^m r_i`, and the only off-diagonal
terms lower one jet index.  This is the natural source-side filtration to
compare with the principal-Borel/Eliahou--Kervaire target complex.

The factorization alone does not prove that the transformed additive charts
`C_i` give every required target path.  It reduces that assertion to a
specific adjacent-step matching theorem and proves that any failure cannot
come from hidden Pascal denominators.
