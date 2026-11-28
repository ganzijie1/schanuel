# OM-3: an explicit Common--Roy stable-sampling matrix

> **Production correction (2026-11-26).**  The fixed-additive-degree theorem
> below remains valid, but the proposed growing production bound is not merely
> open.  On the full Roy coefficient lattice it is incompatible with the
> Waldschmidt--Roy nonzero auxiliary vector whose sampled jets are
> `exp(-N^u)`.  The labelled type audit and exact relation-normal-form map are
> in `OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md`.  In particular, an
> arbitrary-prime monic section cannot turn this false full-lattice frame
> target into the corrected certificate/resultant endpoint.

## 0. Outcome

This note instantiates the `CertifiedStableSampling` endpoint on the
depth-one Common--Roy exponential-polynomial core.

For

```text
V_(A,B)=span_Q { z^a exp(bz) : 0<=a<=A, 0<=b<=B },
```

it gives the complete row and column indexing, the integral coefficient
lattice, and the exact jet matrix at the predeclared Roy nodes.  With the
current parameter tuple,

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),          (0.1)
```

the ambient dimension is `N^(9/5+o(1))`, while the available one-ray
node/jet rows number `N^(97/50+o(1))`.  Thus row count is not the first
obstruction.

A nontrivial quantitative subcase is proved:

> If the additive degree `A=A_*` is fixed independently of `N`, the origin
> jet matrix has
> `sigma_min >= exp(-O_(A_*)(B^2 log(B+2)))`.

At `B=N^(3/5+o(1))`, this is

```text
sigma_min >= exp(-N^(6/5+o(1))),                       (0.2)
```

which is strictly subcritical relative to `u=27/20`, with exponent margin
`3/20`.

The theorem does not cover the actual growing additive degree
`A=N^(6/5+o(1))`.  In that regime one node supplies too few jets, and the
known raw multi-node confluent determinant has supercritical conditioning.
No claim of Schanuel or restricted OM-3 is made.

## 1. Common--Roy scales

Put

```text
A_N=floor(N^t0),       B_N=floor(N^t1),
J_N=floor(N^s0),       M_N=floor(N^s1).                (1.1)
```

Here `A_N,B_N` are the additive and spectral degrees, `J_N` is the jet
cutoff, and `M_N` is a one-ray node cutoff.  The letter `mathcal K` below
denotes the fixed Khovanskii certificate and is not the jet cutoff.

The coefficient dimension is

```text
L_N=(A_N+1)(B_N+1)=N^(t0+t1+o(1))=N^(9/5+o(1)).       (1.2)
```

The one-ray sampling rectangle has

```text
R_N=(M_N+1)(J_N+1)
   =N^(s0+s1+o(1))=N^(97/50+o(1)).                    (1.3)
```

The exact resource comparisons are

```text
s0+s1-(t0+t1)=7/50>0,
s0-(t0+t1)=-13/25<0.                                  (1.4)
```

Thus all available nodes and jets give more rows than columns, but origin
jets alone do not.

## 2. Space and coefficient lattice

Fix the ordered basis

```text
phi_(a,b)(z)=z^a exp(bz),
0<=a<=A_N, 0<=b<=B_N.                                  (2.1)
```

The integral coefficient lattice is

```text
Lambda_N=direct_sum_((a,b)) Z phi_(a,b) ~= Z^L_N.       (2.2)
```

For

```text
f(z)=sum_(a,b) c_(a,b) phi_(a,b),
```

write

```text
||f||_coeff=||(c_(a,b))||_2.                           (2.3)
```

Every nonzero `f in Lambda_N` satisfies `||f||_coeff>=1`.

In the full Schanuel branch, relation reduction may replace `V_(A,B)` by a
predeclared quotient or subspace depending on `mathcal K`.  Its lattice and
basis must be fixed before selecting the auxiliary vector.  The matrix below
is the literal ambient depth-one core; passing to a relation quotient requires
an explicit integral basis matrix and its height cost.

## 3. Predeclared functionals and exact matrix

Fix one nonzero certified direction `y_*` and the ray of Roy nodes

```text
x_m=m y_*,       0<=m<=M_N.                            (3.1)
```

Let `D=d/dz`.  For every row `(m,k)` with
`0<=m<=M_N`, `0<=k<=J_N`, define

```text
lambda_(m,k)(f)=(D^k f)(x_m).                          (3.2)
```

The stable-sampling matrix is

```text
A_(mathcal K,N)[(m,k),(a,b)]
 =lambda_(m,k)(phi_(a,b)).                             (3.3)
