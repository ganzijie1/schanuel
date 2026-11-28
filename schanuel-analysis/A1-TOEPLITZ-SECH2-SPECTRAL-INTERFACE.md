# A=1: periodic sech-squared Toeplitz spectral interface

## 0. Outcome

The symmetric normalization of the `A=1` controllability matrix has an
exact positive analytic symbol: a periodization of `sech^2`.  This turns the
remaining determinant lower bound into two quantitative spectral estimates.

The symbol is a strict simple loop at `q=2`, so smooth simple-loop Toeplitz
theory supplies the required polynomial eigenvalue gap.  The
boundary-projection supplier is not proved here.  Consequently
this note does not prove the determinant height bound or Schanuel's
conjecture.

## 1. Exact symbol

Put `t=log q>0`, `a=pi/t`, and

```text
S=diag(exp(ti/2))_(i=0,...,B),
K=t S D(q) S^(-1).
```

Then `K` is real symmetric Toeplitz with

```text
K_ii=0,
K_ij=t(i-j)/(2 sinh(t(i-j)/2)),  i!=j.                (1.1)
```

Define the periodic function

```text
F_t(theta)=t a^2 sum_(m in Z) sech^2(a(theta+2pi m)). (1.2)
```

The Fourier transform

```text
integral_R sech^2(ax) exp(-ikx) dx
 =pi k/(a^2 sinh(pi k/(2a)))                          (1.3)
```

and Poisson periodization give

```text
Fhat_t(0)=1,
Fhat_t(k)=t k/(2 sinh(tk/2)),  k!=0.                  (1.4)
```

Therefore, exactly for every finite `B`,

```text
K=T_(B+1)(F_t)-I.                                     (1.5)
```

The symbol is strictly positive, real analytic, even, and has exponentially
decaying Fourier coefficients.

### Strict simple-loop lemma at `q=2`

For `q=2`, `a=pi/log 2>4`, and `F_t` is strictly decreasing on `(0,pi)`.
Moreover

```text
F_t''(0)<0,       F_t''(pi)>0.                         (1.6)
```

To prove this, put

```text
g(x)=2a sech^2(ax) tanh(ax),       x>=0.
```

The derivative of one periodized summand is `-g(x)` for positive `x` and
`g(-x)` for negative `x`.  Pair the translates with arguments

```text
2pi m+theta,       2pi(m+1)-theta,       m>=0.         (1.7)
```

The function `g` decreases after

```text
x_0=atanh(1/sqrt(3))/a.
```

Hence every pair is negative for `x_0<=theta<pi`, and every pair with
`m>=1` is negative for `0<theta<x_0`.

For the remaining `m=0` pair, on `0<theta<=x_0` use

```text
g(theta)>=(2/3)a^2 theta,
g(2pi-theta)<=8a exp(-2a(2pi-theta)).                  (1.8)
```

Thus it is negative once

```text
theta>=delta=13 exp(2a x_0) a^(-1) exp(-4pi a).       (1.9)
```

On `0<theta<delta`, direct differentiation gives a central second
derivative at most `-a^2`, while

```text
sum_(m!=0)|d^2/dtheta^2 sech^2(a(theta+2pi m))|
 <=48a^2 exp(-2a(2pi-delta))/(1-exp(-4pi a))<a^2.      (1.10)
```

The last numerical inequality follows already from `a>4`; hence `F_t''<0`
on this tiny interval and `F_t'<0` there because `F_t'(0)=0`.  This proves
strict monotonicity.  At zero, the same central-versus-tail estimate proves
the first sign in (1.6).  At `pi`, every paired argument has absolute value
at least `pi>x_0`, where the second derivative of `sech^2(ax)` is positive,
which proves the second sign.

## 2. Exact spectral factorization of the Krylov determinant

Let `n=B+1`, `v=S b`, and let

```text
K u_j=lambda_j u_j,       ||u_j||_2=1,
alpha_j=u_j^T v.
```

Since `K` is symmetric,

```text
|det[v,Kv,...,K^(n-1)v]|
 =product_j |alpha_j| product_(i<j)|lambda_j-lambda_i|. (2.1)
```

The normalization gives

```text
|Delta_B(q)|
 =t^(-B(B+1)/2) exp(-tB(B+1)/4)
  product_j |alpha_j| product_(i<j)|lambda_j-lambda_i|. (2.2)
```

Thus the following two estimates are sufficient at `q=2`:

```text
SG  min_(i!=j)|lambda_i-lambda_j| >= c n^(-C),
BP  min_j |alpha_j| >= exp(-C n log(n+1)).             (2.3)
```

Indeed, (2.2) then gives

```text
-log|Delta_B(2)|=O(B^2 log(B+2)),                      (2.4)
```

which is exactly the consumer-grade bound needed by the explicit selector.
The projection target in (2.3) is deliberately weak: a polynomial bound is
more than enough.

## 3. What existing simple-loop theory supplies

Batalshchikov et al.,
[Asymptotics of eigenvalues of large symmetric Toeplitz matrices with smooth
simple-loop symbols](https://arxiv.org/abs/1903.10551), prove uniform-in-index
eigenvalue expansions for smooth symmetric simple-loop symbols.  Their
definition requires nonzero derivative in `(0,pi)` and nonzero second
derivatives at the endpoints; their Theorems 1--3 then locate all eigenvalues
at uniformly controlled phase points.

The lemma proves those hypotheses for (1.2) at `q=2`.  Since the symbol is
analytic, the uniform expansion may be taken past the endpoint `n^(-2)`
scale.  Adjacent phase points are separated by `Theta(n^(-1))`; strict
monotonicity and the nonzero endpoint curvatures then give

```text
min_(i!=j)|lambda_i-lambda_j|>=c n^(-2)               (3.1)
```

for all sufficiently large `n`.  The finitely many smaller sizes are simple
by the already proved total-positivity cyclicity theorem and can be absorbed
into `c`.  Thus `SG` is closed.

The cited paper is an eigenvalue theorem, not a boundary-projection theorem.
The available eigenvector results cited there primarily treat banded
symbols.  Our symbol has infinitely many, though exponentially decaying,
Fourier coefficients.  Truncating it to a growing band and applying a
fixed-band eigenvector theorem is not automatic: constants must remain
uniform while the band grows, and perturbations must be smaller than the
`n^(-2)` endpoint gaps.

## 4. Exact remaining target

The new spectral route closes if one proves:

### `Sech2BoundaryProjection`

For `t=log 2`, every normalized eigenvector of `T_n(F_t)-I` satisfies

```text
|u_j^T (1,exp(t/2),...,exp((n-1)t/2))^T|
 >=exp(-C n log(n+1)).                                 (4.1)
```

Qualitative total positivity proves only that these quantities are nonzero.
A usable proof of (4.1) could come from a uniform eigenvector asymptotic, a
Wiener--Hopf boundary formula with controlled factors, or a quantitative
oscillation/variation-diminishing theorem.  It must control cancellation in
the geometrically weighted boundary sum, not merely the norm of `u_j`.

Status:

```text
periodic sech^2 symbol identity:       PROVED;
Krylov spectral factorization:        PROVED;
simple-loop hypotheses for q=2:       PROVED;
polynomial all-eigenvalue gap:         PROVED VIA UNIFORM SL ASYMPTOTICS;
boundary projection estimate (4.1):   OPEN;
consumer determinant height:          OPEN;
Schanuel:                              NOT CLAIMED.
```
