# Corner Christoffel asymptotic audit

Date: 2026-11-28

> **Superseded on the norm upper-bound question.**  The later explicit
> multiplicity-polynomial construction in
> `T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md` proves
> `q_s<=exp(-0.2s^2+O(s log s))`.  The phase-weight conclusions of this
> audit remain unchanged.

## 0. Verdict

Let `A=A_s`, let `a` be its corner column `(j,r)=(s-1,s-1)`, let
`C` be `A` with that column deleted, and put

```text
P=I-A^t(AA^t)^(-1)A,
q_s=||P e_corner||_2^2,
w_s=a^t(AA^t)^(-1)b_s.
```

The strongest all-`s` conclusions obtained here are

```text
q_s=det(CC^t)/det(AA^t)
   =1/(1+a^t(CC^t)^(-1)a),                         (0.1)

q_s^(-1)=min{||y||_2^2: A y=0, y_corner=1},        (0.2)

q_s=Pr_{I proportional to det(A_I)^2}(corner notin I). (0.3)
```

They imply the unconditional bounds

```text
exp(-O(s^4 log s)) <= q_s <= 1.                    (0.4)
```

The lower bound follows from one explicit invertible, nearly balanced
confluent Vandermonde block and Cramer's rule.  It is rigorous but is far
from the observed `exp(-Theta(s^2))` scale.

Controlled high-precision calculations through `s=15` continue to show

```text
log sqrt(q_s)/s^2 approximately -0.165,
0<w_s<1/2,
log(w_s)/s^2 tending toward 0 from below.
```

These observations are not promoted to asymptotic theorems.  No audited
discrete Sobolev Christoffel, confluent volume-sampling, Riemann--Hilbert, or
large-deviation theorem presently covers the simultaneous regime of `s`
nodes, derivative order `s`, degree `floor(s^2/2)`, and a boundary derivative
whose order also grows with `s`.

```text
CORNER_GRAM_RATIO_ALL_S:                            PROVED
CORNER_VOLUME_SAMPLING_IDENTITY_ALL_S:              PROVED
CORNER_MINIMUM_NORM_IDENTITY_ALL_S:                 PROVED
CORNER_UNCONDITIONAL_LOWER_BOUND:                   EXP_MINUS_BIG_O_S4_LOG_S
CORNER_EXP_MINUS_C_S2_UPPER_BOUND:                  PROVED_IN_MULTIPLICITY_REPORT
CORNER_WEIGHT_EVENTUALLY_IN_ZERO_HALF:              OPEN
RIEMANN_HILBERT_GROWING_CONFLUENCE_TRANSFER:         NOT_AVAILABLE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Three exact forms of the corner quantity

Since `AA^t=CC^t+aa^t`, the matrix determinant lemma gives (0.1).  Since
`P e_corner` is the Riesz representer of the corner coordinate on
`ker_R A`, normalizing it to have corner coordinate one proves (0.2):

```text
y_*=P e_corner/q_s,
||y_*||_2^2=1/q_s.
```

Cauchy--Binet gives

```text
det(AA^t)=sum_(|I|=N) det(A[:,I])^2,
det(CC^t)=sum_(|I|=N, corner notin I) det(A[:,I])^2.
```

Thus (0.3) is exact for determinantal volume sampling of maximal column
sets.  This interpretation is useful, but standard volume-sampling identities
do not estimate the probability of this deterministic high-derivative corner.

There is also a stable formula for the weight.  Put

```text
u=a^t(CC^t)^(-1)a,
t=a^t(CC^t)^(-1)b_s.
```

Sherman--Morrison gives

```text
q_s=1/(1+u),             w_s=t/(1+u).              (1.1)
```

This is the correct numerical route because it avoids subtracting a leverage
score exponentially close to one.

## 2. A rigorous unconditional lower bound

Choose multiplicities `m_j` differing by at most one, with
`sum_j m_j=N=floor(s^2/2)`, and take at node `j` the columns
`r=0,...,m_j-1`.  This maximal submatrix `M_s` does not use the corner for
all sufficiently large `s`, and its confluent Vandermonde determinant is a
nonzero integer:

```text
det M_s=+/- product_j product_(r<m_j) r!
              product_(i<j)(j-i)^(m_i m_j).        (2.1)
