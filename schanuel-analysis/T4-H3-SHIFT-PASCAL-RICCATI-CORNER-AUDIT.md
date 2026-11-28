# Shift-system Pascal, Riccati, and corner-weight audit

Date: 2026-11-28

## 0. Verdict

Finite differences put the shift system into an exact nonnegative Stirling
normal form, but they also transport the Euclidean control norm to a signed
Pascal metric.  The metric has a closed inverse, unit Schur pivots, and an
explicit triangular reflection involution.  These are all-rank identities.

They yield an exact `s x s` last-node Riccati formula for the corner weight
and a scalar Schur-complement inequality equivalent to positivity or the
central-binomial target.  They do not prove that inequality.  Two tempting
routes fail exactly: the difference-column matrix is not totally
nonnegative, and the Riccati inverse does not have checkerboard signs already
at `s=4`.

```text
FINITE_DIFFERENCE_PASCAL_METRIC_NORMAL_FORM:       PROVED
PASCAL_METRIC_INVERSE_CLOSED_FORM:                 PROVED
PASCAL_METRIC_UNIT_SCHUR_PIVOTS:                   PROVED
TRIANGULAR_REFLECTION_ACTION:                      PROVED
LAST_NODE_RICCATI_REDUCTION:                       PROVED
SCALAR_CORNER_SCHUR_TARGET:                        PROVED_EQUIVALENT
DIFFERENCE_COLUMN_TOTAL_NONNEGATIVITY:             FALSE
RICCATI_INVERSE_CHECKERBOARD_SIGNS:                FALSE
OSCILLATORY_MATRIX_ROUTE:                          FALSE_AS_STATED
CENTRAL_BINOMIAL_LOWER_BOUND_ALL_S:                OPEN
CORNER_POSITIVITY_ALL_S:                           OPEN
LOG_RECIPROCAL_WEIGHT_o_S2:                        OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Pascal finite-difference normal form

Let `n=s-1`, `A_j=T(j)B`, and define

```text
C_k=sum_(j=0)^k (-1)^(k-j) binom(k,j) A_j,
0<=k<=n.                                            (1.1)
```

The exponential generating function of column `(k,r)` is

```text
z^r(e^z-1)^k.                                      (1.2)
```

Consequently

```text
C_k(h,r)=k! S(h-r,k)/(h-r)!                        (1.3)
```

when `h>=r+k`, and is zero otherwise.  Here `S(d,k)` is a Stirling number of
the second kind.  Thus every entry of `C=[C_0,...,C_n]` is nonnegative.

Let the upper Pascal matrix be

```text
P_(k,j)=binom(j,k),       k<=j.                     (1.4)
```

Binomial inversion gives

```text
A=C(P tensor I_s),
G=A A^t=C(H tensor I_s)C^t,
H=P P^t.                                            (1.5)
```

This is the exact finite-difference version of the shift-system Gramian.
The factor `H` may not be discarded: the Pascal transformation is integral
and unimodular, but not orthogonal.

## 2. The transported Euclidean metric

If `x` is the original node control and `y=(P tensor I_s)x`, then

```text
A x=C y,
||x||_2^2=y^t(Q tensor I_s)y,
Q=H^(-1).                                           (2.1)
```

Pascal inversion and Vandermonde convolution give the closed formula

```text
Q_(k,l)=(-1)^(k+l) binom(k+l,k).                    (2.2)
```

The target coordinate is unchanged:

```text
x_(n,n)=y_(n,n),                                    (2.3)
```

because the last row of `P^(-1)` has only its diagonal entry.

After the sign reorientation `S=diag((-1)^k)`,

```text
K=SQS,       K_(k,l)=binom(k+l,k)=L L^t,
L_(k,a)=binom(k,a).                                 (2.4)
```

Thus `K` is a totally nonnegative symmetric Pascal Gram and all its leading
Cholesky pivots equal one.  More explicitly, partitioning off index `n`,

```text
K_[0:n,0:n]^(-1) K_[0:n,n]
 =((-1)^(n-1-k) binom(n,k))_(k<n),                  (2.5)

K_(n,n)-K_(n,[0:n])K_[0:n,0:n]^(-1)K_([0:n],n)=1. (2.6)
```

Equations (2.5)-(2.6) explain the appearance of binomial profiles, but not
the desired `binom(s,floor(s/2))`: they concern the control metric alone,
before imposing `Cy=b`.

There is also an unavoidable sign tradeoff.  In the original difference
basis the columns `C_k` are nonnegative but `Q` has checkerboard signs.  The
reorientation that makes the metric `K` nonnegative changes the columns to
`(-1)^k C_k`.  Hence no common positive cone follows from (1.3) and (2.4).

## 3. Reflection becomes a triangular involution

Let `R f(x)=f(n-x)`.  Acting on the generating function (1.2) gives

```text
e^(nz)(-z)^r(e^(-z)-1)^k
 =(-1)^(r+k) z^r(e^z-1)^k e^((n-k)z).
