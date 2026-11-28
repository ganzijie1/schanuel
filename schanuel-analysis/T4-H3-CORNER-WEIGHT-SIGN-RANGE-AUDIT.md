# Corner extrapolation weight: sign and range audit

Date: 2026-11-28

## 0. Verdict

For the active half-quadratic endpoint system, exact arithmetic gives

```text
0<w_s<1/2,     4<=s<=12,
w_s=a_s^t(A_sA_s^t)^(-1)b_s.
```

The hoped-for all-`s` statement remains open.  Ordinary total positivity,
extended Chebyshev-system theory, and a generic Moore--Penrose inverse sign
rule do not prove it.  This is a strict obstruction, not merely lack of a
reference:

1. after the correct confluent Taylor normalization, a sign cycle of four
   `2 x 2` minors prevents every diagonal row/column reorientation from being
   totally nonnegative;
2. the exact Cauchy--Binet numerator already contains a negative summand at
   `s=3`;
3. the same confluent nodes and derivative functionals give a genuinely
   negative corner weight at another polynomial cutoff (`s=6,m=7`).

Thus any proof must use the special cutoff `m=floor(s^2/2)` quantitatively,
not only the fact that monomials form a confluent Chebyshev system.

```text
ACTIVE_CORNER_WEIGHT_POSITIVE_S2_TO_S12:            EXACT
ACTIVE_CORNER_WEIGHT_LT_HALF_S4_TO_S12:             EXACT
ACTIVE_CORNER_WEIGHT_LT_HALF_S2_TO_S3:              FALSE
DIAGONAL_REORIENTATION_TO_TOTAL_NONNEGATIVITY:      IMPOSSIBLE
CHEBYSHEV_INCIDENCE_ALONE_IMPLIES_POSITIVE_WEIGHT:  FALSE
ALL_S_ACTIVE_SIGN_AND_RANGE:                        OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Least-norm and kernel interpretations

Let `m=floor(s^2/2)` and let the columns of `A_s` be the derivative
functionals

```text
a_(j,r)(h)=(h)_r j^(h-r),       0<=h<m,
b_s(h)=s^h.
```

Since `A_s` has full row rank,

```text
c_*=A_s^t(A_sA_s^t)^(-1)b_s                         (1.1)
```

is the unique minimum-Euclidean-norm vector of jet weights representing
evaluation at `s` on all polynomials of degree `<m`.  Therefore

```text
w_s=(c_*)_(s-1,s-1).                                (1.2)
```

Equivalently, for the discrete Sobolev kernel

```text
K_s(x,y)=v_m(x)^t(A_sA_s^t)^(-1)v_m(y),
```

one has

```text
w_s=[partial_x^(s-1) K_s(x,s)]_(x=s-1).             (1.3)
```

Hence `w_s>0` is an off-diagonal derivative-kernel sign theorem, not a
positive-definiteness consequence: a positive-definite kernel controls
diagonal quadratic forms, but its off-diagonal derivatives may have either
sign.

## 2. Exact Cauchy--Binet formula

Put `G=A_sA_s^t`, `D=det G`, and let `i` be the corner column.  For each
`m`-element column set `S` containing `i`, keep the induced order and write
`A_S[i<-b]` for replacement of the corner column by `b`.  Cauchy--Binet and
Cramer's rule give the exact signed formula

```text
D=sum_(|S|=m) det(A_S)^2,

D w_s=sum_(|S|=m, i in S)
          det(A_S) det(A_S[i<-b]).                  (2.1)
