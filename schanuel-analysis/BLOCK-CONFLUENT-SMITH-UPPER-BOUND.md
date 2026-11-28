# Block confluent Smith upper bound

## 1. Matrix and statement

For integers `M,b>=1`, let `H_(M,b)` be the square matrix with rows
`0<=h<Mb` and columns `(m,a)`, where `0<=m<M`, `0<=a<b`,

```text
H[h,(m,a)] = binom(h,a) m^(h-a).                    (1)
```

Thus the transpose sends the coefficient vector of a polynomial of degree
less than `Mb` to all its Hasse jets of orders less than `b` at the
consecutive nodes `0,...,M-1`.  If `e_(M,b)` denotes the largest Smith
factor of `H_(M,b)`, then

```text
e_(M,b) divides ((M-1)!)^b lcm(1,...,M-1)^(b-1).   (2)
```

Denote the integer on the right by `D_(M,b)`.

In particular, with `n=Mb`,

```text
log e_(M,b) <= b log((M-1)!)+(b-1) psi(M-1)
             = O(n log(M+1)).                       (3)
```

Here `psi(r)=log lcm(1,...,r)=O(r)`; even the elementary bound
`psi(r)<=log(r!)` gives the sufficient `O(n log(M+1))` estimate.

## 2. Explicit Hermite basis

Put

```text
Q_m(X) = product_(0<=j<M, j!=m) (X-j)^b,
q_m    = Q_m(m),
L_m(X) = Q_m(X)/q_m.
```

Writing `Y=X-m`, the normalized factor is

```text
L_m(m+Y)=product_(j!=m) (1+Y/(m-j))^b.              (4)
```

For each `0<=a<b`, truncate the reciprocal in (4) at degree `b-1-a` and
define

```text
E_(m,a)(X)
 = Y^a L_m(X) [L_m(m+Y)^(-1)]_(<=b-1-a).            (5)
```

Then `E_(m,a)` is congruent to `Y^a` modulo `Y^b`, and is divisible by
`(X-j)^b` at every other node.  These are exactly the cardinal Hasse-Hermite
basis polynomials, so their coefficient vectors are the columns of
`H_(M,b)^(-T)`.

## 3. Denominator control

The integer

```text
|q_m| = (m!(M-1-m)!)^b
```

divides `((M-1)!)^b`.  On the other hand, the degree-`k` coefficient of
the reciprocal product

```text
product_(j!=m) (1+Y/(m-j))^(-b)
```

is an integer linear combination of products of exactly `k` reciprocal
node distances.  Every distance divides `lcm(1,...,M-1)`, so that
coefficient has denominator dividing `lcm(1,...,M-1)^k`.  Since (5) uses
only `k<=b-1`, the integer on the right of (2) clears every coefficient of
every `E_(m,a)`.

Consequently it clears `H^(-T)`.  Equivalently it annihilates the cokernel
of `H`, and therefore the largest Smith factor divides it.  Notice that the
large confluent Vandermonde determinant is irrelevant to this exponent
bound: its volume is distributed among many invariant factors.

## 4. Rank-one dual boundary functional

The argument gives more than an abstract Smith bound.  Hermite interpolation
says, for every polynomial `P` of degree less than `Mb`,

```text
P(X)=sum_(m,a) P^[a](m) E_(m,a)(X).                  (6)
```

where `P^[a]` is the Hasse derivative.  Fix a coefficient row `r` and put

```text
x_(m,a)=D_(M,b) [X^r]E_(m,a)(X).
```

Then `x` is integral and

```text
H_(M,b) x = D_(M,b) e_r.                            (7)
```

Thus one vector annihilates every coefficient row except the chosen boundary
row.  Standard coefficient estimates in (4)--(5) give

```text
log ||x||_2 = O(Mb log(Mb+2)).                      (8)
```

Indeed `Q_m` has degree `b(M-1)` and roots of size at most `M`; the truncated
negative-binomial product has degree below `b`, and its sum of absolute
coefficients is at most exponential in `Mb log(Mb+2)`.  Multiplication by
`D_(M,b)` stays within the same bound by (3).

Equation (7), rather than an inverse determinant or a top exterior power, is
the form compatible with the rank-one certificate quotient.  It pays the
interpolation denominator once and controls the finite and Archimedean costs
with the same explicit functional.

## 5. Condenser consequence

In the proposed Mahler associated-graded condenser, spectral width `b=B+1`
gives each additive node a confluent block of multiplicity `b`.  This block
has full row rank as soon as

```text
M b >= A+1.                                         (9)
```

Taking `M=ceil((A+1)/b)`, (3) gives

```text
log e_(M,b) = O(A log(A+2)),                       (10)
```

instead of the supercritical determinant-scale estimate.  This closes the
integer interpolation cost of the associated-graded block.  It does not by
itself prove that the nonlinear Roy jet packet has the same primitive
Pluecker saturation; that exterior lifting remains the active theorem.

`computations/block_confluent_node_capacity.py` verifies the determinant,
rank threshold, Smith form, and divisibility (2) for the audited small
blocks.