```

Therefore

```text
R C_(k,r)
 =(-1)^(r+k) sum_(l=k)^n binom(n-k,l-k) C_(l,r).    (3.1)
```

For fixed `r`, write this triangular matrix as `J_r`.  Directly, or by
conjugating node reversal through `P`,

```text
J_r^2=I,
J_r^t Q J_r=Q.                                     (3.2)
```

Thus the even/odd reflection split can be performed inside the
finite-difference coordinates without losing the transported Euclidean
metric.  It is a `Q`-orthogonal, not ordinary orthogonal, diagonalization.
Its eigenbasis is triangular/Krawtchouk-like and its Schur complement still
contains both signs from (2.2).  Reflection therefore halves the state as in
the previous parity audit, but does not by itself prove a positive cross
pairing.

## 4. Last-node Riccati reduction

Return to the original node blocks and set

```text
W=sum_(j=0)^(s-2) A_j A_j^t,
U=A_(s-1),
b=T(s)e_0.                                          (4.1)
```

At the half-quadratic cutoff, `W` is positive definite for `s>=3`.  Define

```text
R_s=I_s+U^t W^(-1)U,
f_s=U^t W^(-1)b.                                    (4.2)
```

Woodbury's identity gives the entire final-node block of the minimum-energy
control:

```text
x_last=R_s^(-1)f_s,
w_s=e_(s-1)^t R_s^(-1)f_s.                         (4.3)
```

This is the same unit Schur pivot exposed in (2.6): completing the square in
the Pascal metric separates the last difference coordinate and reconstructs
the original last node `A_(s-1)`.

Partition the derivative indices into `0,...,s-2` and the corner.  Write

```text
R_s=[M c; c^t d],       f_s=[g; gamma].             (4.4)
```

Then the exact scalar formula is

```text
w_s=(gamma-c^t M^(-1)g)/(d-c^t M^(-1)c).           (4.5)
```

The denominator is positive.  Consequently

```text
w_s>0
 iff gamma-c^t M^(-1)g>0,                          (4.6)

w_s>=1/binom(s,floor(s/2))
 iff gamma-c^t M^(-1)g
    >=(d-c^t M^(-1)c)/binom(s,floor(s/2)).          (4.7)
```

Equation (4.7) is a dimension-`s` Schur target, rather than a dimension
`floor(s^2/2)` inverse-Gram target.  It is the cleanest output of the Riccati
route, but no order relation proving it is currently available.

## 5. Exact obstructions to an oscillatory proof

The nonnegative difference-column matrix is not totally nonnegative.  Using
rows `h=2,3` and columns `(k,r)=(1,0),(0,2)` gives

```text
det [[C_(1,0)(2),C_(0,2)(2)],
     [C_(1,0)(3),C_(0,2)(3)]]=-1/6.                (5.1)
```

Since its nonzero entries already have positive signs, diagonal
reorientation cannot simultaneously preserve entrywise nonnegativity and
remove this minor.

The reduced Riccati matrix also fails the classical oscillatory inverse-sign
test.  At `s=4`, exact arithmetic gives

```text
(R_4^(-1))_(0,3)
 =158181750847305/19834713778902142 >0,             (5.2)
```

where checkerboard signs would require a negative entry.  Thus neither total
positivity of `C` nor checkerboard inversion of `R_s` can establish (4.6).
Positive definiteness proves only the positivity of the denominator in
(4.5), not the signed numerator.

## 6. Status and next useful target

The Pascal transform exposes exact algebra but does not prove

```text
w_s>0,
w_s>=1/binom(s,floor(s/2)),
or w_s>=exp(-o(s^2))                                (6.1)
```

for all `s`.  The remaining problem is now a signed scalar Schur comparison
(4.7).  A valid continuation must exploit more than oscillation: for example,
derive a reflection-block comparison between the two terms in its numerator,
or establish a Loewner inequality for the paired even/odd Riccati systems.
The Pascal metric identities show exactly where such an inequality must be
inserted and prevent charging a fictitious orthogonal finite-difference
transform.

## 7. Reproducibility

Run

```text
python computations/check_t4_h3_shift_pascal_riccati_corner.py
```

The checker verifies the Pascal metric, its closed inverse and unit Schur
pivots, the triangular reflection action, the Riccati formula, the negative
minor, and the checkerboard-sign counterexample.  Finite central-binomial
checks are diagnostics only.