```

Leibniz gives the exact entry formula

```text
A_(mathcal K,N)[(m,k),(a,b)]
 =exp(b m y_*)
  sum_(c=0)^min(k,a)
    binom(k,c) (a)_c (m y_*)^(a-c) b^(k-c).            (3.4)
```

Here `(a)_c=a!/(a-c)!`, with the usual `0^0=1` convention.  All row labels,
column labels, and nodes are predeclared before choosing `f`.

The full requested theorem is

```text
sigma_min(A_(mathcal K,N))
 >= exp(-C_mathcalK N^(u-epsilon_mathcalK))            (3.5)
```

for some `epsilon_mathcalK>0`, after any explicitly budgeted relation-basis
change.  For a rectangular matrix, `sigma_min` means the least singular value
on the coefficient space; in particular the matrix must have full column
rank.

## 4. Exact conditional consumer theorem

Assume:

```text
SS1  A_(mathcal K,N) is fixed before f_N;
SS2  sigma_min(A_(mathcal K,N))
       >=exp(-C_mathcalK N^kappa), with kappa<u;
SS3  0!=f_N in Lambda_N;
SS4  every sampled jet satisfies
       |lambda_(m,k)(f_N)|<=exp(-cN^u+o(N^u)).          (4.1)
```

Then

```text
1<=||f_N||_coeff
 <=sigma_min(A_(mathcal K,N))^(-1)||A_(mathcal K,N)c_N||_2
 <=exp(C_mathcalK N^kappa) sqrt(R_N)
      exp(-cN^u+o(N^u)),                               (4.2)
```

whose right side tends to zero.  This is a contradiction.

The polynomial row count contributes only

```text
log sqrt(R_N)=O(log N)=o(N^u).                         (4.3)
```

Fixed-relation conormal or syzygy return maps add
`O_mathcalK(N^s0 log N)=o(N^u)` by the existing Common--Roy smallness
transfer theorem.  They still require literal identification with the rows
in (3.2).

Equations (4.1)-(4.3) are a proved conditional theorem.  The missing input in
the growing space is SS2, not the final norm comparison.

## 5. Proved fixed-additive-degree theorem

Fix `A=A_*` independently of `N`, and put

```text
L=(A_*+1)(B+1).                                        (5.1)
```

Use only the origin rows

```text
m=0,       0<=k<=L-1.                                  (5.2)
```

Because `t1<s0`, all these rows lie in the Roy jet range for sufficiently
large `N` when `B<=N^(t1+o(1))`.

At the origin, (3.4) becomes the integer matrix

```text
W_(A_*,B)[k,(a,b)]
 =0                              if k<a,
 =(k)_a b^(k-a)                  if k>=a.               (5.3)
```

### 5.1 Nonzero integer determinant

The functions

```text
z^a exp(bz),       0<=a<=A_*, 0<=b<=B                  (5.4)
```

form a fundamental solution basis of the constant-coefficient differential
operator

```text
product_(b=0)^B (D-b)^(A_*+1).                         (5.5)
```

Their Wronskian is therefore nowhere zero by Abel's identity.  In particular,

```text
det W_(A_*,B) is a nonzero integer,
|det W_(A_*,B)|>=1.                                    (5.6)
```

This proves exact injectivity and supplies arithmetic size at the origin;
no designated transcendental-place product formula is used.

### 5.2 Singular-value bound

For `0<=k<=L-1`, `0<=a<=A_*`, `0<=b<=B`,

```text
|(k)_a b^(k-a)|
 <=L^A_* max(1,B)^L.                                  (5.7)
```

Since `L=O_(A_*)(B+1)`,

```text
log ||W_(A_*,B)||_2=O_(A_*)(B log(B+2)).               (5.8)
```

If `s_1>=...>=s_L>0` are the singular values, then

```text
1<=|det W|=product_i s_i
 <=||W||_2^(L-1) s_L.                                  (5.9)
```

Hence

```text
sigma_min(W_(A_*,B))
 >=exp(-C_(A_*) B^2 log(B+2)).                         (5.10)
```

This is a nontrivial quantitative stable-sampling theorem.

## 6. Common--Roy exponent budget for the proved slice

With `B=N^(t1+o(1))`, (5.10) has exponent

```text
2t1=6/5.                                               (6.1)
```

The analytic smallness exponent is

```text
u=27/20,
u-2t1=3/20>0.                                         (6.2)
```

The logarithm in (5.10) is absorbed by any smaller fixed margin.  Equivalently,
for every

```text
0<epsilon<3/20,                                        (6.3)
```

one has, for all sufficiently large `N`,

```text
sigma_min(W_(A_*,B_N))
 >=exp(-C_(A_*,epsilon) N^(u-epsilon)).                (6.4)
