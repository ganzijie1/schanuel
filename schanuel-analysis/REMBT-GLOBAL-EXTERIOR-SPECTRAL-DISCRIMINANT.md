# Global exterior spectral discriminant for RE-6

Date: 2026-11-27

## 0. Verdict

There is a rigorous global nonresonance certificate for the raw Roy
observation rectangle.  It is stronger and simpler than testing finitely many
steps.  Let

```text
J_(B+1,A)(U): V_(A,B) -> K^((A+1)(B+1))
```

be the square observation map built from the rows
`epsilon S_U^m L^h`, `0<=m<=B`, `0<=h<=A`.  Its determinant

```text
D_(A,B)(U)=det J_(B+1,A)(U)
```

is a nonzero polynomial in `Z[U]`.  In fact its constant coefficient is,
up to the harmless sign determined by row and column ordering,

```text
D_(A,B)(0)
 = product_(h=0)^A (h!)^(B+1)
   [product_(0<=j<k<=B) (2^k-2^j)]^(A+1).           (0.1)
```

Consequently every transcendental step is nonresonant.  Lindemann's theorem
implies that the real number `log 2` is transcendental, and hence

```text
D_(A,B)(log 2) != 0 for every finite A,B.             (0.2)
```

This proves qualitative full rank at the actual flow-compatible step without
a numerical calculation and without a uniform Chebyshev-system assertion.
It does **not** prove a cheap labelled inverse.  The top exterior map pays the
spectral separation once, but only a determinant-line consumer can use it
without inversion.  On the actual Roy scales its formal polynomial height has
power exponent `3`, below the final allowance `52/15` but above both the
individual smallness budget `27/20` and the one-projector exponent `12/5`.

```text
GLOBAL_DISCRIMINANT_POLYNOMIAL_NONZERO:                PROVED
GLOBAL_DISCRIMINANT_CONSTANT_TERM:                     PROVED_EXACTLY
ALL_TRANSCENDENTAL_STEPS_NONRESONANT:                  TRUE
ACTUAL_U_LOG2_NONRESONANT_FOR_ALL_FINITE_A_B:          PROVED
UNIFORM_ALL_NONZERO_ALGEBRAIC_U_NONRESONANCE:          FALSE
GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT:                3
GLOBAL_EXTERIOR_WITHIN_FINAL_52_OVER_15_ALLOWANCE:     TRUE
GLOBAL_EXTERIOR_WITHIN_LOCAL_27_OVER_20_BUDGET:        FALSE
GLOBAL_DETERMINANT_GIVES_LABELLED_BLOCK_EXTRACTION:     FALSE
QUANTITATIVE_LOWER_BOUND_AT_LOG2:                      PROVED_SUPERCRITICAL_18_OVER_5
BUDGET_ADMISSIBLE_QUANTITATIVE_LOWER_BOUND_AT_LOG2:    OPEN
BI_CONFLUENT_HCIZ_POSITIVE_EXPANSION:                  PROVED
HCIZ_LAMBDA_ZERO_INVERSE_EXPONENT:                     18/5
HCIZ_LAMBDA_ZERO_WITHIN_FINAL_52_OVER_15_ALLOWANCE:    FALSE
HCIZ_MAX_ROY_NODE_OPTIMIZED_INVERSE_EXPONENT:          18/5
HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:               OPEN
ACTUAL_RE6_DETERMINANT_LINE_ATTACHMENT:                OPEN
SCHANUEL_PROVED:                                       FALSE
```

## 1. The observation matrix

Put

```text
V_(A,B)=Q[Z,W]_(deg_Z<=A,deg_W<=B),
S_U P(Z,W)=P(Z+U,2W),
L=partial_Z+W partial_W,
epsilon(P)=P(0,1).                                    (1.1)
```

Index rows by `(m,h)` and columns by `(i,j)`.  On the monomial `Z^iW^j`,

```text
J_(m,h;i,j)(U)
 =2^(mj) sum_(a=0)^min(h,i)
   binom(h,a) (i)_a (mU)^(i-a) j^(h-a).              (1.2)
```

Thus every entry lies in `Z[U]`, has degree at most `i`, and the determinant
lies in `Z[U]`.  Its degree satisfies the safe bound

