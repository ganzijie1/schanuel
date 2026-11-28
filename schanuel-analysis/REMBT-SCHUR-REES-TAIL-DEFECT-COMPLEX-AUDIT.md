# Schur--Rees tail defect complex audit

Date: 2026-11-28

## 0. Verdict

The lambda-zero factorial endpoint extends to an exact **truncated**
Schur--Rees defect complex.  The extension separates three quantities which
must not be identified:

1. the universal local length of each Schur cell;
2. the reduced local length after evaluating that cell at the confluent
   node multisets;
3. the still smaller denominator after summing all cells of one weight.

For a partition `lambda` of length at most `n`, put

```text
q_lambda
 =product_(i=1)^n (lambda_i+n-i)! / F_n
 =product_(i=1)^n product_(j=1)^(lambda_i)(n-i+j).   (0.1)
```

This is an integer.  The normalized lambda-cell has coefficient
`s_lambda(a)s_lambda(b)/q_lambda`.  A rank-one based comparison with
differential `q_lambda` owns its denominator before node evaluation.

The construction does not extend to a finite perfect complex containing the
entire Schur tail.  Already for `(A,B)=(1,1)`, the one-row cells have

```text
s_(d)(0,0,1,1)=d+1,
q_(d)=(d+3)!/3!.                                    (0.2)
```

For even `d`, the numerator is odd and the `2`-length of this one cell is
`v_2((d+3)!/6)=Theta(d)`.  Thus the cumulative `2`-length through weight
`K` is `Theta(K^2)`, while the complete tail has infinite local length.

```text
SCHUR_REES_TRUNCATED_TAIL_COMPLEX:                   CONSTRUCTED
LAMBDA_ZERO_LAYER_OWNER:                             C_F(n)
NONZERO_CELL_LOCAL_LENGTH:                           v_p(q_lambda/gcd(q_lambda,s_lambda(a)s_lambda(b)))
SAME_WEIGHT_GROUPED_LENGTH:                          v_p(denominator(sum_cell c_lambda))
FULL_TAIL_PERFECT_OVER_Z:                            FALSE
FULL_TAIL_TOTAL_LOCAL_LENGTH_FINITE:                 FALSE
TAIL_DEFECT_O_N_27_OVER_20:                          FALSE_WITHOUT_CUTOFF_OR_NUCLEAR_COMPLETION
CUTOFF_K_SUPERCRITICAL_THRESHOLD:                    K>=N^(27/40+epsilon)
FORMAL_GESD_POLYNOMIAL_IDENTIFIED_WITH_REES_FAMILY:  FALSE
PADIC_LOG2_SAME_OBJECT_USED:                         FALSE
BASED_MAP_TO_ACTUAL_FULL_GESD:                       OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Integral Schur--Rees lattice

Let `Lambda_n` be the set of partitions of length at most `n`.  Use a
formal Rees parameter `T` and the free Schur-cell module

```text
S_(<=K)=direct_sum_(lambda in Lambda_n, |lambda|<=K) Z e_lambda.
```

Define a second lattice in `S_(<=K) tensor Q` by

```text
S^dp_(<=K)=direct_sum_lambda (1/q_lambda) Z e_lambda. (1.1)
```

The inclusion `S_(<=K) -> S^dp_(<=K)` is diagonal in the displayed bases.
Its nonzero tail is the two-term based complex

```text
C_tail^(<=K)
 =direct_sum_(1<=|lambda|<=K)
   [Z e_lambda --q_lambda--> Z e_lambda^dp].         (1.2)
```

This is a finite perfect complex for every finite `K`; its lambda-cell Smith
factor is exactly `q_lambda`.  Add the previously constructed

```text
C_F(n)=[M_n --diag(0!,..., (n-1)!)--> Gamma_n]       (1.3)
```

as the weight-zero global sequence comparison.  Equations (1.2)--(1.3)
give the filtered endpoint

```text
C_SR^(<=K)=C_F(n) direct_sum C_tail^(<=K).           (1.4)
```

The associated graded weight zero is owned by `C_F(n)` and has determinant
section `F_n`; every positive weight has its own section `q_lambda`.  No
Hasse collision factor occurs in (1.4).

## 2. Based map to the truncated exponential kernel

For integer node multisets `a=(a_i)` and `b=(b_j)`, scale the first multiset
by `T`.  Exterior Cauchy--Binet gives the identity in `Q[[T]]`

```text
det(exp(T a_i b_j))
 =T^N Delta(a)Delta(b)/F_n
  sum_(lambda in Lambda_n)
    s_lambda(a)s_lambda(b) T^|lambda|/q_lambda,      (2.1)
N=n(n-1)/2.
```

The based map on the lambda summand of (1.2) is

```text
ev_(a,b): e_lambda^dp
 |-> s_lambda(a)s_lambda(b) T^|lambda|/q_lambda.     (2.2)
