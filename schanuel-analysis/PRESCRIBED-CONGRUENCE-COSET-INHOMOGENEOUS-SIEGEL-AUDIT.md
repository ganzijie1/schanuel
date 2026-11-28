# Prescribed congruence cosets: inhomogeneous Siegel and covering audit

Date: 2026-11-28

Scope: determine whether an off-the-shelf inhomogeneous/adelic Siegel lemma,
small-integral-solution theorem, or lattice transference theorem gives a vector
in a **specified** congruence coset at logarithmic height `< N` for

```text
D = N^(9/5+o(1)),
T = N^(27/20+o(1))/log N,
log H_row = N^(27/20+o(1)).
```

Only worst-case theorems that actually address a prescribed affine coset are
counted.  A determinant, mean slope, volume, or product of successive minima is
not treated as a covering estimate.

## 1. Exact reformulation

Let `A=J_T in Z^(T x D)`, let `F=ker(A) cap Z^D`, and prescribe
`x congruent g (mod 2)` with `Ag congruent 0 (mod 2)`.  Write

```text
x = g + 2z.
```

Then the problem is exactly

```text
A z = -A g/2,                    (1)
```

with `z in Z^D`.  Algebraic solvability of (1) is the same-map Bockstein/lift
condition.  Once one integral solution exists, its solutions form an affine
translate of `F`.

There is also a covering formulation.  The rational point `-g/2` solves (1)
over `R`.  If `z_0` is one integral solution, then

```text
z_0 + g/2 in ker(A_R),
x/2 = z_0 + g/2 + f,   f in F.
```

Thus bounding the shortest `x` in the marked class is a closest-vector/covering
problem for `F`, not the shortest-vector problem addressed by ordinary Siegel
lemmas.

## 2. What the primary theorems actually give

### 2.1 Bombieri--Vaaler: homogeneous only

Bombieri and Vaaler's adelic Siegel lemma bounds a nonzero vector, or the
product of heights of a basis, in a **linear** subspace.  In the rational integer
case the determinant-sensitive bound is homogeneous.  It does not select a
translate of `2F`.

Primary source:

