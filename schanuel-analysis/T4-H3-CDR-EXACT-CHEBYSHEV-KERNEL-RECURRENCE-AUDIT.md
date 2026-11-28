# CDR exact Chebyshev loss and Sobolev-kernel recurrence audit

Date: 2026-11-28

## 0. Verdict

For

```text
N=floor(s^2/2),
H_R(s)=sup_(deg f<N) |f(s)|/sum_(0<=j,r<s)|f^(r)(j)|,
```

the continuous Chebyshev test admits the strictly sharper exact bound

```text
H_R(s) >= T_n(1+2/(s-1))/(s sum_(r<s) t_(n,r,s)),
n=N-1,
t_(n,r,s)=(2/(s-1))^r T_n^(r)(1).                 (0.1)
```

Using the exact factorization of `T_n^(r)(1)`, this gives

```text
log H_R(s) >= s^(3/2)-2s log s+O(s),               (0.2)
```

instead of the earlier explicit Chebyshev estimate with a
`-3s log s+O(s)` loss.  The leading `s^(3/2)` exponent is unchanged.

The full-jet Sobolev Christoffel kernel also has an exact nonnegative recurrence.
If `p_m` is the monic polynomial of degree `m` orthogonal for

```text
<f,g>_s=sum_(0<=j,r<s) f^(r)(j)g^(r)(j),
```

and `h_m=<p_m,p_m>_s`, then

```text
K_(s,m+1)(s,s)=K_(s,m)(s,s)+p_m(s)^2/h_m.          (0.3)
```

Every increment is a quotient of explicit squared integer determinants.
Thus the CDR problem has been reduced without cancellation to estimating a
sequence of nonnegative rational increments.  No quadratic lower bound or
subquadratic upper certificate follows yet.

```text
EXACT_CHEBYSHEV_JET_SUM_LOWER_BOUND:                PROVED
CHEBYSHEV_SUBLEADING_LOSS_2S_LOG_S:                 PROVED
FULL_JET_SOBLEV_KERNEL_NONNEGATIVE_RECURRENCE:       PROVED
KERNEL_INCREMENT_INTEGER_DETERMINANT_QUOTIENT:      PROVED
CDR_AND_KERNEL_EQUAL_UP_TO_FACTOR_S:                PROVED
ORDINARY_JACOBI_THREE_TERM_RECURRENCE_APPLIES:       FALSE
FULL_HESSENBERG_MULTIPLICATION_RECURRENCE:           PROVED
CDR_LOG_LOWER_OMEGA_S2:                             OPEN
CDR_LOG_UPPER_O_S3_2_POLYLOG:                       OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact Chebyshev jet sum

Put `n=N-1`,

```text
phi_s(x)=(2x-(s-1))/(s-1),
f_s(x)=T_n(phi_s(x)).                               (1.1)
```

The endpoint is

```text
f_s(s)=T_n(1+2/(s-1)).                              (1.2)
```

The sharp higher Markov inequality on `[-1,1]` gives, for every old node,

```text
|f_s^(r)(j)|
 <=(2/(s-1))^r T_n^(r)(1)=t_(n,r,s).               (1.3)
```

Summing (1.3), rather than replacing all derivatives by the coarsest common
majorant, proves (0.1).  The endpoint derivatives factor exactly as

```text
T_n^(r)(1)
 =product_(k=0)^(r-1)(n^2-k^2)/(2r-1)!! .          (1.4)
```

For the present `n` and every `s>=3`, consecutive terms satisfy

```text
t_(n,r+1,s)/t_(n,r,s)
 =2(n^2-r^2)/((s-1)(2r+1)) >1,  0<=r<s-1.          (1.5)
```

Consequently

```text
sum_(r<s)t_(n,r,s)<=s t_(n,s-1,s).                 (1.6)
```

Since `T_n(1+2/(s-1))>=exp(n alpha_s)/2`, where
`alpha_s=arcosh(1+2/(s-1))`, (0.1) and (1.6) imply

```text
log H_R(s) >= n alpha_s-log(2s^2)
 -(s-1)log(2/(s-1))-log T_n^(s-1)(1).              (1.7)
```

Here `n alpha_s=s^(3/2)+O(s^(1/2))`.  Formula (1.4), Stirling's formula,
and `s=o(n)` give

```text
log T_n^(s-1)(1)
 =2(s-1)log n-log((2s-3)!!)+O(1/s),                (1.8)
log((2s-3)!!)
 =(s-1)log(2(s-1))-(s-1)+O(log s).                 (1.9)
```

Substitution yields (0.2).  Relative to the old replacement
`T_n^(r)(1)<=n^(2r)`, the exact gain is

```text
log(product_(k=0)^(s-2)
 ((2k+1)n^2)/(n^2-k^2))=s log s+O(s).              (1.10)
