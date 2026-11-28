# Distributed selector: stable-frame audit

## 1. Scope and normalization

Put

```text
V = direct_sum_(j=0)^B Q[U][N]/(N^(A+1)),
J = S+N,
A_U = 2^S exp(U N),
v = (1,...,1),
n = (A+1)(B+1).
```

The distributed selector matrix is

```text
H_(L,K)(U) = [A_U^m J^k v : 0<=m<L, 0<=k<K].       (1)
```

All statements below use ordinary derivatives (the `r!`-weighted version
of Taylor coefficients).  Clearing a rational right inverse multiplies both
its coefficient norm and the selected output by the same denominator, so
the denominator is not charged in the projective archimedean ratio.  This
does not remove the separate primitive finite-place/Smith problem.

## 2. A proved global existence theorem

**Theorem (large-node polynomial right inverse).**  If

```text
K >= A+1 and L >= n=(A+1)(B+1),                      (2)
```

then `H_(L,K)(U)` has full row rank at every `u in C`.  Consequently its
maximal minors generate the unit ideal in `Q[U]`, and it has a polynomial
right inverse over `Q[U]`.

**Proof.**  Fix `u != 0`.  On the `j`-th block, `A_u` is

```text
2^j exp(uN).
```

Its eigenvalues `2^j` are pairwise distinct, and `exp(uN)-1` has nilpotency
index `A+1`, because its linear term is `uN`.  Thus the minimal polynomial
of `A_u` on `V` is

```text
product_(j=0)^B (X-2^j)^(A+1),
```

of degree `n`; the vector `v` is cyclic.  Hence the `k=0` columns
`v,A_uv,...,A_u^(n-1)v` already span `V`.

At `u=0`, use the rectangle `0<=m<=B`, `0<=k<=A`.  The powers
`2^(mj)` form a Vandermonde matrix in the colors, so linear combinations in
`m` isolate every `j`-block.  In that block the vectors
`(j+N)^k v_j`, `0<=k<=A`, form a triangular basis.  Therefore (1) has full
row rank also at zero.

Over the PID `Q[U]`, a common nonconstant divisor of all maximal minors
would have a complex root at which the rank drops.  There is no such root,
so the determinantal ideal is the whole ring and a polynomial right inverse
exists.  QED.

This theorem settles existence only with `L=O(AB)`.  It is too expensive
for the desired Roy packet, where one needs `L=O(B)` and `K=O(A)`.

## 3. A disproved naive conjecture

The condition `LK>=n` does **not** imply a polynomial right inverse.  At the
minimal square packet `K=A+1`, `L=B+1`, the determinant can be nonconstant;
the smallest example is

```text
(A,B,L,K)=(1,1,2,2),    det H = 1-2U^2.              (3)
```

At either root of (3), the matrix loses rank, so at least one coordinate
functional has no polynomial selector of any degree.  The exact linearized
solve detects such a failed target already in the degree search through ten.
Similar square failures occur for `(2,1,2,3)` and `(2,2,3,3)`.  Thus any
general theorem must use genuine oversampling, not just a column count.

## 4. Exact low-memory experiments

The audit linearizes `H(U)x(U)=e_(j,r)` coefficient by coefficient and uses
exact FLINT integer/rational rank.  It never forms a symbolic Smith form or
all maximal minors.

For `K=A+1`, exhaustive scans over **all** target coordinates give the
following worst minimum multiplier degrees:

| `(A,B)` | `L=B+1` | `L=B+2` | `L=B+3` | later threshold |
|---|---:|---:|---:|---:|
| `(1,1)` | no solution | `0` | `0` | `0` |
| `(2,1)` | no solution | `2` | `0` | `0` |
| `(2,2)` | no solution | `4` | `1` | `0` at `L=7` |
| `(3,1)` | no solution | `2` | `1` | `0` at `L=5` |
| `(3,2)` | no solution | `4` | `2` | `1` at `L=6,7,8`; `0` at `L=9` |

The central constant-factor experiment takes

```text
K=A+1,    L=2(B+1).                                  (4)
```

For the highest target `(j,r)=(B,A)`, every case `1<=A<=5`, `1<=B<=6`
has a polynomial selector of degree at most

```text
floor(A/2).                                           (5)
```

The observed degrees by additive order are:

| `A` | observed degrees as `B` varies |
|---:|---|
| `1` | `0` |
| `2` | `0` or `1` |
| `3` | `1` |
| `4` | `1` or `2` |
| `5` | `2` |

Equation (5) is **experimental, not a theorem**.  The larger grid tests only
the highest target; equality of worst degrees across all targets is known
only in the smaller exhaustive table.

## 5. Archimedean height evidence

The reported solution is the exact rational least-`l2` point in the affine
solution space.  Its displayed `l1` norm is therefore an upper bound from a
canonical solution, not the minimum possible `l1` norm.

At `(A,B,L,K,q)=(3,2,6,4,1)` the highest target has

```text
||x||_1  = 640.9436489610...,
||x||_2  = 133.9563489168...,
max|x_i| = 48.8879449000....                          (6)
```

Other degree-one examples are:

| `(A,B,L,K)` | target | `||x||_1` | denominator bits |
|---|---|---:|---:|
| `(2,2,5,3)` | `(2,2)` | `220.57` | `57` |
| `(2,3,6,3)` | `(3,2)` | `24112.67` | `30` |
| `(3,1,4,4)` | `(1,3)` | `58.03` | `46` |

For `A=1` and the constant-factor packet (4), the least-`l2` solution for
the lowest color target has `l1` between about `8` and `19` for `2<=B<=8`.
For the highest color its norm rapidly decreases, from `0.246` at `B=2` to
about `10^-24` at `B=8`.  Denominator bit lengths can nevertheless reach
hundreds.  This supports, but does not prove, the projective separation:
large common denominators need not imply a large norm/output ratio.

## 6. Candidate theorem and exact missing lemma

The experiments motivate the following deliberately unproved target.

**Stable-frame candidate.**  For `K=A+1` and `L=2(B+1)`, every coordinate
functional has a polynomial selector of degree `O(A)` (plausibly at most
`floor(A/2)`) and a balanced-basis rational row
with

```text
log ||x||_1 <= C(A log(A+2) + A log(B+2) + B^2 log(B+2)).  (7)
```

The existence/degree part should be attacked as a minimal-basis statement
for the quotient

```text
Q[U,X] / product_(j=0)^B (X-j)^(A+1),
```

using the structured generators represented locally by

```text
2^(mj) exp(mU(X-j)) X^k.                              (8)
```

A generic Popov or determinant bound is insufficient for (7): it multiplies
entry heights by the full state dimension and loses the oversampled-frame
cancellation.  What is still missing is a structure-preserving proof that
performs elimination in the `m` direction as a confluent `2^j` Vandermonde
filter while keeping the `k` direction in divided-power/Hermite form.

The proof must deliver three items separately:

1. a uniform `O(A)` right-minimal-index bound under (4);
2. a rational archimedean norm bound of the form (7), before clearing
   denominators;
3. a primitive finite-place Smith/content bound after clearing.

Only item 1 has strong finite evidence; items 2 and 3 remain genuine
bottlenecks.  Therefore this audit does not justify entering a claimed
Schanuel proof, but it narrows the required new theorem to a concrete
constant-factor stable-frame lemma.

`computations/stable_frame_audit.py` reproduces the degree scans with bounded
memory.