```

Solve `M_s x=-a` and form the kernel vector supported on these columns plus
the corner, with corner coordinate one.  Equation (0.2) yields

```text
q_s >= 1/(1+||x||_2^2).                            (2.2)
```

For `h<N`, `r<s`, and `j<s`, every matrix entry satisfies

```text
|(h)_r j^(h-r)| <= N^s s^N=:B_s.
```

Every Cramer numerator is therefore at most
`(sqrt(N) B_s)^N` by Hadamard, while `|det M_s|>=1`.  Hence

```text
||x||_2^2 <= N (sqrt(N)B_s)^(2N),
-log q_s=O(N^2 log s)=O(s^4 log s).                (2.3)
```

This proves (0.4).  It does not distinguish the corner sharply enough: an
`s^2` exponent requires cancellation or equilibrium information absent from
entrywise Hadamard bounds.

## 3. Controlled high-precision calibration

Rows were scaled by `s^(-h)`, which leaves (1.1) invariant and changes
`b_s` into the all-one vector.  Arbitrary-precision Cholesky solves of
`CC^t` then gave:

| `s` | `log sqrt(q_s)/s^2` | `log(w_s)/s^2` | `w_s` |
|---:|---:|---:|---:|
| 11 | -0.1679982884 | -0.0485271756 | 0.00281782985 |
| 12 | -0.1696171932 | -0.0445398407 | 0.00163888842 |
| 13 | -0.1672495885 | -0.0420502687 | 0.000819762892 |
| 14 | -0.1670761131 | -0.0387909694 | 0.000498937358 |
| 15 | -0.1645149961 | -0.0379739800 | 0.000194681532 |

The computation uses 160 decimal digits and the deletion formula (1.1).
The checker independently repeats `s=11,12` at two precisions.  The table is
evidence for candidate asymptotics only.  In particular it does not prove a
limit, eventual positivity of `w_s`, or the eventual inequality `w_s<1/2`.

## 4. Why the three proposed asymptotic technologies do not yet close it

### 4.1 Discrete Sobolev Christoffel

The matrix is a discrete Sobolev Gram system with derivatives at all integer
nodes, but the number of nodes and the maximum derivative order both grow as
`s`, while the polynomial degree is `Theta(s^2)`.  Fixed derivative order,
fixed support, or regular varying-weight Christoffel asymptotics do not imply
an estimate uniform in this triangular regime.  The needed result is a
boundary Christoffel theorem for a derivative order comparable to the number
of nodes.

### 4.2 Confluent Vandermonde volume sampling

Equation (0.3) is already the exact determinantal point-process formulation.
Known generic leverage and expected-inverse identities average over columns;
they do not bound the exclusion probability of this specified corner.
A usable theorem would need a boundary large deviation comparing the
partition functions with and without `(s-1,s-1)` to relative error on the
`exp(-Theta(s^2))` scale.

### 4.3 Riemann--Hilbert and large deviations

Ordinary logarithmic-gas/Riemann--Hilbert methods treat Vandermonde weights
with one particle per node or fixed-size matrix weights.  Here each node has
a growing derivative stack, and maximal minors range over non-initial
derivative patterns whose determinants contain confluent Schur factors.  The
minor sum is therefore not yet reduced to a scalar orthogonal-polynomial
ensemble with a known equilibrium measure.  A large-deviation principle for
the empirical multiplicity profile would control the `s^4` bulk free energy;
the corner ratio requires the next boundary free-energy difference of order
`s^2`.  Neither step is currently proved for this ensemble.

## 5. Exact remaining theorem

The numerical pattern would become a rigorous asymptotic obstruction if one
proved constants `c>d>=0` such that

```text
q_s <= exp(-(2c+o(1))s^2),
exp(-(d+o(1))s^2) <= w_s < 1/2.                    (5.1)
```

Then the corner phase equals `w_s` and

```text
log(w_s/sqrt(q_s))/s^2 >= c-d+o(1)>0.
```

At present neither inequality in (5.1) is proved.  The most concrete next
object is the determinantal partition-function ratio (0.3), refined by a
confluent-Schur expansion and a boundary multiplicity-profile large deviation.
Until that analysis is available, the finite corner evidence must not be
reported as an asymptotic no-go theorem.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_corner_christoffel_asymptotic.py
```

The checker verifies the determinant, minimum-norm, volume-sampling, and
Sherman--Morrison identities exactly for small `s`, then repeats the controlled
high-precision calculation for `s=11,12` without retaining matrices across
values of `s`.
