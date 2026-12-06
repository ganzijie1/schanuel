# Hypergeometric Frobenius form of the Hahn transform

## 1. Algebraic radial variable

Set

```text
y=2(cosh(x)-1)=4sinh(x/2)^2.                     (1.1)
```

Then

```text
(dy/dx)^2=y(y+4),       d^2y/dx^2=y+2.          (1.2)
```

For `Phi_k(x)=sum_a p_k(a)exp(ax)`, the differential equation of note 109
becomes

```text
y^2(y+4)Phi''+2y(y+3)Phi'-L(L+1)y Phi
 =k(k+1)Phi,                                     (1.3)
```

where derivatives in (1.3) are with respect to `y`.

## 2. Exact Frobenius coefficients

Write

```text
Phi_k=y^(k/2) sum_(s>=0) a_(s,k)y^s,       a_(0,k)!=0.  (2.1)
```

### THEOREM 2.1 -- HAHN-FROBENIUS-PRODUCT

With `N=2L`,

```text
a_(s,k)/a_(s-1,k)
 =(N-k-2s+2)(N+k+2s)/[8s(2k+2s+1)].             (2.2)
```

Equivalently, up to the positive leading scalar,

```text
Phi_k(x)=y^(k/2)
  2F1(-(N-k)/2, (N+k)/2+1;
      k+3/2; -y/4).                              (2.3)
```

### Proof

Substitute (2.1) into (1.3).  At exponent `y^(k/2+s)`, the diagonal part is

```text
2s(2k+2s+1)a_(s,k),                              (2.4)
```

while the preceding coefficient contributes

```text
[(k/2+s-1)(k/2+s)-L(L+1)]a_(s-1,k).             (2.5)
```

Solving gives (2.2).  Rewriting the products as Pochhammer symbols gives
(2.3).

When `N-k` is even, the hypergeometric series terminates.  When it is odd,
it is the analytic half-integer branch corresponding to the extra
`cosh(x/2)` factor in note 110.

## 3. Relation to the actual jet matrix

Since `sqrt(y)=2sinh(x/2)`, normalization by the leading `x^k` term gives

```text
F_(N,k)(x)
 =(sqrt(y)/x)^k
  2F1(-(N-k)/2,(N+k)/2+1;
      k+3/2;-y/4).                               (3.1)
```

Thus the strict sign-regular matrix in note 114 is the confluent coefficient
kernel of an explicit Gauss hypergeometric family.  The first factor in
(3.1) is the centered-uniform moment-generating function to the `k`-th
power; the second has the one-step product recurrence (2.2).

### TARGET HYPERGEOMETRIC-JET-TOTAL-POSITIVITY

Prove that for `0<=k_1<...<k_d<=N`, the first `d` coefficients in `x^2` of
the functions (3.1) have determinant sign
`(-1)^(d(d-1)/2)`.

This is exactly `HAHN-EVEN-JET-SIGN-REGULARITY`.  It may be attacked by
Gauss contiguous relations, a Neville factorization in the parameter `k`,
or a Sturm--Liouville total-positivity theorem for the regular-singular
equation (1.3).

## 4. Low-order Wronskian evidence

After removing the common factor `(1-v)^(-N/2)` in note 116 and using
`v=tanh(x/2)^2`, the tool `derive-hahn-jet-wronskians.py` computes the
continuous Wronskians in `k`.  Through order four they have the predicted
signs

```text
+, -, -, +                                       (4.1)
```

and denominators that are positive products of
`2k+3,2k+5,...`; every coefficient of the numerator polynomial in `k,N` is
positive.  This is exact symbolic evidence for an extended complete
Chebyshev proof, not yet an all-order formula.