```text
deg D_(A,B) <= (B+1) A(A+1)/2.                        (1.3)
```

The bound need not be an equality.  For example `deg D_(2,1)=4`, whereas
the right side of (1.3) is `6`.

## 2. Exact constant coefficient

At `U=0`, only the summand `a=i` in (1.2) survives, and it is zero unless
`i<=h`.  Therefore

```text
J_(m,h;i,j)(0)=2^(mj) (h)_i j^(h-i),  i<=h.          (2.1)
```

Order row blocks by `h` and column blocks by `i`.  Equation (2.1) makes the
matrix block lower triangular.  Every diagonal block `h=i` is

```text
h! V_B,       V_B=(2^(mj))_(0<=m,j<=B).              (2.2)
```

The ordinary Vandermonde determinant is

```text
det V_B=product_(0<=j<k<=B)(2^k-2^j) != 0.           (2.3)
```

Taking the product of the diagonal-block determinants proves (0.1).  In
particular `D_(A,B)` is never the zero polynomial.

There is an important typing point.  At `U=0`, `S_0` has no additive Jordan
translation, yet `J_(B+1,A)(0)` is invertible because its `L`-jets still
contain `partial_Z`.  Hence `D_(A,B)` is a discriminant of the **combined
orbit-plus-jet observation map**, not a discriminant of `S_U` alone.  It
must not be used to claim that orbit powers by themselves expose additive
generalized eigenvectors.

## 3. Why the actual step never resonates

Every root of a nonzero polynomial in `Z[U]` is algebraic.  Since (0.1)
shows that `D_(A,B)` is nonzero, every transcendental `U` avoids its finite
root set.  If `log 2` were a nonzero algebraic number, Lindemann's theorem
would make `exp(log 2)=2` transcendental, a contradiction.  Thus `log 2` is
transcendental and (0.2) follows simultaneously for all finite `A,B`.

This is qualitative nonresonance only.  As `A,B` grow, the assertion gives
no lower bound for `|D_(A,B)(log 2)|`.  A stable analytic inverse would need
a scale-uniform transcendence measure or a direct total-positivity estimate.
Neither is supplied here.

Algebraic exceptional steps really occur.  In the ordering used by the
checker,

```text
D_(1,1)(U)=1-2U^2,
D_(1,2)(U)=4(4U-3)(12U^2-4U-3).                      (3.1)
```

Thus `U=1/sqrt(2)` and `U=3/4` are genuine nonzero resonances.  The condition
`U!=0` is not a substitute for `D_(A,B)(U)!=0`.

## 4. The global exterior tool

Let `n=(A+1)(B+1)`.  Define the **global exterior spectral discriminant
certificate** (GESD) to be the top exterior identity

```text
wedge^n J_(B+1,A)(U)
 =D_(A,B)(U) : det V_(A,B) -> det O_(A,B).           (4.1)
```

It has three exact uses.

1. Over `Q(U)`, it proves the full raw rectangle is an isomorphism.
2. After specializing at `U=log 2`, it proves the real/complex observation
   map has full rank.
3. If an actual RE-6 endpoint factors through the **whole determinant line**,
   functoriality gives `det(FJ)=det(F)D_(A,B)` and charges the spectral
   discriminant once.

The third use is conditional on the endpoint really consuming (4.1).  It is
not available merely because a proof later mentions a determinant.

For `r<n`, `wedge^r J` is a matrix of `r`-minors, not multiplication by
`D_(A,B)`.  To recover labelled coefficient blocks one must use `J^-1`; over
an integral specialization its denominator is controlled by the largest
Smith invariant, and over `Z[U]` one must at least localize on a relevant
determinantal ideal.  The scalar example

```text
J=diag(1,...,1,d)                                    (4.2)
```

already shows the distinction: the forward top wedge costs one scalar `d`,
while extracting the last labelled coordinate costs `1/d`.  Exterior
notation does not remove that inverse.

## 5. Once-paid height and its boundary

Let `Hpoly(D)` denote the maximum absolute coefficient.  From (1.2), an
entry has degree at most `A` and coefficient logarithm

```text
O(B^2+A log(A+B+2)).                                 (5.1)
```