```

Thus `CertifiedStableSampling` is proved on every fixed-additive-degree
slice.

## 7. Why this does not cover the actual growing space

For the actual box,

```text
A_N=N^(t0+o(1)),
L_N=N^(t0+t1+o(1))=N^(9/5+o(1)).                       (7.1)
```

Origin sampling supplies only `J_N=N^(32/25+o(1))` rows, and

```text
s0<t0+t1.                                              (7.2)
```

So the proved Wronskian square cannot even be formed inside the available
origin jets.

Using translated nodes repairs row count because `s0+s1>t0+t1`.  It creates
the rectangular matrix (3.3), but no lower singular-value theorem is known.
For the canonical square full collocation matrix, the existing double-
confluent determinant analysis has a conditioning loss on the scale

```text
exp(-N^(2(t0+t1)-o(1))).                               (7.3)
```

and its geometric-mean singular scale is already of order

```text
exp(-N^(t0+t1-o(1))),                                  (7.4)
```

which is supercritical because `t0+t1=9/5>u=27/20`.
This rules out using that raw square determinant as the SS2 certificate.

It does not rule out the full rectangular oversampled matrix: adding rows can
increase the least singular value.  A successful proof must exploit
oversampling or the relation quotient, rather than select the canonical raw
square minor and reuse its determinant.

## 8. Selector and quotient costs

The existing fixed-node spectral inversion has integral denominator cost

```text
O(B log A+B log B)=N^(t1+o(1)),                        (8.1)
```

which is subcritical.  It reconstructs spectral components only after
horizontal derivatives are controlled; those derivatives are not rows of
the tangent-jet matrix (3.3).

Likewise, distributed-selector right inverses are algebraic changes of basis.
To preserve (3.5), a selector matrix `R_N` must satisfy

```text
log ||R_N|| + log ||R_N^(-1)||=o(N^u).                 (8.2)
```

Qualitative right-unimodularity is insufficient.  For the fixed-`A_*` slice,
the direct Wronskian proof avoids this selector.  For growing `A_N`, balanced
selector height and stable sampling must be proved on the same quotient
basis; separate nonvanishing results do not multiply into SS2.

## 9. Exact next theorem

The remaining quantitative target is:

### `OversampledCommonRoyFrame`

For the matrix (3.3), or its explicitly based relation quotient, prove

```text
sigma_min(A_(mathcal K,N))
 >=exp(-C_mathcalK N^(kappa+o(1)))                     (9.1)
```

with

```text
kappa<u=27/20.                                         (9.2)
```

A proof must use the surplus

```text
s0+s1-(t0+t1)=7/50                                    (9.3)
```

without paying the raw confluent determinant deficit controlled by
`t0-s1=27/50`.  Candidate tools are a weighted frame inequality, a
Marcinkiewicz--Zygmund sampling theorem adapted to exponential polynomials,
or a quotient-specific Gram estimate.  Exact zero counts establish full
column rank but do not imply (9.1).

## 10. Status

```text
MATRIX_ROWS_COLUMNS_FUNCTIONALS                 = EXPLICIT
INTEGRAL_COEFFICIENT_LATTICE                    = EXPLICIT
ROW_COUNT_SURPLUS                               = 7/50
CONDITIONAL_STABLE_SAMPLING_CONSUMER            = PROVED
FIXED_ADDITIVE_DEGREE_STABLE_SAMPLING           = PROVED
FIXED_SLICE_SINGULAR_EXPONENT                   = 2t1=6/5<u
GROWING_ADDITIVE_DEGREE_ORIGIN_MATRIX           = DIMENSIONALLY INSUFFICIENT
RAW_SQUARE_MULTI_NODE_DETERMINANT                = SUPERCRITICAL
RECTANGULAR_OVERSAMPLED_OR_QUOTIENT_FRAME_BOUND = OPEN
RESTRICTED_OM3                                  = OPEN
SCHANUEL                                        = NOT CLAIMED
```

## 11. Reproduction

Run:

```powershell
python computations/check_om3_commonroy_stable_sampling_matrix.py
```

The checker constructs the exact origin Wronskian matrices, verifies the
entry formula and nonzero integer determinants on representative nontrivial
fixed additive degrees, checks the singular-value determinant inequality,
and verifies every rational exponent comparison.  It labels the growing-
degree frame bound as open.
