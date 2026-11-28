# H3 Newton--log confluent endpoint audit

Date: 2026-11-28

## 0. Verdict

For the literal ordinary-jet matrix

```text
J[h;(j,r)]=(h)_r j^(h-r),
0<=h<T, 0<=j<M, 0<=r<q,                            (0.1)
```

the endpoint problem has an exact parameterized Hermite--Pade form.  Write

```text
f(x)=sum_(k<T) a_k binom(x,k),
b_(n,r)=Delta^n f^(r)(0).                           (0.2)
```

Then

```text
b_(n,r)=sum_(s>=r) a_(n+s)[t^s]log(1+t)^r.          (0.3)
```

The old ordinary jets are integral if and only if all `b_(n,r)` with
`0<=n<M, 0<=r<q` are integral.  Also

```text
f(M)=sum_(k<M) binom(M,k)a_k+a_M.                   (0.4)
```

Consequently endpoint absorption is equivalent to the existence of integer
polynomials `D_r(t)`, `deg D_r<M`, satisfying

```text
sum_(r=0)^(q-1) D_r(t)log(1+t)^r
   =t^M mod t^T.                                   (0.5)
```

This is the exact global rectangular Hermite--Pade staircase sought in the
previous audit.  It is not a fixed-width highest-difference fan: the
coefficients of `D_r` may occupy the whole interval `0,...,M-1`.

Let `Delta_T(B)` denote the gcd of the nonzero `T x T` minors of an integer
matrix `B`.  If `e_M=(M^h)_(0<=h<T)` and `J^+=(J|e_M)`, the exact endpoint
order is

```text
d_(q,M,T)=Delta_T(J)/Delta_T(J^+).                  (0.6)
```

Equivalently, `d_(q,M,T)` is the least positive `d` for which (0.5) holds
with `d t^M` on the right.  Hence the exact 2-adic denominator formula is

```text
v_2(d_(q,M,T))
 =min_I v_2(det J_I)-min_K v_2(det J^+_K),          (0.7)
```

where `I,K` range over full-rank `T`-column sets.  Formula (0.7) is a
confluent determinantal-divisor formula, not yet a closed expression in
`q,M`.  It correctly includes the ordinary-derivative factorial layers that
an ordinary Bhargava point `p`-ordering omits.

Exact HNF/SNF computation at `T=M+q+3` now gives

```text
d_(q,M,M+q+3)=1
for 4<=q<=20 and q<=M<=q+2.                         (0.8)
```

Thus the exact 2-adic denominator is `2^0` in all 51 audited cases, and in
fact there is no denominator at any prime.  This substantially extends the
previous range `q<=8`.  It remains computational evidence, not a proof of
(0.8) for every `q`.

```text
NEWTON_DERIVATIVE_LOG_CONVOLUTION:                  PROVED
ENDPOINT_EQUALS_SINGLE_NEWTON_COEFFICIENT_MOD_OLD: PROVED
INTEGER_ENDPOINT_IFF_INTEGER_LOG_HPADE_IDENTITY:   PROVED
EXACT_ENDPOINT_ORDER_DETERMINANTAL_FORMULA:        PROVED
EXACT_2ADIC_DENOMINATOR_VARIATIONAL_FORMULA:       PROVED
H3_LITERAL_INTEGRAL_ABSORPTION_Q4_TO_Q20:          VERIFIED
H3_6_6_15_LOG_HPADE_CERTIFICATE:                   PROVED
ORDINARY_BHARGAVA_POINT_ORDERING_DIRECTLY_APPLIES: FALSE
GENERAL_H3_INTEGRAL_ENDPOINT_THEOREM:              OPEN
GENERAL_H3_SUBCRITICAL_CERTIFICATE_HEIGHT:         OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Newton coordinates and ordinary derivatives

The Newton expansion in (0.2) is unique.  Values at the first `M` nodes and
Newton coefficients are related by the integral unimodular triangular maps

```text
f(j)=sum_(n<=j) binom(j,n)a_n,
a_n=Delta^n f(0).                                  (1.1)
```

Therefore the value rows at `0,...,M-1` are integrally equivalent to
`a_0,...,a_(M-1)`.

Use the formal generating identity

```text
(1+t)^x=sum_(k>=0) binom(x,k)t^k.                   (1.2)
```

Differentiating `r` times with respect to `x` gives

```text
f^(r)(x)
 =sum_k a_k [t^k](1+t)^x log(1+t)^r.               (1.3)
```

The coefficient of `binom(x,n)` in (1.3) is exactly the right side of
(0.3).  Taking the `n`th forward difference at zero proves (0.3).
The map between

```text
(f^(r)(0),...,f^(r)(M-1))
```

and `(b_(0,r),...,b_(M-1,r))` is again the integral binomial transform
(1.1).  No Hasse derivative or divided-power lattice has been introduced.

Finally, substituting `x=M` in the Newton expansion kills every
`binom(M,k)` with `k>M` and gives (0.4).  Once the old values are integral,
endpoint integrality is exactly the single question `a_M in Z`.

## 2. Exact Hermite--Pade equivalence

Write

```text
D_r(t)=sum_(n=0)^(M-1) d_(n,r)t^n.                 (2.1)
```

By (0.3),

```text
sum_(n,r)d_(n,r)b_(n,r)
 =sum_(k<T) a_k [t^k]
    {sum_r D_r(t)log(1+t)^r}.                       (2.2)