```

Together with the weight-zero map from `C_F(n)`, (2.2) maps (1.4) to the
order-`K` Schur--Rees truncation of the *exponential-kernel* determinant.
It is a map over the rational Rees ring with explicitly recorded integral
source and target lattices.  It is not a map to the full formal GESD
polynomial `D_(A,B)(U)`.

For one cell, saturation after evaluation changes its local length to

```text
ell_(p,lambda)(a,b)
 =max(0, v_p(q_lambda)
          -v_p(s_lambda(a)s_lambda(b)))
 =v_p(q_lambda/gcd(q_lambda,s_lambda(a)s_lambda(b))). (2.3)
```

Cells of the same weight are independent in the Schur module.  If the
consumer forgets their labels and sums them to one scalar coefficient, the
correct smaller defect is

```text
c_d(a,b)=sum_(|lambda|=d)
 s_lambda(a)s_lambda(b)/q_lambda,
ell_(p,d)^grp=v_p(denominator(c_d)).                 (2.4)
```

Summing (2.3) over cells after already using (2.4) would double count.

## 3. Three exact small geometries

For the bi-confluent Roy geometry set

```text
r=A+1, s=B+1, n=rs,
a=b=(0 repeated r, 1 repeated r, ..., s-1 repeated r). (3.1)
```

The checker evaluates Schur polynomials by the integral Jacobi--Trudi
determinant.  The grouped coefficient denominators for weights `0,...,8`
are:

```text
(A,B)=(1,1), n=4:
1, 1, 15, 5, 560, 5040, 75600, 18900, 2851200.

(A,B)=(1,2), n=6:
1, 1, 35, 35, 280, 28, 145530, 121275, 1210809600.

(A,B)=(2,1), n=6:
1, 2, 70, 280, 105, 280, 970200, 5174400, 134534400.
```

Thus same-weight addition produces real cancellations, but it does not make
the tail integrally unimodular.  In particular, checking only weight one
would give a false positive in the first two geometries.

For `(1,1)`, (0.2) proves unbounded evaluated cell denominators without any
computation.  For `(2,1)`, the multiset contains three zeroes and three ones,
so

```text
s_(d)=binom(d+2,2), q_(d)=(d+5)!/5!,                (3.2)
```

and the same factorial-over-polynomial defect persists.  For `(1,2)`, the
largest node is `2`; the elementary bound

```text
h_d(a)<=binom(n+d-1,d) 2^d                          (3.3)
```

shows that the factorial part of `(n)_d` eventually dominates the square of
the one-row numerator.  Hence all three small geometries have an infinite
cellwise tail defect.

## 4. Local cost and the 27/20 gate

For a finite truncation define

```text
L_p^cell(K)=sum_(1<=|lambda|<=K) ell_(p,lambda),
L_p^grp(K) =sum_(d=1)^K ell_(p,d)^grp.               (4.1)
```

These answer different consumer questions.  The first preserves Schur
labels; the second is allowed only after the actual endpoint is proved to
factor through the scalar weight-sum map.

The one-row subcomplex of `(1,1)` already gives, for even `d`,

```text
ell_(2,(d))=v_2((d+3)!/6)=d-O(log d),
sum_(even d<=K) ell_(2,(d))=Theta(K^2).              (4.2)
```

Consequently a cutoff `K=N^(kappa+o(1))` has a certified cellwise lower
cost of power `2 kappa`.  It exceeds the local `27/20` allowance whenever

```text
kappa>27/40.                                        (4.3)
```

This does not assert that an analytic approximation needs such a cutoff.
It gives the exact interface a future argument must prove: either

1. a cutoff `K=o(N^(27/40))` plus a rigorous archimedean treatment of the
   omitted tail;
2. a scalar grouped consumer with a separately bounded `L_p^grp(K)`; or
3. a nuclear/weighted completion whose determinant theory does not sum the
   cellwise finite lengths.

Without one of these, the complete direct sum has infinite `2`-length and
cannot be `o(N^(27/20))`.

## 5. Why this is not yet a full-GESD map

The Rees family in (2.1) varies the actual exponential kernel
`exp(Ta_i b_j)`.  The formal GESD polynomial `D_(A,B)(U) in Z[U]` instead
keeps the multiplicative orbit equal to `2^(mj)` while varying the additive
translation `mU`.  The two objects agree only at the real point

```text
U=log 2.                                             (5.1)
```

They are not one algebraic family over `Z[U]`.  Since `log 2` is
transcendental, (5.1) supplies no number-field prime ideals and no canonical
`p`-adic specialization of the same section.  This construction therefore
uses no `p`-adic logarithm of `2`; choosing one independently would not close
the square.

The remaining exact gate is a based comparison from a controlled completion
of (1.4) to the actual full GESD section at the archimedean specialization,
together with a product-formula object which owns the local lengths.  That
comparison is open.  The present complex is a valid truncated
exponential-kernel tool and a rigorous obstruction to treating the full
Schur tail as a finite, cost-free correction.

