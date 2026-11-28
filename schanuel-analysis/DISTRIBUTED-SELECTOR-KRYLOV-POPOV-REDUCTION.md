# Distributed selector as a two-operator Krylov--Popov problem

## 1. Commuting state-space model

Work over `Q[U]` on

```text
V = direct_sum_(j=0)^B Q[U][N]/(N^(A+1)).
```

Let `S` act by the scalar `j` on the `j`-th summand and let `N` be the common
nilpotent Jordan operator.  Define the commuting operators

```text
J=S+N,
A_U=2^S exp(U N),                                     (1)
```

where the exponential is truncated modulo `N^(A+1)`.  If `v` is the vector
whose constant coordinate is one in every summand, then

```text
A_U^m J^k v
```

has `(j,r)` coordinate

```text
r! [N^r] 2^(mj) exp(mUN)(j+N)^k.                      (2)
```

Consequently the integral version of the distributed spectral-selector
matrix is exactly the rectangular two-operator Krylov matrix

```text
H_(L,K)(U)=[A_U^m J^k v : 0<=m<L, 0<=k<K].            (3)
```

No generic Macaulay determinant is needed to define the remaining object.

## 2. Polynomial right inverse

For a target coordinate `(J,d)`, a distributed selector is a vector of
polynomials `x_(m,k)(U)` satisfying

```text
H_(L,K)(U) x(U)=e_(J,d).                               (4)
```

Equivalently it is a bivariate polynomial

```text
R(X,Y;U)=sum_(m<L,k<K) x_(m,k)(U) Y^m X^k             (5)
```

whose action `R(J,A_U;U)v` is the selected Jordan coordinate.  Clearing the
denominators in (4) produces an integral certificate with the same rational
norm/output ratio.  The finite adjacent Smith index is then handled
separately by the Hasse--Smith bound.

This is the correct separation:

- the rational norm of a row of a polynomial right inverse controls the
  archimedean certificate ratio;
- the integer needed to clear the right inverse is not itself charged, since
  it is also the produced constant;
- only the primitive adjacent Smith index remains at finite places.

## 3. Exact oversampling audit

For `(A,B,K)=(3,2,4)` the target has rank `12`.  Exact rational rank tests
give the minimum multiplier degree `q=deg_U x`:

| node count `L` | columns `LK` | minimum `q` |
|---:|---:|---:|
| `4` | `16` | `4` |
| `5` | `20` | `2` |
| `6` | `24` | `1` |
| `7` | `28` | `1` |

At `L=6,q=1`, exact rational orthogonal projection onto the affine solution
space gives

```text
||x||_1 = 640.9436489610193...,
||x||_2 = 133.95634891679117...,
max |x_i| = 48.887944900018425....                    (6)
```

The common denominator has 141 bits, but it cancels from the projective
certificate ratio.  By contrast, the minimally square/two-chart presentation
has a very large Bezout condition number.  Thus the right quantitative model
is an oversampled frame, not a pair of square inverses.

A wider exact scan shows that the amount of oversampling cannot be suppressed
from the statement.  With `K=A+1` and target `(B,A)`, the minimally square
choice `L=B+1` failed to have a polynomial target preimage in every tested
case `1<=A<=4`, `1<=B<=3` (the degree search was continued through `8`).
The first successful multiplier degrees include

| `(A,B)` | successive `L:q` values |
|---:|:---|
| `(1,2)` | `3:none, 4:1, 5:0` |
| `(2,2)` | `3:none, 4:4, 5:1, 7:0` |
| `(3,2)` | `3:none, 4:4, 5:2, 6:1` |
| `(4,2)` | `3:none, 4:6, 5:3, 6:2, 7:1` |
| `(4,3)` | `4:none, 5:none, 6:3, 7:2, 8:1` |

Here `none` means no solution was found through multiplier degree `8`, not an
unbounded nonexistence theorem.  In the square cases, a nonconstant determinant
already explains why a full polynomial right inverse cannot exist; the table is
the stronger target-specific computation.  It invalidates any formulation in
which `LK` only barely exceeds the state dimension and `deg_U x=O(A)` is claimed
without a quantitative node surplus.

`computations/distributed_selector_right_inverse.py` reproduces the exact
rank and rational-norm calculations with FLINT and bounded memory.

## 4. Minimal-basis interpretation

Forney's minimal-basis theorem gives the intrinsic right minimal indices of
a polynomial matrix and polynomial solutions of `P(U)x(U)=b(U)` whenever the
right-hand side lies in the polynomial image.  Shifted Popov form makes the
degree-minimal solution canonical.  These tools address the degree part of
(4), not its arithmetic height.

Primary references:

- G. D. Forney, *Minimal Bases of Rational Vector Spaces, with Applications
  to Multivariable Linear Systems*, SIAM J. Control 13 (1975), 493--520,
  https://doi.org/10.1137/0313029
- B. Beckermann, G. Labahn and G. Villard, *Shifted Normal Forms of
  Polynomial Matrices*, Journal of Symbolic Computation 41 (2006), 708--737,
  https://cs.uwaterloo.ca/~glabahn/Papers/popovform2006.pdf

Applied to (3), the missing theorem has two parts:

1. **oversampled target-preimage theorem:** for an explicit node surplus
   `L-L_crit(A,B,K)` compatible with the Roy budget, the selected coordinate
   lies in the polynomial image of `H_(L,K)` with degree `O(A)`; the experiments
   do not justify replacing this by the bare inequality
   `LK>C(A+1)(B+1)`;
2. **balanced Popov height theorem:** after the Mahler spectral gauge and
   divided-power additive basis, one selected row satisfies

```text
log ||x||
 <= O(K log K + A log(B+2) + B^2 log(B+2) + L^2).      (7)
```

General Popov theory alone does not prove (7); entrywise determinant bounds
would multiply the height by the state dimension.  Formula (1) is the extra
commuting-Krylov structure that must be used.

## 5. Proof route

The promising route is a block Lanczos/Gram estimate in the balanced basis:

1. use the ordinary-jet Pascal Smith lemma to make `J` integral at one
   factorial cost;
2. use the balanced Mahler gauge to make adjacent spectral transfers have
   only distance denominators;
3. view the extra node blocks as frame oversampling for powers of `A_U`;
4. construct the selected Popov row by fraction-free block Gram--Schmidt or
   a matrix-valued Christoffel--Darboux identity;
5. apply the Hasse--Smith local theorem only to its primitive finite content.

The exact computations prove neither right primeness nor (7) asymptotically,
but they identify a substantially smaller and correctly normalized theorem.
