# Exact denominator exponent for the rational CDT pair

This note proves that the denominator exponent `4` in the symmetrized
`(a,b)=(3,2)` logarithm-product construction is sharp. Thus accidental
cancellation cannot lower it below the uniformization threshold
`1.4598839219`.

## 1. Coefficients before symmetrization

Write

```text
A(c,x)=sum u_n(c)x^n,
H(c,x)=sum v_n(c)x^n,
v_k(c)=sum_{j=0}^{k-1} u_{k-1-j}(c)u_j(c)/(j+1),
h_k=v_k(3)v_k(2).
```

For every odd prime `p`, all `u_j(2),u_j(3)` are `p`-integral and

```text
u_{p-1}(c) = 1 (mod p).
```

One proof uses

```text
P_{p-1}(c)=2^{-(p-1)} sum_k binom(p-1,k)^2
                         (c-1)^(p-1-k)(c+1)^k.
```

Modulo `p`, the squared binomial coefficient is `1`, the sum is a geometric
sum, and Fermat's identity reduces it to `1`.

For `k=p,p+1`, the only summand in `v_k(c)` whose denominator contains `p`
is `j=p-1`. Therefore

```text
p*v_p(c)     = 1 (mod p),
p*v_{p+1}(c) = c (mod p),
```

and hence

```text
p^2*h_p     = 1 (mod p),
p^2*h_{p+1} = 6 (mod p).
```

## 2. Exact symmetrization coefficient

Let `w=x/(x-1)` and `y=xw=x^2/(x-1)`. The two numbers `x,w` have sum and
product both equal to `y`. Newton's identity gives

```text
x^k+w^k = sum_{j=0}^{floor(k/2)}
          (-1)^j * k/(k-j) * binom(k-j,j) * y^(k-j).
```

Thus, if

```text
P(x)+P(w)=sum_{n>=0} g_n y^n,    P(x)=sum h_k x^k,
```

then

```text
g_n=sum_{k=n}^{2n} (-1)^(k-n)*(k/n)*binom(n,k-n)*h_k.
```

Fix an odd prime `p>3` and put `n=(p+1)/2`. Terms with `k<p` are
`p`-integral. In the two remaining terms, the coefficient of `h_p` contains
the factor `p`, while the coefficient of `h_{p+1}=h_{2n}` is `2(-1)^n`.
Consequently

```text
p^2*g_n = 12*(-1)^n (mod p).
```

The right-hand side is nonzero. Multiplication by the required clearing
factor `4^n` does not change the odd `p`-adic valuation, so

```text
v_p(4^n*g_n)=-2.
```

## 3. Asymptotic consequence

Let `D_N` be the least common denominator of

```text
4^n*g_n,   1<=n<=N.
```

For every prime `3<p<=2N-1`, the index `n=(p+1)/2` lies in the range, so

```text
product_{3<p<=2N-1} p^2  divides D_N.
```

With Chebyshev's function `theta`, the prime number theorem yields

```text
liminf_N log(D_N)/N >= lim_N 2*theta(2N-1)/N = 4.
```

The exact standard bound `D_N | lcm(1,...,2N)^2` gives the reverse
`limsup<=4`. Therefore

```text
lim_N log(D_N)/N = 4.
```

This is strictly larger than the universal two-puncture analytic allowance
`1.4598839219`. The existing rational CDT auxiliary cannot be rescued by a
finer denominator analysis.
