# T2--T4 central evaluation lattice: Smith form and saturated certificate comparison

Date: 2026-11-25

## 1. Result

Let

```text
P_(A,B)=span_Z{X^kY^m:0<=k<=A,0<=m<=B}
```

and let the central divided-jet evaluation be

```text
V_0(P)_(j,r)=partial_X^r P(j,2^j)/r!,
0<=j<=B, 0<=r<=A.                                    (1)
```

Put

```text
d_k=2^(k(k-1)/2) product_(h=1)^k(2^h-1),
0<=k<=B.                                              (2)
```

Then:

1. the Smith form of `V_0` contains `d_k` exactly `A+1` times for every
   `k=0,...,B`;
2. the saturation of `V_0(P_(A,B))` in the ordinary jet lattice is the full
   ordinary jet lattice;
3. the full transverse cokernel has exponent `d_B`, independently of `A`;
4. after the consecutive-color difference `Delta`, the polynomial constant
   maps primitively to `e_(0,0)`;
5. consequently the rank-one certificate quotient, its positive output
   generator, and its minimum source norm are unchanged exactly.  The
   evaluation comparison costs no extra finite factor and no extra intrinsic
   archimedean factor in `CommonRoyCertificate`.

The distinction between items 3 and 5 is essential.  The full target lattices
are not integrally isomorphic, but the selected primitive certificate line is
already contained with index one.

## 2. Integral reduction to one geometric Vandermonde

In the monomial and jet bases, (1) has entry

```text
V_0[(j,r),(m,k)]
 =2^(jm) binom(k,r)j^(k-r).                           (3)
```

For each color `j`, let

```text
T_j[r,k]=binom(k,r)j^(k-r),       r<=k.               (4)
```

This is the divided-jet translation matrix.  It is integral upper
unitriangular and `T_j^(-1)=T_(-j)`.  With rows ordered by `(j,r)` and
columns by `(m,k)`, put

```text
R=diag(T_0^(-1),...,T_B^(-1)),
W_B[j,m]=2^(jm).
```

Then

```text
R V_0=W_B tensor I_(A+1).                             (5)
```

Thus every dependence on the additive jet length is an integral direct-sum
repetition.  The Smith problem is exactly the geometric Vandermonde problem
at nodes `1,2,4,...,2^B`.

## 3. Exact Smith form of the geometric Vandermonde

Use the monic Newton polynomials

```text
n_k(Z)=product_(i=0)^(k-1)(Z-2^i).                   (6)
```

Their coefficient change from `1,Z,...,Z^B` is integral upper triangular
with diagonal one.  At the geometric nodes,

```text
n_k(2^j)=0,                         j<k,
n_k(2^j)=d_k [j choose k]_2,        j>=k,             (7)
```

where

```text
[j choose k]_2
 =product_(i=0)^(k-1)(2^j-2^i)/(2^k-2^i)             (8)
```

is the Gaussian binomial coefficient.  The matrix
`Q_B=([j choose k]_2)` is integral lower unitriangular.  If `C_B` is the
Newton coefficient change and `D_B=diag(d_0,...,d_B)`, then

```text
Q_B^(-1) W_B C_B=D_B                                (9)
```

with both outside matrices in `GL_(B+1)(Z)`.  Moreover

```text
d_(k+1)/d_k=2^k(2^(k+1)-1),                          (10)
```

so `d_k` divides `d_(k+1)`.  Equation (9) is already the Smith form.
Combining (5) and (9) proves

```text
SNF(V_0)=direct_sum_(k=0)^B d_k I_(A+1).             (11)
```

In particular,

```text
coker(V_0)
 =direct_sum_(k=0)^B (Z/d_k Z)^(A+1),
exp coker(V_0)=d_B.                                  (12)
```

The earlier determinant-six example is `d_2=6`.

The exact size of the exponent is

```text
d_B=2^(B(B-1)/2) product_(h=1)^B(2^h-1),             (13)
2^(B(B-1)) <= d_B < 2^(B^2).                         (14)
```

Thus even the full-lattice exponent has logarithmic cost `O(B^2)`, with no
factor `A+1`.  The order of the cokernel does have an `A+1` power, but the
order is not the rank-one finite invariant and must not be charged.

## 4. Minimal common saturated refinement

Let

```text
Lambda_P=P_(A,B),
Lambda_J=direct_sum_(j=0)^B direct_sum_(r=0)^A Z e_(j,r).
```

Regard both in the common rational jet space through `V_0`.  Since `V_0` is
square and nonsingular,

```text
Sat_(Lambda_J)(V_0 Lambda_P)=Lambda_J.                (15)
```

This is the smallest saturated target lattice containing the evaluated
polynomial lattice.  Equivalently, on the polynomial side the smallest
refinement on which evaluation is an integral isomorphism is

```text
Lambda_P^#=V_0^(-1)Lambda_J,
Lambda_P^#/Lambda_P ~= Lambda_J/V_0Lambda_P.          (16)
```

In the Smith coordinates of (11), (16) simply allows `1/d_k` in each of the
`A+1` copies of the `k`-th Newton direction.  Calling the original lattices
integrally isomorphic would therefore be false.

## 5. Primitive certificate line has no finite loss

Let `Delta` be the integral consecutive-color difference, applied on every
jet layer:

```text
(Delta y)_(0,r)=y_(0,r),
(Delta y)_(j,r)=y_(j,r)-y_(j-1,r).                   (17)
```