```

Thus (0.5) is equivalent to the integral functional identity

```text
a_M=sum_(n,r)d_(n,r) Delta^n f^(r)(0).             (2.3)
```

Combining (2.3) with (0.4) proves endpoint absorption.

Conversely, suppose an integral ordinary-jet endpoint certificate has
coefficients `c_(j,r)`.  Subtract from its value coefficients the standard
degree-`<M` endpoint formula

```text
f(M)=sum_(j=0)^(M-1)(-1)^(M-1-j)binom(M,j)f(j)      (2.4)
```

and apply the integral binomial transform

```text
d_(n,r)=sum_(j=n)^(M-1)c_(j,r)binom(j,n).           (2.5)
```

For `r=0`, use the value coefficients after the subtraction in (2.4).
Equation (2.2) then forces (0.5).  The inverse transform is also integral,

```text
c_(j,r)=sum_(n=j)^(M-1)(-1)^(n-j)binom(n,j)d_(n,r),(2.6)
```

so (0.5) and the literal certificate are integrally equivalent, not merely
rationally equivalent.

## 3. Explicit `(q,M,T)=(6,6,15)` logarithmic certificate

The literal certificate from the previous audit becomes the following
polynomials under (2.5):

```text
D_0=-6t^3-9t^4-5t^5,
D_1=18t^2+36t^3+22t^4+4t^5,
D_2=-18t-45t^2-62t^3-48t^4-13t^5,
D_3=6+18t+27t^2+24t^3+12t^4+3t^5,
D_4=12t+30t^2+24t^3+6t^4,
D_5=6+18t+19t^2+8t^3+t^4.                         (3.1)
```

Exact rational series arithmetic proves

```text
sum_(r=0)^5 D_r(t)log(1+t)^r=t^6 mod t^15.          (3.2)
```

Formula (3.1) displays the global staircase directly.  Its support starts at
different lower orders for different powers of `log(1+t)` and reaches the
top allowed degree five.  The coefficients are integral even though the
individual logarithmic Taylor coefficients are not.

## 4. Exact denominator and the role of `p`-orderings

Let

```text
L=col_Z(J) subset Z^T.                              (4.1)
```

Because `J` has row rank `T`, the index of `L` in `Z^T` is the top
determinantal divisor `Delta_T(J)`.  Adjoining the endpoint produces
`L^+=L+Z e_M`, whose index is `Delta_T(J^+)`.  Therefore

```text
[L^+:L]=[Z^T:L]/[Z^T:L^+]
       =Delta_T(J)/Delta_T(J^+),                    (4.2)
```

which proves (0.6).  The quotient `L^+/L` is cyclic, generated by the
endpoint class, so its order is exactly the least multiplier in the
Hermite--Pade identity.  Taking `p`-adic valuations gives (0.7).

Bhargava's ordinary `p`-ordering theory computes characteristic ideals for
point evaluation and is the right conceptual model for (4.2).  The present
matrix, however, contains **ordinary derivatives**.  Replacing them with
Hasse derivatives divides the `r`th derivative column by `r!` and changes
the integral lattice, especially at `p=2`.  Hence the ordinary point
factorial cannot be cited as a proof of (0.8).  A valid closed proof needs a
confluent/differential ordering whose successive factorials reproduce the
determinantal divisors in (4.2).

There is a useful monotonicity that follows without such a theory.  An
identity at width `M` and order `T`, shifted by one node, is an identity for
the endpoint `M+1` using nodes `1,...,M` at the **same** order.  Therefore

```text
d_(q,M+1,T) divides d_(q,M,T).                      (4.3)
```

This propagates fixed-order certificates to the right, but it does not prove
the target staircase because its order also rises from `T` to `T+1` when
`M` rises.

## 5. Coefficient height

The binomial transforms (2.5)--(2.6) cost at most a factor `2^M` in the
coefficient `l_1` norm.  Thus Newton--log and literal certificate heights
differ by only

```text
O(M)                                                   (5.1)
```

in logarithmic scale.

A generic exact HNF/Cramer construction gives a much weaker bound.  Entries
of (0.1) satisfy

```text
log |J[h;(j,r)]|=O(T log(M+T)).                     (5.2)
```

Hadamard bounds on the required full-rank minors, followed by a standard
integer linear-system bound, give an endpoint certificate with

```text
log ||c||_infty=O(T^2 log(M+T)).                    (5.3)
```

whenever the endpoint class is zero.  This is an unconditional height bound
for the finite certificate extraction, but it is not subcritical at the
active asymptotic scale.  The small LLL coefficients found previously
(maximum 17 for `(6,6,15)`) are far below (5.3); no uniform theorem presently
explains that saving.

## 6. What remains to prove

The all-parameter H3 theorem is now the concrete statement

```text
For q>=4 and M>=q, the ideal

 {d in Z : exists D_0,...,D_(q-1) in Z[t], deg D_r<M,
             sum_r D_r log(1+t)^r=d t^M mod t^(M+q+3)}

is Z.                                                (6.1)
```

There are two exact routes:

1. construct `D_r` parametrically, proving (6.1) and estimating their
   coefficients;
2. develop a confluent ordinary-derivative `p`-ordering and prove that the
   two minima in (0.7) are equal for every prime.

Ordinary integer-valued-polynomial results support the second route but do
not by themselves account for the derivative factorials.  The report claims
neither a general proof of (6.1) nor the threefold redundancy oddness theorem.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_newton_log_confluent_endpoint.py
```