Expanding one determinant coefficient and counting at most `n!` permutations
and `(A+1)^n` degree choices gives

```text
log Hpoly(D_(A,B))
 =O(n[B^2+A log(A+B+2)+log n]).                      (5.2)
```

Equivalently,

```text
log Hpoly(D)=O(A B^3+A^2 B log(A+B+2)).              (5.3)
```

The exact constant term (0.1) shows that these bulk spectral/factorial
scales are genuine, not solely an artifact of determinant expansion:

```text
log |D(0)|
 =Theta(A B^3+B A^2 log(A+2))                        (5.4)
```

away from trivial bounded `A` or `B` regimes.

At `A=N^(6/5+o(1))`, `B=N^(3/5+o(1))`, both main terms have exponent `3`.
Hence GESD is more expensive than one Hermite projector (`12/5`) but is
still below the current final determinant allowance:

```text
3 < 52/15,        3 > 12/5,        3 > 27/20.        (5.5)
```

This creates a precise possible RE-6 route: carry the formal determinant
line to the final same-object consumer and pay its height there.  It cannot
be inserted into each Roy-small row, and it cannot be repeated over blocks.
Specialization at `log 2` also changes an arithmetic polynomial into a
transcendental real scalar; the formal-height estimate (5.2) is not a bound
for its inverse norm.

## 6. Exact bi-confluent HCIZ normalization at `U=log 2`

The flow-compatible step has more structure than an arbitrary
specialization.  Put

```text
r=A+1,       s=B+1,       n=rs,
x_m=m log 2, 0<=m<s,      y_j=j, 0<=j<s.             (6.1)
```

Then

```text
Z^i W^j along (Z,W)=(x,e^x) is x^i e^(jx),
x^i e^(jx)=partial_y^i e^(xy)|_(y=j).                (6.2)
```

Consequently the actual matrix is exactly the double confluent kernel matrix

```text
J_(m,h;i,j)(log 2)
 =partial_x^h partial_y^i e^(xy)|_(x=x_m,y=y_j).     (6.3)
```

Let

```text
F_t=product_(k=0)^(t-1) k!,
Delta_s(z)=product_(0<=p<q<s)(z_q-z_p),              (6.4)
```

and let `X` (respectively `Y`) be the `n`-variable multiset in which every
`x_m` (respectively `y_j`) occurs `r` times.  Confluent Cauchy--Binet, or
equivalently the Schur expansion of the HCIZ numerator followed by collision
of equal variables, gives the exact identity

```text
D_(A,B)(log 2)
 =F_r^(2s) [Delta_s(x) Delta_s(y)]^(r^2)
  sum_lambda s_lambda(X)s_lambda(Y)
   / product_(a=1)^n (lambda_a+n-a)!.                (6.5)
```

The sum is over partitions of length at most `n`.  Formula (6.5) uses
ordinary derivatives on both sides.  Its normalization follows from

```text
det(f_q(z_p+epsilon t_a))
 ~epsilon^(r(r-1)/2) Delta_r(t)
   det(f_q^(h)(z_p)/h!)_(h=0,...,r-1).               (6.6)
```

Thus converting the divided derivatives produced by collision to the
ordinary derivatives in (6.3) contributes `F_r` per cluster on each side,
hence `F_r^(2s)`.  If one side is Hasse-normalized, one factor `F_r^s` is
removed; if both sides are Hasse-normalized, `F_r^(2s)` is removed.  These
normalizations must not be mixed.

All variables in `X,Y` are nonnegative, so every Schur term in (6.5) is
nonnegative.  The `lambda=0` term is exactly `1/F_n`.  Since

```text
Delta_s(y)=F_s,
Delta_s(x)=(log 2)^(s(s-1)/2) F_s,                  (6.7)
```

we obtain the explicit no-cancellation lower bound

```text
D_(A,B)(log 2)
 >= F_r^(2s) F_s^(2r^2)
    (log 2)^(r^2 s(s-1)/2) / F_n.                   (6.8)
```

Equivalently, the normalized HCIZ integral is `F_n` times the Schur sum.
Jensen's inequality actually multiplies the right side of (6.8) by
`exp((sum X)(sum Y)/n)>=1`.  On the present scales its logarithm has exponent
only `3`, so it does not alter the leading obstruction below.

