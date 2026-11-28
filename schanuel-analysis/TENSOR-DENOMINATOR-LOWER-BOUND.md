# A linear lower bound for the two-log Hadamard tensor denominator

## 1. Statement

Let `a_n,h_2,n,h_3,n` be the root-endpoint simultaneous approximants from
`SIMULTANEOUS-LOG-PADE-HADAMARD.md`.  For a nonzero polynomial

```text
P(X,Y) in Q[X,Y],  deg P=d,
```

let

```text
G_P,n=P^h(a_n,h_2,n,h_3,n)
```

be its coefficientwise homogeneous Hadamard evaluation.  If `Delta_N(P)` is
the least common denominator of `G_P,1,...,G_P,N`, then

```text
liminf_(N->infinity) log Delta_N(P)/N >= d/2.       (1)
```

Thus the arithmetic type of the direct relation tensor grows at least
linearly with the relation degree.  It cannot be made sublinear by hidden
common divisors in the particular simultaneous approximants.

## 2. The large-prime residue

Put

```text
R(u)=2+9u+13u^2+6u^3
    =(1+u)(2+3u)(1+2u).
```

The Laurent kernel is

```text
6^n R(u)^(2n)/u^(3n).
```

Let `p` be an odd prime with `2n<p<3n-1`.  In the termwise antiderivative,
the only integration exponents divisible by `p` are `p` and `-p`.  Write

```text
c_+ = 6^n [u^(3n+p-1)]R(u)^(2n),
c_- = 6^n [u^(3n-p-1)]R(u)^(2n).
```

Fermat's theorem at the endpoints `v_1=-1/2`, `v_2=-2/3` gives

```text
p h_2,n = c_+/2 + c_-                         (mod p),
p h_3,n = 5c_+/6 + 3c_-/2                     (mod p).       (2)
```

All other terms are `p`-integral.  In particular each companion has
`p`-adic valuation at least `-1`.

## 3. A Chebotarev family of fixed directions

Fix

```text
k=3j+1,
n=(p+k+1)/3.
```

For primes `p` which split completely in

```text
K=Q(zeta_3, cube_root(3)),
```

we have `p=1 (mod 3)` and `3^((p-1)/3)=1 (mod p)`.  For sufficiently large
such primes, `2n<p<3n-1` and `3n-p-1=k`.

Set `alpha=2(k+1)/3` and define the rational numbers

```text
C_k=[u^k](1+u)^alpha(1+3u/2)^alpha(1+2u)^alpha,
D_k=[u^(k+2)](1+u)^alpha(1+2u/3)^alpha(1+u/2)^alpha,
z_j=3^(2(k+2)/3) D_k/C_k,
s_j=(5z_j+9)/(3z_j+6).                         (3)
```

Generalized binomial coefficients make `C_k,D_k,z_j,s_j` rational.  Reducing
the coefficient polynomials in `n` modulo `p` and using complete splitting
gives

```text
c_+/c_- = z_j (mod p),
(p h_3,n)/(p h_2,n) = s_j (mod p).             (4)
```

Only finitely many primes, depending on `j`, must be removed for the
denominators or a zero residue.

## 4. The directions are infinite

Put

```text
A_C(u)=(1+u)(1+3u/2)(1+2u),
A_D(u)=(1+u)(1+2u/3)(1+u/2).
```

They obey the exact reciprocal identity

```text
A_C(u)=3u^3 A_D(1/u).                         (5)
```

The coefficients `C_k,D_k` in (3) are coefficients of algebraic large
powers.  Apply the standard steepest-descent theorem on the plane slit from
the negative zeros of `A_C,A_D`.  The positive saddle is unique and
nondegenerate; the other real saddles lie between negative zeros and have
strictly smaller phase modulus, so their contributions are exponentially
smaller.  If `u_C` is the dominant saddle for `C_k`, then (5) sends it to the
dominant saddle

```text
u_D=1/u_C
```

for `D_k`; the logarithmic Hessians agree.  Moreover the indices were chosen
so that

```text
3 alpha-k=k+2.
```

Substitution of (5) into the two saddle main terms therefore gives

```text
D_k/C_k ~ 3^(-alpha),
z_j -> 3^(2/3).                               (6)
```

Numerically the reciprocal saddles are

```text
u_C=0.693089740719700...,
u_D=1.44281460429872...,
```

They are the positive roots of

```text
18u^3+13u^2-9u-6=0,
6u^3+9u^2-13u-18=0,
```

respectively; the reciprocal identity maps the two equations into each
other.  The negative saddle phase rates are all below zero, whereas the
positive rates are `5.3178...` and `3.1206...`, so dominance can also be
certified by rational isolating intervals.  Every `z_j` is
rational by (3), whereas `3^(2/3)` is irrational.  If the sequence had only
finitely many values, convergence would make it eventually constant and its
limit rational.  Hence the `z_j`, and therefore their injective
fractional-linear images `s_j`, contain infinitely many distinct rational
directions.

## 5. Proof of the denominator lower bound

Clear the fixed denominator of `P` and let `P_d(X,Y)` be its nonzero highest
homogeneous part.  Choose `d+1` distinct directions among the `s_j`.  Outside
a finite set of completely split primes, they remain distinct in
`P^1(F_p)`.  A nonzero binary form of degree `d` has at most `d` projective
zeros, so for at least one of the corresponding indices `n=n(p)` we have

```text
P_d(p h_2,n,p h_3,n) != 0 (mod p).             (6)
```

Since `a_n` is an integer and both companions have valuation at least `-1`,
homogenization and (6) give

```text
v_p(G_P,n)=-d.
```

The chosen `j` values are fixed once `P` is fixed, and

```text
n(p)=(p+O_P(1))/3.
```

Thus every sufficiently large prime splitting completely in `K` with
`p<=3N-O_P(1)` contributes `p^d` to `Delta_N(P)`.  The extension `K/Q` has
degree six.  The Chebotarev prime number theorem therefore yields

```text
log Delta_N(P)
 >= d sum_(p<=3N, p split completely in K) log p + o(N)
 = d(3N/6)+o(N)
 = (d/2)N+o(N),
```

which proves (1).

## 6. Consequence

The analytic first-mode gap of the common kernel is the fixed number
`11.9196488073...`, independent of `d`.  The direct Hadamard relation tensor
has arithmetic type at least `d/2`, even after all coefficient cancellations.
Therefore no holonomy criterion with arithmetic threshold bounded below by a
positive multiple of coefficient type can treat relations of unbounded
degree with this kernel.

Together with the symbolic-power theorem and the rational error-direction
calculation, this closes all three internal escape routes for the present
one-dimensional common-kernel architecture:

1. changing zero/pole multiplicities;
2. increasing relation multiplicity;
3. hoping for sublinear actual tensor denominators.

The companion script `computations/tensor_denominator_lower_bound.py`
recomputes the rational directions, their irrational limiting value, and the
residue identity at sample completely split primes.