```

For `s=3,m=4`, the second sum has 39 positive terms, one negative term, and
16 zero terms.  The negative set is

```text
S=((0,0),(0,2),(2,1),(2,2)),
det(A_S)=-24,
det(A_S[i<-b])=18,
product=-432.                                       (2.2)
```

The total is nevertheless `16848>0`.  At `s=4,m=8` there are 5877 positive,
132 negative, and 426 zero terms.  Consequently neither positivity nor the
upper bound can be obtained by declaring every Cauchy--Binet summand
positive.

The target inequalities are exactly

```text
0<N_s<D_s/2,
N_s=sum_(S containing i) det(A_S)det(A_S[i<-b]).    (2.3)
```

This signed dominance statement is a valid replacement target for a false
termwise total-positivity argument.

## 3. Correct confluent normalization and the sign obstruction

Use the normalized Taylor basis at the extrapolation point,

```text
p_k(x)=(x-s)^k/k!.
```

Its derivative collocation entries are

```text
p_k^(r)(j)=(j-s)^(k-r)/(k-r)!       (k>=r),          (3.1)
```

and zero for `k<r`.  Multiplying row `k` by `(-1)^k` and derivative column
`r` by `(-1)^r` gives the entrywise nonnegative normalization

```text
C(k;(j,r))=(s-j)^(k-r)/(k-r)!.                     (3.2)
```

This is the point at which it is tempting, but incorrect, to cite ordinary
Vandermonde total positivity.  Already for `s=2`, rows `k=0,1`, the four
columns `(0,0),(0,1),(1,0),(1,1)` have the following four minors:

```text
Delta((0,0),(0,1))=+1,
Delta((0,0),(1,1))=+1,
Delta((0,1),(1,0))=-1,
Delta((1,0),(1,1))=+1.                             (3.3)
```

Their product is negative.  In this product every column occurs twice and
the row pair occurs four times, so the sign is invariant under all
independent row and column sign changes.  Thus no diagonal reorientation of
the correctly normalized confluent matrix is totally nonnegative.

Confluent Vandermonde positivity applies to admissible Hermite minors or to
limits after triangular divided-difference transformations.  Those
transformations mix derivative columns and are not orthogonal; they alter
the Euclidean norm minimized in (1.1), so they do not transfer a
Moore--Penrose coefficient sign theorem to `w_s`.

## 4. A same-family negative counterexample

Let `w_(s,m)` denote (1.2) with polynomial degree cutoff `m` instead of
`floor(s^2/2)`, while retaining all `s^2` jet columns.  Exact computation
gives

```text
w_(6,7)
=-88720148018716452720/12671009216467126204337
=-0.007001821757... <0.                              (4.1)
```

Other exact negative cases include `(s,m)=(6,8),(7,7),(7,8),(8,8),(8,12)`.
All use the same ordered real nodes, the same consecutive derivatives, and
the same exterior evaluation point as the active problem.  Therefore an
ECT-system or incidence-only theorem asserting positive minimum-norm corner
weight is false.  The half-quadratic cutoff is essential data.

## 5. Exact active data

All entries below are exact rationals; decimals are shown for readability.

| `s` | `m=floor(s^2/2)` | `w_s` | relation to `1/2` |
|---:|---:|---:|:---|
| 2 | 2 | 0.600000000000 | `>` |
| 3 | 4 | 0.686217008798 | `>` |
| 4 | 8 | 0.435864464904 | `<` |
| 5 | 12 | 0.173319991416 | `<` |
| 6 | 18 | 0.116872082275 | `<` |
| 7 | 24 | 0.052875327075 | `<` |
| 8 | 32 | 0.034880464689 | `<` |
| 9 | 40 | 0.012512669774 | `<` |
| 10 | 50 | 0.006537413006 | `<` |
| 11 | 60 | 0.002817829851 | `<` |
| 12 | 72 | 0.001638888418 | `<` |

The values decrease from `s=3` through `s=12`, but no monotonicity theorem
is claimed.

## 6. What a valid proof still needs

A successful all-`s` argument may take either of the following precise
forms:

1. a growing-order discrete Sobolev kernel theorem proving
   `0<partial_x^(s-1)K_s(s-1,s)<1/2` at the special dimension
   `m=floor(s^2/2)`;
2. a sign-reversing involution or quantitative domination estimate in
   (2.1) which pairs every negative minor product with larger positive
   products and also proves `2N_s<D_s`;
3. a recurrence in `m` or `s` with a controlled invariant cone that is
   special to the half-dimensional truncation.

Positive definiteness, standard Vandermonde total positivity, and the
Chebyshev zero theorem alone are insufficient.  In particular, the finite
observation `w_s in (0,1/2)` cannot yet replace the modular phase by `w_s`
in an asymptotic proof.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_corner_weight_sign_range.py
```

The checker processes one active matrix at a time, verifies the exact range
through `s=12`, the unreorientable minor sign cycle, the signed
Cauchy--Binet count at `s=3`, and the exact negative counterexample (4.1).