It lies in `GL_Z` and

```text
iota=Delta V_0,
iota(1)=e_(0,0).                                     (18)
```

Now let an integral relation-free Macaulay map be

```text
Phi_P:X_Z -> Lambda_P
```

and define its corrected saturated jet realization by

```text
Phi_J=iota Phi_P:X_Z -> Lambda_J.                    (19)
```

Because `iota` is injective over `Q` and satisfies (18), one has exact
equalities of integral source subsets:

```text
ker Phi_J=ker Phi_P,
Phi_J^(-1)(Z e_(0,0))=Phi_P^(-1)(Z*1).               (20)
```

Furthermore, if `Phi_P(x)=a*1`, then

```text
Phi_J(x)=a e_(0,0)                                   (21)
```

with the same integer `a`, and conversely.  Hence the two rank-one
certificate quotients are literally the same quotient of the same source
lattice:

```text
Phi_P^(-1)(Z*1)/ker Phi_P
 =Phi_J^(-1)(Z e_(0,0))/ker Phi_J.                   (22)
```

Their positive image generators are equal.  Therefore:

> The finite content cost of central evaluation and saturation on the
> primitive constant certificate line is exactly `1`, not `d_B`.

The group (12) is entirely a transverse full-target obstruction as far as
this rank-one line is concerned: its selected generator `e_(0,0)` is already
in the image.  Multiplying the CommonRoyCertificate finite divisor by `d_B`
would double-count an obstruction absent from (22).

If a later theorem needs an isomorphism of the **whole** endpoint complex,
then `d_B` is a valid annihilating exponent for this layer.  In a nonsplit
extension with other endpoint defects, exponents compose multiplicatively;
one may use `d_B D_fixed`.  That full-complex fallback is distinct from the
rank-one conclusion above.

## 6. Archimedean norm: intrinsic cost and coordinate cost

Put any fixed Euclidean norm on the source `X_R`.  Equations (20)--(21) show
that the two affine solution sets are identical:

```text
{x:Phi_P x=1}={x:Phi_J x=e_(0,0)}.                   (23)
```

Consequently

```text
min_(Phi_P x=1)||x||_2
 =min_(Phi_J x=e_(0,0))||x||_2.                      (24)
```

This is exact, not a condition-number estimate.  Thus the additional
intrinsic archimedean cost in the rank-one quotient norm is also exactly
`1`.  The target coordinate change is harmless only because the target and
the target vector are transported together while the source metric is left
unchanged.

For diagnostics, or for a proof which insists on comparing ambient target
Euclidean coordinates, there is nevertheless an explicit condition bound.
The translation blocks in (4) satisfy

```text
||T_j^(+-1)||_2 <=sqrt(A+1)(B+1)^A.                  (25)
```

The geometric matrix has

```text
||W_B||_2 <=(B+1)2^(B^2).                            (26)
```

The columns of `W_B^(-1)` are the coefficients of the Lagrange cardinal
polynomials.  Since all their roots are positive, the absolute coefficient
sum of the `j`-th column is exactly

```text
product_(i!=j)(1+2^i)/|2^j-2^i|.                    (27)
```

Using `log(1+x)<=x` and `-log(1-x)<=2x` for `0<=x<=1/2` gives uniformly

```text
||W_B^(-1)||_2 <=e^7.                                (28)
```

Finally,

```text
||Delta||_2<=2,       ||Delta^(-1)||_2<=B+1.          (29)
```

Combining (25)--(29) yields the conservative coordinate estimate

```text
cond_2(iota)
 <=2 e^7 (A+1)(B+1)^(2A+2) 2^(B^2),                 (30)

log cond_2(iota)
 <=B^2 log 2+(2A+2)log(B+1)+log(A+1)+7+log 2.        (31)
```

This lies inside the existing T2 allowance.  It is a fallback ambient
coordinate comparison, not a factor to be added to the intrinsic equality
(24).

## 7. Corrected CommonRoyCertificate interface

For the relation-free one-axis central-evaluation layer, the common object
should be defined using (19):

```text
CommonRoyCertificate_eval:
  source lattice                 X_Z;
  saturated target lattice       Lambda_J;
  integral map                   Phi_J=Delta V_0 Phi_P;
  primitive target               Z e_(0,0);
  quotient                       Q=Phi_J^(-1)(Z e)/ker Phi_J;
  positive generator             a(Phi_J)=a(Phi_P);
  archimedean quotient norm       the unchanged source norm.             (32)
```

Equations (20)--(24) prove that (32) carries exactly the same certificate,
finite generator, and minimum-norm representative as the polynomial model.
The full-lattice Smith data (11)--(14) remains available for any later
chain-level comparison, but it contributes neither a finite nor an infinite
factor to this rank-one interface.

This closes only the central evaluation/saturation component.  The relation
resolution, the transferred four faces, and the T2 bulk-cokernel descent
still have to be shown to act on the same map (32).

## 8. Reproducer

`computations/t2_t4_evaluation_smith.py` verifies exactly:

1. the integral factorization (5) and (9) on a bounded two-parameter grid;
2. the Smith diagonal independently through `B=8`;
3. the divisibility chain (10), exponent formula, and bounds (14);
4. the determinant-one outside transformations;
5. exact inverse norms on a separate geometric grid.

The proof of (11) is the uniform factorization above; the bounded Smith calls
are independent regression checks, not the basis of the theorem.
