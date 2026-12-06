# 745. The reciprocal kernel is a shifted Bessel--Laplace transform

> **Audit update.**  The representation and unshifted total-positivity
> theorem below remain valid.  Note 746 shows that the shifted density minors
> in (4.4) are not pointwise sign regular, so (4.4) is only a sufficient
> condition and is not the mechanism behind the already certified blocks.

The corrected finite Wronskians of Notes 739--743 point toward a total
positivity mechanism, but their large mixed factors hide it.  On each
invariant leaf `xy=c>0`, there is an exact integral model which turns the
all-degree Crum problem into a shifted Bessel-kernel problem.

## 1. Diagonal coordinates

Put

```text
t=x-y,  s=x+y=sqrt(t^2+4c).
```

For `d=i+j` and `k=i-j`,

```text
exp(i x+j y)=exp(d s/2) exp(k t/2).                              (1.1)
```

Thus every fixed degree-`d` diagonal is a common positive weight times a
standard exponential Chebyshev system in `t`.  Equivalently, with
`q=exp(t)` and `W=exp(y)`, the whole lower triangle of degree at most `D` is

```text
{q^i W^d : 0<=i<=d<=D}.                                         (1.2)
```

The difficulty is therefore not within one diagonal; it is the coupling of
the weights `W^d` under the lower-degree Crum transform.

## 2. A positive Laplace measure

Use `y` as the trajectory parameter, so `x=c/y`.  For `i>=0`, define the
measure on `[0,infinity)`

```text
mu_i = delta_0 + m_i(u) du,
m_i(u)=sum_(n>=1) (i c)^n u^(n-1)/(n!(n-1)!).                    (2.1)
```

Termwise Laplace transformation gives, for `y>0`,

```text
integral exp(-y u) d mu_i(u)
 =1+sum_(n>=1)(i c/y)^n/n!
 =exp(i c/y).                                                    (2.2)
```

For `i>0`, the density is the Bessel expression

```text
m_i(u)=sqrt(i c/u) I_1(2 sqrt(i c u)).                           (2.3)
```

Now translate `mu_i` by `-j` and call the result `nu_(i,j)`.  Then

```text
integral_R exp(-y tau) d nu_(i,j)(tau)
 =exp(j y+i c/y).                                                (2.4)
```

This is exactly the reciprocal kernel.  The coefficient identities through
an independent finite truncation are checked by
`tools/check_reciprocal_bessel_laplace.py`; equations (2.1)--(2.4) themselves
follow for the full series by monotone convergence.

## 3. The unshifted Bessel density is strictly totally positive

Apart from the harmless factor `i c`, the continuous kernel in (2.1) is a
positive power series in the product `i u`:

```text
m_i(u)=i c sum_(r>=0) (i c u)^r/((r+1)!r!).                      (3.1)
```

For positive ordered `i_1<...<i_m` and `u_1<...<u_m`, Cauchy--Binet expands
the determinant of (3.1) as a sum over
`0<=r_1<...<r_m`.  Every summand is a positive coefficient times the product
of two generalized Vandermonde determinants.  Hence

```text
(i,u) -> m_i(u)
```

is strictly totally positive of every order on the positive quadrant.
This is the first all-degree positivity statement in the reciprocal model.

## 4. Andréief reduction of the Wronskian

Let `lambda` be Lebesgue measure plus counting measure at the nonpositive
integers, and write

```text
d nu_(i,j)(tau)=h_(i,j)(tau) d lambda(tau).
```

The density consists of an atom of weight one at `tau=-j` and the continuous
part

On the counting component it is `1_(tau=-j)`; on the Lebesgue component it
is

```text
h_(i,j)(tau)=1_(tau>-j) m_i(tau+j).                              (4.1)
```

Differentiating (2.4) under the integral gives moments

```text
partial_y^r f_(i,j)(y)
 =integral (-tau)^r exp(-y tau) h_(i,j)(tau) d lambda(tau).       (4.2)
```

Andréief's determinant identity therefore writes every Wronskian as an
integral of

```text
det[(-tau_l)^r exp(-y tau_l)]_(r,l)
  * det[h_(i,j)(tau_l)]_((i,j),l).                               (4.3)
```

The first determinant is a positive exponential factor times a Vandermonde
with known sign.  Consequently the remaining all-degree analytic problem is
precise:

```text
prove sign regularity, for the required Ferrers column orders, of the
shifted Bessel density h_(i,j)(tau).                              (4.4)
```

If (4.4) holds with a nonzero set of integration configurations, (4.3)
proves the desired Wronskian sign without factoring any growing polynomial.
It also supplies a natural planar-network/convolution-semigroup object for
the Crum pivots in Note 742.

## 5. What is and is not proved

Translation by `-j` and the boundary atoms are essential.  Total positivity
of the unshifted kernel `m_i(u)` does not by itself prove (4.4): arbitrary
independent shifts need not preserve all minors.  Thus this note does not
claim an all-degree Ferrers theorem.  It replaces the opaque mixed-factor
target by a concrete shifted-Bessel minor theorem, with the exact support
staircase matching the Ferrers geometry.

The representation may also help the arithmetic side.  Expanding (4.3) by
integer convolution levels separates factorial denominators from generalized
Vandermonde factors, which is the form needed to audit content growth at the
Philippon square wall.  No strict arithmetic gain is claimed yet.

## Status

- `THEOREM`: the reciprocal functions have the positive shifted
  Bessel--Laplace representation (2.4).
- `THEOREM`: the unshifted continuous Bessel density (3.1) is strictly
  totally positive of all orders.
- `REDUCTION`: Ferrers Wronskian sign follows from sign regularity of the
  shifted density minors (4.4) through Andréief's identity.
- `TARGET`: prove (4.4), including its atom/continuous boundary cases, and
  extract uniform factorial-content estimates from the same expansion.
