# A beta-binomial representation of the Hahn jet kernel

## 1. Normalize the positive Hahn factor

Recall from note 110 that

```text
R_(N,k)(z)=sum_(j=0)^(N-k)
 binom(j+k,k)binom(N-j,k)z^j.                    (1.1)
```

Vandermonde's identity gives

```text
R_(N,k)(1)=binom(N+k+1,2k+1).                   (1.2)
```

Put `n=N-k`.  The normalized coefficient in (1.1) is

```text
binom(n,j)(k+1)_j(k+1)_(n-j)/(2k+2)_n,          (1.3)
```

which is the symmetric beta-binomial distribution with parameters
`n,k+1,k+1`.

## 2. Moment-generating representation

Let

```text
J_(N,k) ~ BetaBinomial(N-k,k+1,k+1),
U_1,...,U_k iid Uniform[-1/2,1/2],               (2.1)
```

independently, and define

```text
Z_(N,k)=J_(N,k)-(N-k)/2+sum_(i=1)^k U_i.        (2.2)
```

### THEOREM 2.1 -- HAHN-JET MOMENT KERNEL

The normalized even Hahn unit is the moment-generating function of
`Z_(N,k)`:

```text
E_(N,k)(x)/E_(N,k)(0)=E exp(x Z_(N,k)).          (2.3)
```

Consequently the jet array of note 114 is

```text
B_(s,k)=E[Z_(N,k)^(2s)]/(2s)!.                  (2.4)
```

### Proof

The centered beta-binomial moment-generating function is

```text
exp(-(N-k)x/2)R_(N,k)(exp(x))/R_(N,k)(1).       (2.5)
```

For one centered uniform variable,

```text
E exp(xU)=2sinh(x/2)/x.                          (2.6)
```

Multiply (2.5) by the `k`-th power of (2.6) and compare with equations
(2.1)--(2.3) of note 110.  Taylor expansion proves (2.4).

As a check, the variance formula gives

```text
Var Z_(N,k)/2
 =[3N(N+2)-k(k+3)]/[24(2k+3)],                  (2.7)
```

which is exactly the first jet in note 111.

## 3. Sign-regularity target in probability form

### TARGET BETA-BINOMIAL-MOMENT-SIGN-REGULARITY

For fixed `N`, prove that the kernel

```text
(s,k) -> E[Z_(N,k)^(2s)]                         (3.1)
```

is strictly reverse-sign-regular on consecutive `k` intervals, with order
`d` sign `(-1)^(d(d-1)/2)`.

This is equivalent to `HAHN-EVEN-JET-SIGN-REGULARITY`, since the factorials
in (2.4) are positive row scalings.  The representation suggests two
possible proofs:

1. establish a strictly sign-regular transition kernel from `k` to
   `|Z_(N,k)|` and compose it with the totally positive monomial kernel;
2. construct an explicit variation-diminishing coupling as `k` increases,
   using the beta-binomial mixture `J|P~Binomial(N-k,P)`,
   `P~Beta(k+1,k+1)` and the added uniform convolution.

Ordinary convex or peakedness ordering is not enough: the target controls
all minors, not only monotonicity of individual even moments.

