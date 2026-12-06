# An Euler--Gegenbauer integral for the Hahn units

## 1. Integrate the beta-binomial mixture

Let

```text
F_(N,k)(x)=E_(N,k)(x)/E_(N,k)(0)                (1.1)
```

be the normalized even Hahn unit.  Put `a=x/2` and

```text
c_k=Gamma(2k+2)/(2^(2k+1)Gamma(k+1)^2).         (1.2)
```

### THEOREM 1.1 -- EULER-GEGENBAUER KERNEL

For `0<=k<=N`,

```text
F_(N,k)(x)
 =(sinh(a)/a)^k c_k
   integral_(-1)^1
   (cosh(a)+u sinh(a))^(N-k)(1-u^2)^k du.        (1.3)
```

### Proof

Use the beta-binomial mixture from note 115.  If
`P~Beta(k+1,k+1)` and `J|P~Binomial(N-k,P)`, then

```text
E exp(x(J-(N-k)/2))
 =E_P[cosh(a)+(2P-1)sinh(a)]^(N-k).              (1.4)
```

The substitution `u=2P-1` turns the symmetric beta density into
`c_k(1-u^2)^k du`.  The independent sum of `k` centered uniforms contributes
`(sinh(a)/a)^k`, proving (1.3).

The integrand is positive for real `x`, since

```text
cosh(a)+u sinh(a)>0       for -1<=u<=1.          (1.5)
```

## 2. A precise total-positivity route

The jet entries are

```text
B_(s,k)=[x^(2s)]F_(N,k)(x).                     (2.1)
```

Thus `HAHN-EVEN-JET-SIGN-REGULARITY` follows if the kernel

```text
(k,y) -> F_(N,k)(sqrt(y))                        (2.2)
```

is strictly reverse-sign-regular at `y=0` in the confluent sense.  Equation
(1.3) provides a positive composition candidate: a beta kernel
`(1-u^2)^k`, a power kernel of
`cosh(a)+u sinh(a)`, and the centered-uniform convolution factor.

### TARGET EULER-GEGENBAUER-SIGN-REGULARITY

Prove that for increasing `k_1<...<k_d`, the confluent determinant

```text
det(partial_y^(i-1) F_(N,k_j)(sqrt(y))|_(y=0))_(i,j=1)^d   (2.3)
```

has sign `(-1)^(d(d-1)/2)` and is nonzero.

A valid proof must track the fact that both the exponent `N-k` and beta
weight `(1-u^2)^k` vary with `k`; total positivity of either factor alone
does not immediately imply (2.3).  Formula (1.3) is nevertheless a
one-dimensional positive integral representation of the exact kernel, so it
is a narrower analytic target than the original terminal determinant.

