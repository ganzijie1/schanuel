# Root-of-unity dilogarithm redistribution

The occurrence of `Li_2(-t)` in the first single-G-function representation of
`log(2)log(3)` is not forced.  The dilogarithm distribution relation moves the
corresponding singularity from the negative real axis to nontrivial roots of
unity.  This note analyzes the whole resulting family and shows that the
standard arithmetic-holonomy radius condition still fails uniformly.

## 1. The cyclotomic family

Let `m>=2`, let `zeta_m` be a primitive `m`-th root of unity, and use

```text
sum_{k=0}^{m-1} Li_2(zeta_m^k) = zeta(2)/m.
```

After removing the `k=0` term,

```text
zeta(2) = -m/(m-1) * sum_{k=1}^{m-1} Li_2(zeta_m^k).
```

Therefore

```text
G_m(t) = -3m/(2(m-1))*sum_{k=1}^{m-1} Li_2(zeta_m^k*t)
         -4Li_2(t/2)+(1/2)Li_2(t/4)+(1/2)Li_2(3t/4)
```

satisfies the exact identity

```text
G_m(1)=log(2)log(3).
```

Although the displayed definition uses cyclotomic numbers, the Taylor
coefficients are rational.  If

```text
s_m(n)=sum_{k=1}^{m-1} zeta_m^(kn)
      = m-1  if m divides n,
        -1   otherwise,
```

then, for `H_m(x)=G_m(4x)`,

```text
H_m(x)=sum_{n>=1} A_m(n)*x^n/n^2,
A_m(n)=(1+3^n-8*2^n-(3m/(m-1))*4^n*s_m(n))/2.
```

For `m=2` this is the earlier function with
`A_2(n)=(1+3^n-8*2^n-6(-4)^n)/2`.

## 2. The denominator exponent does not improve

The fixed factor `2(m-1)` has no effect on exponential denominator growth, so
the first `N` coefficients have a common denominator dividing a fixed multiple
of `lcm(1,...,N)^2`.  Conversely, let `p` be a prime not dividing
`6m(m-1)`.  Then `m` does not divide `p`, hence `s_m(p)=-1`, and Fermat's
theorem gives

```text
A_m(p) = 6/(m-1) (mod p).
```

Thus the reduced denominator of the `p`-th coefficient contains `p^2` for all
but finitely many primes.  The prime number theorem proves the exact result

```text
lim_N log D_N/N = 2.
```

The natural differential filtration `1,xH_m'(x),H_m(x)` consequently retains
types `(0,1,2)` and the CDT rearrangement cost

```text
tau=(1*0+3*1+5*2)/9=13/9.
```

## 3. A uniform conformal-radius obstruction

Besides the positive singularities `1/3,1/2,1`, the finite singularities of
`H_m` include

```text
zeta_m^(-k)/4,  1<=k<m.
```

For every `m>=3`, choose the roots with indices

```text
k=1,  j=1+floor(m/2).
```

Their smaller angular separation `theta` lies in `[2*pi/3,pi]`.  Write these
punctures as `a,b`; both have modulus `q=1/4`, and

```text
sqrt(3)*q <= |a-b| <= 2q,
1/2 <= |-a/(b-a)| <= 1/sqrt(3).
```

Deleting all other singularities can only increase the universal-cover
conformal radius.  Hempel's estimate for the twice-punctured plane therefore
gives

```text
R_m <= 2q*(C_H+log 2)
     = (C_H+log 2)/2
     = 2.5350132055...,
log R_m <= 0.930... < 13/9,
C_H=Gamma(1/4)^4/(4*pi^2).
```

For `m=2`, pairing `-1/4` with `1/3` gives the already established bound

```text
R_2 <= 2.6120885455...,
log R_2 <= 0.960151... < 13/9.
```

Hence no member of this complete root-of-unity redistribution family can meet
the standard arithmetic-holonomy condition `log R_m>tau`.  Increasing `m`
does move the negative-real singularity, but the cyclotomic orbit necessarily
contains a widely separated pair on the same circle, which is an even stronger
two-puncture obstruction.

## 4. Scope of the no-go result

This result excludes the symmetric distribution identity for every order
`m>=2`; it does not exclude asymmetric five-term dilogarithm identities,
algebraic changes of variable with ramification, or pooled systems whose
effective denominator filtration is smaller than `(0,1,2)`.  Those are the
remaining genuinely different weight-two options.

The companion script `computations/root_unity_dilog_nogo.py` verifies the
coefficient formula, the prime congruence, the exact two-puncture radii, and the
uniform Hempel bounds numerically.