This proves positivity as well as nonresonance.  It is also a quantitative
bound, but it does not fit the present final budget.

Indeed the Barnes-factorial estimate

```text
log F_t=(t^2/2)log t-(3/4)t^2+O(t log(t+2))          (6.9)
```

shows that the logarithm of the reciprocal of the right side of (6.8) has
leading term

```text
(n^2/2) log(r/s)+O(n^2+r^2 s log(r+2)).              (6.10)
```

For the actual scales `r=N^(6/5+o(1))`, `s=N^(3/5+o(1))`, this has power
exponent

```text
2(6/5+3/5)=18/5=54/15 > 52/15.                      (6.11)
```

The excess is not caused by signs or cancellation: (6.5) is a positive
series.  It comes from retaining only its first term.  Higher Schur terms
may substantially strengthen the bound, but doing so requires a uniform
HCIZ/Schur saddle estimate in this highly confluent, unbalanced regime.

There is a second possible repair, but it is an ownership theorem rather
than a change of notation.  A finite-place Hasse/Smith endpoint would have to
show that the **same top exterior class** is divisible by precisely the
factorial quotient represented by `F_n` in (6.8), after the chosen ordinary
versus Hasse normalizations.  Existing Hasse saturation and Fitting
statements do not identify such a rank-`n` same-object divisor.  Dividing the
rows by `h!` merely removes `F_r^s`; it does not cancel `F_n`, and makes the
raw archimedean lower bound weaker.  We call the missing assertion the
**bi-confluent HCIZ owner split**.

Accordingly formula (6.8) proves a quantitative lower bound, but only at the
supercritical inverse exponent `18/5`.  A quantitative lower bound inside
the required `52/15` allowance remains open.

### 6.1 Using the full Roy node window

The square need not use exactly `s=B+1` nodes and `r=A+1` jets per node.
Assume for clarity that `R` divides `n=rs`, put `H=n/R`, and use

```text
0<=m<R,        0<=h<H.                               (6.12)
```

At the flow-compatible step this is a bi-confluent `e^(xy)` minor with
`R` row nodes of multiplicity `H` and `s` column nodes of multiplicity `r`.
The same calculation gives

```text
det J_(R,H-1)(log 2)
 >= F_H^R F_r^s F_R^(H^2) F_s^(r^2)
    (log 2)^(H^2 R(R-1)/2) / F_n.                   (6.13)
```

Unequal multiplicities differing by one give the analogous formula when
`R` does not divide `n`.  Thus the larger established Roy node window can
reduce the constant in the HCIZ loss.  With

```text
R=N^(33/50+o(1)),       H=n/R=N^(57/50+o(1)),        (6.14)
```

the jet depth still fits below `N^(32/25+o(1))`.  The leading reciprocal
logarithm from (6.13) is

```text
(n^2/2)[log n-log R-log s]+O(n^2)
 =(n^2/2)log(r/R)+O(n^2),                            (6.15)
```

whose positive `log N` coefficient drops from `3/10` to `27/100`.  Its
power exponent remains `18/5`, however.  Maximizing the current node count
therefore improves the constant but does not enter the `52/15` allowance.

## 7. Conditional RE-6 interface

GESD closes the spectral part of RE-6 only after all of the following are
proved on the actual endpoint:

```text
GESD-1  the endpoint consumes the full top exterior line, not labelled
        blocks or a lower exterior power;
GESD-2  the Roy-small construction supplies the n independent columns or
        the equivalent determinant-line class on the same object;
GESD-3  primitive-content removal and the product formula charge (5.2)
        exactly once inside the final 52/15 allowance;
GESD-4  specialization U=log 2 has a sufficient quantitative norm bound,
        either by a stronger positive-Schur estimate or by an exact
        same-object bi-confluent HCIZ owner split, or the argument remains
        over the relative U-coordinate;
GESD-5  the resulting exterior class maps nontrivially to the marked REMBT
        edge and retains the selected complex branch.
```

This note proves the algebraic nonresonance and the formal once-paid budget,
but none of `GESD-1`--`GESD-5` is presently attached to the actual RE-6
consumer.  It therefore supplies a new, sharply typed tool rather than a
Schanuel proof.
