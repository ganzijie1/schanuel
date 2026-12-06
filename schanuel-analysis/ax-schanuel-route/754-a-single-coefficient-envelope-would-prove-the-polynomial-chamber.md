# 754. A single coefficient envelope would prove the polynomial chamber

The quantitative cusp problem admits a dimensionless normalization in which
one finite coefficient inequality implies the desired all-degree ECT chamber
with the natural `d^(-4)` width.

## 1. Dimensionless reduction

Put

```text
a=log 2,  b=log 3,  kappa=ab,  s=r/b.                          (1.1)
```

Then

```text
x=ar=kappa s,  y=b/r=1/s.                                     (1.2)
```

Every normalized Euler column is a polynomial in `x,y`, so after removal of
the known leading monomial the complete triangle polynomial satisfies

```text
Q_(d,a,b)(r)=Q_d(s;kappa).                                     (1.3)
```

Thus the analytic problem depends on one dimensionless parameter. Elementary
exponential estimates give

```text
0<kappa=(log 2)(log 3)<1.                                     (1.4)
```

## 2. Coefficient-envelope target

Write the exact finite polynomial as

```text
Q_d(s;kappa)=1+sum_(nu=1)^N q_(d,nu)(kappa)s^nu.                (2.1)
```

Recall

```text
T_d=binom(M_d,2)-binom(d+2,3),
M_d=binom(d+2,2).                                              (2.2)
```

The exact data support the following stronger sufficient statement:

```text
TRIANGLE COEFFICIENT ENVELOPE.
For 0<=kappa<=1 and every d,nu,

  |q_(d,nu)(kappa)| <= T_d^nu/nu!.                            (2.3)
```

Indeed, if `0<s<(log 2)/T_d`, then

```text
|Q_d(s;kappa)-1|
 <=sum_(nu>=1)(T_d s)^nu/nu!
 =exp(T_d s)-1
 <1.                                                           (2.4)
```

Therefore `Q_d` is nonzero in the complex disk `|s|<1/(2T_d)` and, in the
original rational-time coordinate,

```text
0<r<b(log 2)/T_d=kappa/T_d=Theta(d^(-4)).                     (2.5)
```

This proves the quantitative cusp theorem needed by Note 750, including all
prefixes after applying (2.3) to their Ferrers shapes.

## 3. Exact evidence

At `kappa=1`, exact integer determinants through degree five satisfy

```text
max_(nu>=1)(nu! |q_(d,nu)(1)|)^(1/nu)=T_d,                    (3.1)
```

and the maximum is always attained by the already proved first coefficient
`q_(d,1)=T_d`. Thus the checked statement includes the factorial gain in
(2.3), not merely the weaker geometric envelope. The full coefficient lists
have degrees

```text
14, 50, 130, 280
```

for `d=2,3,4,5`, respectively; thus (3.1) checks every coefficient, not only
the first few cumulants. Exact rational tests at
`kappa=1/4,1/2,3/4,1` through degree four also satisfy (2.3).

The envelope is not true uniformly for arbitrary large `kappa`: for example,
large enough `kappa` makes the second coefficient exceed `T_d^2`. The range
`0<=kappa<=1` is therefore substantive and matches the arithmetic value.

## 4. Schur-quotient proof route

After row polynomialization, the coefficient of `s^(2S+nu)` is an alternant
in the spectral levels `0,1,...,d` with triangular confluence. Dividing by
the leading confluent Vandermonde turns it into a finite signed sum of
confluent Schur polynomials of total excess `nu`.

The remaining proof can be isolated as two combinatorial estimates:

1. express each normalized coefficient as a sum over excess partitions
   `lambda` with `|lambda|=nu`;
2. inject the absolute excess-`nu` tableau weight into unordered `nu`-tuples
   of the `T_d` cross-block pairs, giving `T_d^nu/nu!`, uniformly for
   `0<=kappa<=1`.

This keeps the cancellation before any inverse-matrix norm. Generic
confluent-Vandermonde bounds fail because they bound individual Hermite
cardinal polynomials and only then sum them.

For arbitrary Ferrers prefixes, the expected replacement is

```text
|q_(Lambda,nu)(kappa)|
 <= C_Lambda^nu,

C_Lambda
 =sum_(j<k)m_jm_k(m_j-m_k)/(k-j)+O(S_Lambda),                 (4.1)
```

with a polynomial upper bound in the containing triangle degree. The complete
triangle is the first target because its pair quotient is exactly one and
gives the sharp constant `T_d`.

## Machine check

`tools/check_triangle_cusp_coefficient_envelope.py` constructs the exact
polynomial determinant, divides by its exact leading coefficient, and checks
(2.3) on the rational parameter grid stated above. It uses no floating-point
determinant or root computation.

## Status

- `THEOREM`: the dimensionless reduction (1.1)--(1.3) and the implication
  `(2.3) => (2.5)` are exact.
- `EXACT DATA`: the complete coefficient envelope holds through degree five
  at `kappa=1` and through degree four on the rational parameter grid.
- `TARGET`: prove the confluent-Schur tableau bound (2.3), then extend its
  polynomial version to every Ferrers prefix required by the Markov order.