* E. Bombieri and J. Vaaler, [*On Siegel's lemma*](https://doi.org/10.1007/BF01393823),
  Invent. Math. 73 (1983), 11--32.

The elementary box form has

```text
log ||u||_infinity
 <= (T/(D-T)) (log H_row + log D) + O(1)
 = N^(9/10+o(1))/log N < N.      (2)
```

Equation (2) is useful for **some nonzero homogeneous vector**.  It says
nothing about the prescribed class `g+2F`.

Adelic local conditions do not repair this logical mismatch.  A local linear
subspace or lattice is centered at zero.  A nonzero affine residue class is not
a vector subspace, and translating it converts the problem to an inhomogeneous
covering problem.

### 2.2 Small integral solutions of `Az=b`

Borosh--Flahive--Rubin--Treybig prove the sharp general search bound: if a
full-row-rank integral system `Az=b` is integrally solvable, there is a solution
whose sup norm is at most the maximum absolute full-rank minor of the augmented
matrix `[A|b]`.

Primary source:

* I. Borosh, M. Flahive, D. Rubin and L. Treybig,
  [*A sharp bound for solutions of linear Diophantine equations*](https://doi.org/10.1090/S0002-9939-1989-0955458-1),
  Proc. Amer. Math. Soc. 105 (1989), 844--846.

For `b=-Ag/2`, multilinearity gives the useful refinement

```text
Delta([A|b]) <= (D/2) Delta(A),
```

because every minor containing `b` is a half-sum of at most `D` minors of `A`.
If `r=rank(A)<=T` and every entry is at most `H`, Hadamard gives

```text
log Delta(A) <= r(log H + (1/2)log r).
```

Consequently the theorem yields only

```text
log ||z||_infinity
 <= r log H + O(r log r + log D).                 (3)
```

At full row rank `r=T`, the leading exponent in (3) is

```text
T log H = N^(27/10+o(1))/log N,
```

which is much larger than `N`.  In fact `log H=N^(27/20+o(1))>N`, so even a
generic one-row affine bound proportional to `H` already misses the target.

The nonnegative-solution refinements of Borosh--Flahive--Treybig and
Borosh--Treybig are also minor-controlled and impose sign hypotheses not present
here; they do not improve the marked affine exponent.

Primary sources:

* I. Borosh, M. Flahive and L. Treybig,
  [*Small solutions of linear Diophantine equations*](https://doi.org/10.1016/0012-365X(86)90138-X),
  Discrete Math. 58 (1986), 215--220.
* I. Borosh and L. Treybig,
  [*A sharp bound on positive solutions of linear Diophantine equations*](https://doi.org/10.1137/0613029),
  SIAM J. Matrix Anal. Appl. 13 (1992), 454--458.

### 2.3 Integer-programming proximity

Cook--Gerards--Schrijver--Tardos prove an `l_infinity` proximity bound
`D Delta(A)` between appropriate optimal real and integral solutions.  This is
genuinely inhomogeneous, but it is again controlled by the largest subdeterminant,
so its logarithmic exponent is the same as (3), up to `log D`.

Primary source:

* W. Cook, A. M. H. Gerards, A. Schrijver and E. Tardos,
  [*Sensitivity theorems in integer linear programming*](https://www.math.uwaterloo.ca/~bico/papers/sensitivity.pdf),
  Math. Programming 34 (1986), Theorem 1.

This theorem additionally requires an optimization/polyhedral setup.  It is not
a dimension-ratio affine Siegel lemma.

### 2.4 Covering and transference

Kannan--Lovasz define covering minima; the last covering minimum is the covering
radius.  Banaszczyk's Euclidean transference theorem gives

```text
mu_2(F) lambda_1(F*) <= d/2,       d=rank(F),       (4)
```

with the corresponding lower inequality.  For general symmetric bodies the
constants change, but the logical requirement is unchanged: an **upper** bound
for the covering radius needs a **lower** bound for the first minimum of the
polar/dual lattice.  A usual Siegel lemma supplies an upper bound for a primal
minimum, the wrong direction and usually the wrong lattice.

Primary sources:

* R. Kannan and L. Lovasz,
  [*Covering minima and lattice-point-free convex bodies*](https://annals.math.princeton.edu/1988/128-3/p06),
  Ann. of Math. 128 (1988), 577--602.
* W. Banaszczyk,
  [*New bounds in some transference theorems in the geometry of numbers*](https://doi.org/10.1007/BF01445125),
  Math. Ann. 296 (1993), 625--635.

The elementary inequality

```text
mu(K,F) <= (d/2) lambda_d(K,F)     (5)
```

shows the same issue in primal language: the marked-coset problem needs the
**last** successive minimum.  Minkowski's second theorem controls only the
product.  Since nonzero integral vectors have coordinate norm at least one, the
worst-case deduction from the product is essentially

```text
lambda_d <= const * det(F),
```

and `log det(F)` has the same `r log H` scale as (3).  Replacing this by an
average minimum is invalid.

## 3. Sharp obstruction: high nullity does not help a marked class

Let `H` be odd.  For `1<=i<=T`, take the equations

```text
H x_i - x_(i+1) = 0,
```

and append `D-(T+1)` zero/free columns.  Let `g_i=1` for `1<=i<=T+1`
and `g_i=0` on the free columns.  Since `H-1` is even,

```text
A g congruent 0 (mod 2).
```

The homogeneous kernel has coordinate vectors of height one in the free
directions.  Therefore ordinary Siegel lemma succeeds spectacularly.  But every
kernel vector in the marked class satisfies

```text
x_(T+1) = H^T x_1,
```

and `x_1` is odd and nonzero.  Hence

```text
min { ||x||_infinity : Ax=0, x congruent g (mod 2) } >= H^T.   (6)
```

The largest relevant minor is exactly `H^T`.  Thus the `T log H` behavior of
the inhomogeneous/minor/covering bounds is not an artifact of a crude proof.  It
is sharp in the class of matrices with the stated dimensions and row height.
Adding `N^(9/5)` variables cannot restore the homogeneous exponent, because the
extra directions may lie in the wrong mod-2 class.

## 4. Parameter verdict

| Tool | Quantity controlled | Logarithmic scale after substitution | `< N`? |
|---|---|---:|:---:|
| Homogeneous Siegel/Bombieri--Vaaler | some nonzero kernel vector | `N^(9/10+o(1))/log N` | yes |
| Same-map Bockstein/Smith form | existence of the marked lift | no archimedean bound | no conclusion |
| BFRT small solution `Az=b` | augmented maximal minor | `N^(27/10+o(1))/log N` | no |
| Cook et al. proximity | `D Delta(A)` | `N^(27/10+o(1))/log N` | no |
| Covering via `lambda_d` or determinant | worst kernel direction | `N^(27/10+o(1))/log N` | no |
| Banaszczyk transference | covering radius from a dual lower bound | no usable dual lower bound supplied | no |

The favorable `T/(D-T)` exponent is intrinsically a shortest homogeneous vector
effect.  No surveyed off-the-shelf theorem carries it to an arbitrary prescribed
mod-2 coset.

## 5. Exact extra input that would suffice

After local solvability is established, either of the following would close the
archimedean part:

1. an all-quotient/last-minimum estimate for the literal kernel and observation
   body,

   ```text
   lambda_d(K,F) <= 1/(C d),
   ```

   which by (5) makes every mod-2 class meet `K/C`; or

2. a polar lower bound strong enough for transference,

   ```text
   lambda_1(K^*,F^*) >= const * C d
   ```

   with the constant matched to the chosen norm; or

3. a structural decomposition of `J_T` excluding long chains like (6), with a
   quantitative bounded right inverse over `Z` (or over every relevant local
   ring) whose logarithmic operator norm is `<N`.

These are new structure theorems about the actual jet/Hermite--Pade matrix, not
consequences of its dimensions and row height alone.

```text
OFF_THE_SHELF_ADELIC_SIEGEL_HITS_PRESCRIBED_MOD2_COSET: FALSE
GENERAL_INHOMOGENEOUS_BOUND_HAS_LOG_HEIGHT_LT_N:         FALSE
HOMOGENEOUS_SIEGEL_BOUND_HAS_LOG_HEIGHT_LT_N:           TRUE
AVERAGE_VOLUME_IMPLIES_COVERING:                         FALSE
CURRENT_MARKED_COSET_GATE_CLOSED:                        FALSE
SCHANUEL_PROVED:                                         FALSE
```