```

This is a real improvement, but it is subleading compared with `s^(3/2)`.

## 2. Exact Sobolev-Christoffel recurrence

For `a,b>=0`, define the integer moments

```text
mu_(a,b)=sum_(0<=j,r<s)(a)_r(b)_r j^(a+b-2r),      (2.1)
```

with a summand zero if `r>a` or `r>b`.  Let

```text
G_m=(mu_(a,b))_(0<=a,b<m),   Delta_m=det G_m.       (2.2)
```

The jet sampling map is injective on polynomials of degree below `s^2`, so
`G_m` is positive definite and `Delta_m>0` for `m<=s^2`.  Gram--Schmidt gives

```text
h_m=Delta_(m+1)/Delta_m.                            (2.3)
```

The reproducing kernel is

```text
K_(s,m)(x,y)=sum_(q=0)^(m-1)p_q(x)p_q(y)/h_q.       (2.4)
```

Equation (0.3) follows immediately.  More explicitly, put

```text
D_m(x)=det[
 mu_(0,0) ... mu_(0,m)
 ...
 mu_(m-1,0) ... mu_(m-1,m)
 1          ... x^m
].                                                  (2.5)
```

Then `p_m(x)=D_m(x)/Delta_m`, and hence

```text
p_m(s)^2/h_m=D_m(s)^2/(Delta_m Delta_(m+1)).        (2.6)
```

All quantities on the right are integers before division.  The numerator is
a square and the denominator is positive, so there is no cancellation
between degree layers.  Cauchy--Binet further gives

```text
Delta_m=sum_(|I|=m) det(S_(I,[0,m)))^2,             (2.7)
```

where `S` is the ordinary-jet sampling matrix.  Thus the norm determinants
are themselves positive sums of squared confluent minors.

### 2.1 Why there is no ordinary three-term recurrence

The Sobolev inner product is positive, but multiplication by `x` is not
self-adjoint.  Already for `f=1` and `g=x`,

```text
<x f,g>_s-<f,x g>_s=<x,x>_s-<1,x^2>_s=s.          (2.8)
```

The difference is exactly the contribution of the first derivatives at the
`s` nodes.  More generally, on the jet vector at node `j`, multiplication by
`x` acts by the lower-bidiagonal block

```text
(S_j(xf))_r=j(S_j f)_r+r(S_j f)_(r-1).             (2.9)
```

This block is not symmetric.  Hence the usual Jacobi/Favard argument does not
give a three-term recurrence.  What always holds is only the full upper
Hessenberg expansion

```text
x p_m=p_(m+1)+sum_(q=0)^m
       (<x p_m,p_q>_s/h_q) p_q.                    (2.10)
```

Any shorter block recurrence therefore needs additional structure and must be
proved; it is not a formal consequence of Sobolev orthogonality.

## 3. Exact comparison with CDR

The kernel extremal identity is

```text
sqrt(K_(s,N)(s,s))
 =sup_(deg f<N)|f(s)|/(sum_(j,r)|f^(r)(j)|^2)^(1/2). (3.1)
```

There are `s^2` jets, so `||u||_2<=||u||_1<=s||u||_2`.  Therefore

```text
sqrt(K_(s,N)(s,s))/s <= H_R(s)
                       <=sqrt(K_(s,N)(s,s)).        (3.2)
```

The factor `s` is only logarithmic on the exponential scale.  Hence a sharp
exponential asymptotic for the positive sum (0.3) is equivalent to the CDR
exponential asymptotic.  What remains open is a uniform estimate for
`D_m(s)^2/(Delta_m Delta_(m+1))` in the transition range `m~s^2/2`.

## 4. What is and is not obtained

The exact recurrence rules out neither possible resolution of the current
height window.  In particular, positivity does not itself show that one
increment is exponentially large, and determinant integrality does not
control the denominator `Delta_m Delta_(m+1)`.  The following tempting
inferences are false as proofs:

```text
positive increments => log H_R=Omega(s^2);          FALSE
integer Gram determinants => a unit-size increment; FALSE
ordinary value-only Christoffel asymptotics apply;   FALSE
```

The next valid target is a two-sided asymptotic inequality for the determinant
quotients (2.6), preferably by a discrete Sobolev three-term or block
recurrence adapted to the simultaneous growth `m~s^2/2`.  In view of (2.8),
such a recurrence must be genuinely block/nonself-adjoint rather than the
ordinary Jacobi recurrence.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_cdr_exact_chebyshev_kernel_recurrence.py
```

The checker uses exact rational arithmetic.  It verifies the Chebyshev
derivative majorant and its strict improvement over the old common bound,
the moment-Gram recurrence, the determinant quotient, and the direct kernel
inverse in tiny cases.  It performs no scan, numerical optimization, Smith
form, or large matrix allocation.
