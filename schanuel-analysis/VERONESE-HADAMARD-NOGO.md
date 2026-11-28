# Veronese-Hadamard no-go for `log(2)log(3)`

This note tests whether asymmetric coefficient subsequences can rescue the
failed CDT logarithm-product auxiliary. The answer is negative for every
positive pair of Veronese steps under the standard denominator type. For the
diagonal family, the negative result remains valid with the exact denominator
rate.

## 1. Veronese sections and their singularities

Let

```text
A0 = log(3+2*sqrt(2)),
B0 = log(2+sqrt(3)).
```

The two singularities of the `a=3` Legendre factor are `exp(+-A0)`, and those
of the `b=2` factor are `exp(+-B0)`. For positive integers `r,s`, take the
sections

```text
sum u_{r*n}(3)x^n,  sum v_{r*n}(3)x^n,
sum u_{s*n}(2)x^n,  sum v_{s*n}(2)x^n.
```

The section identity

```text
sum a_{r*n}z^n = (1/r) sum_{j=0}^{r-1} f(z^(1/r)*zeta_r^j)
```

shows that the singularities are raised to the `r`-th or `s`-th power. Their
Hadamard products therefore have the four candidate singularities

```text
exp(+-r*A0 +- s*B0).
```

The combination contingent on a rational relation for the product of the two
logarithms overconverges at the smallest point
`exp(-r*A0-s*B0)`. Put

```text
T=r*A0+s*B0,       x=abs(r*A0-s*B0).
```

The nearest and farthest remaining genuine punctures are `exp(-x)` and
`exp(T)`.

The even Legendre parameter contributes the fixed-prime denominator
`2^(s*n)`. It can either be cleared by replacing the variable by `2^s*x`, or
handled by the corresponding 2-adic map in the adelic holonomy theorem. By
the product formula these are the same cost. In the scaled Archimedean
coordinate, the two punctures are

```text
a=2^(-s)*exp(-x),       c=2^(-s)*exp(T).
```

## 2. Hempel's universal two-puncture bound

Let

```text
C_H=Gamma(1/4)^4/(4*pi^2)=4.3768792304...
```

Hempel's sharp estimate for the hyperbolic density of
`C\{0,1}` implies that the conformal radius at zero of `C\{a,c}` is at most

```text
R(r,s) <= 2*a*(log(c/a-1)+C_H).
```

Indeed, the affine normalization sends zero to `-a/(c-a)`, and Hempel's
bound is

```text
1/mu_01(z) <= 2*abs(z)*(abs(log(abs(z)))+C_H).
```

Since `c/a=exp(T+x)`, we obtain

```text
R(r,s)
 < 2^(1-s)*exp(-x)*(T+x+C_H)
 <= 2^(1-s)*(2*A0*r+2*B0*s+C_H).
```

The final expression, divided by `exp(r+s)`, decreases when either `r` or `s`
is increased. It is already less than one at `(2,1)` and `(1,2)`. The only
remaining case is `(1,1)`, for which the sharper preceding expression gives

```text
R(1,1) < 5.041 < exp(2).
```

Consequently, for every positive `r,s`,

```text
log R(r,s) < r+s.
```

## 3. Arithmetic comparison

The standard denominator type of the product section is

```text
lcm(1,...,r*n) * lcm(1,...,s*n),
```

whose exponent is `r+s`. Thus no Veronese pair satisfies the positivity
condition required by the arithmetic holonomy theorem.

For the diagonal family `r=s=t`, this exponent is not an artifact of a crude
upper bound. For every sufficiently large prime `p<=t*N`, choose
`n=ceil(p/t)`, so `t*n=p+d` with `0<=d<t`. The Legendre congruence gives

```text
p*v_{t*n}(c) = u_d(c) (mod p),       c in {2,3}.
```

Only finitely many primes divide one of the fixed nonzero numbers
`u_d(2)u_d(3)`, `0<=d<t`. Hence the common denominator contains `p^2` for
all but finitely many primes up to `t*N`. The prime number theorem and the
standard upper bound give the exact rate

```text
lim_N log(D_N)/N=2*t=r+s.
```

Subtracting a fixed rational multiple of the integral `u`-coefficient does
not change this valuation outside a finite set of primes, so the same lower
rate applies to the unlikely coefficient under the rationality hypothesis.

Therefore no diagonal Veronese refinement can be rescued by finer denominator
bookkeeping.

For `r!=s`, computations strongly indicate the same exact rate `r+s`, but a
proof would require controlling possible prime cancellation between the two
unequal sections. This note does not claim that stronger statement. Its
unconditional conclusion for the non-diagonal family is the failure of the
standard CDT denominator template.

## 4. Consequence

Coefficient thinning changes both singular positions and denominator growth,
but not in the favorable direction needed for `log(2)log(3)`. A viable
holonomy construction must change the local system or the nature of the
period relation; ordinary Veronese sections of the two Legendre factors do not
cross the analytic-arithmetic threshold.
