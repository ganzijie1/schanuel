# 758. The cusp matrix has an explicit local Smith normal form

The cusp degeneration can be removed column by column. Its local Smith
exponents are exactly the even within-row depths

```text
{2i : 0<=i<m_j, 0<=j<=J}.                                    (0.1)
```

This is an all-shape theorem and supplies the regular matrix family needed
for the Pieri operator of Note 757.

## 1. Replace Euler jets by cusp jets

Use the dimensionless coordinate `s=r/log 3` and write

```text
f_(i,j)(s)=exp(kappa i s+j/s).
```

Let `delta=s d/ds` and introduce

```text
L=s^2 d/ds=s delta.                                            (1.1)
```

Its powers satisfy

```text
L^k=s^k delta(delta+1)...(delta+k-1).                          (1.2)
```

Consequently the normalized rows `L^k f/f` are obtained from the row-scaled
Euler jets `s^k delta^k f/f` by a polynomial unit-triangular row transform.
It has diagonal one, so it does not change the determinant or local Smith
invariants.

## 2. Forward differences expose the even powers

For the normalized `L`-jet column put

```text
C_0(i,j;s)=1,
C_(k+1)=L C_k+(kappa i s^2-j)C_k.                              (2.1)
```

Every occurrence of `i` in `C_k` is accompanied by a factor `s^2`. Hence,
for fixed `j`, the `n`-th forward difference in `i`, evaluated at zero,

```text
Delta_i^n C_k(0,j;s),                                         (2.2)
```

is divisible by `s^(2n)`. The block forward-difference transform is integer
upper triangular with diagonal one, exactly as in Note 749.

Define the divided column

```text
B_(j,n;k)(s)=s^(-2n) Delta_i^n C_k(0,j;s).                     (2.3)
```

It is polynomial at `s=0`.

## 3. The limit is confluent Vandermonde

Modulo terms with one extra power of `s`, the operator `L` kills the formal
variable `kappa i s^2`, so (2.1) reduces to taking powers of
`-j+kappa i s^2`. Therefore

```text
B_(j,n;k)(0)
 =kappa^n (k)_n (-j)^(k-n),                                   (3.1)
```

where `(k)_n=k(k-1)...(k-n+1)`.

The matrix (3.1), with columns `(j,n)` for `0<=n<m_j`, is the standard
confluent Vandermonde matrix on the distinct nodes

```text
0,-1,...,-J
```

with multiplicities `m_0,...,m_J`, followed by the nonzero column scalings
`kappa^n`. Its determinant is nonzero for `kappa!=0`.

Thus, over the local power-series ring at `s=0`, the row-scaled cusp matrix
has a factorization

```text
A_Lambda(s) U_Lambda
 =B_Lambda(s) diag(s^(2n))_(j,n),                              (3.2)
```

where `U_Lambda` is the block integer forward-difference matrix,
`det U_Lambda=1`, and `B_Lambda(0)` is invertible.

## 4. Smith theorem

Factorization (3.2) proves both divisibility and sharpness of every invariant
factor. Hence the local Smith valuations are precisely the sorted multiset
(0.1). Their sum is

```text
sum_j sum_(n=0)^(m_j-1)2n
 =2 sum_j binom(m_j,2)=2S_Lambda,                              (4.1)
```

recovering the determinant valuation of Notes 748 and 753 without any
determinant expansion.

This also proves that the cusp regularization in Note 757 is canonical: use
`B_Lambda(s)` as the regular matrix family. There are no additional hidden
elementary divisors.

## 5. Remaining quantitative step

The normalized cusp polynomial is

```text
Q_Lambda(s;kappa)
 =det B_Lambda(s)/det B_Lambda(0).                             (5.1)
```

Thus the Ferrers envelope is reduced to a determinant perturbation of an
explicit confluent Vandermonde matrix. The next task is to combine the
Pieri add-one-box rule with (3.1) and show that the regularized one-step edge
ratios have total absolute mass at most `M^3`.

Generic inverse norms remain too coarse, but (3.2) removes the singular part
exactly before any norm is taken.

## Machine check

`tools/check_ferrers_local_smith_exponents.py` computes exact Smith normal
forms over `Q[s]` and verifies (0.1) for every Ferrers partition of total
size at most nine, 96 shapes in total.

## Status

- `THEOREM`: the explicit factorization (3.2) holds for every finite Ferrers
  shape and every `kappa!=0`.
- `THEOREM`: the local Smith exponents are exactly (0.1), and their sum is
  `2S_Lambda`.
- `ADVANCE`: the singular cusp determinant is replaced by the regular family
  `B_Lambda(s)` with a known confluent-Vandermonde value at zero.
- `TARGET`: bound the regularized Pieri operator on the Pluecker coordinates
  of `B_Lambda(s)`.

