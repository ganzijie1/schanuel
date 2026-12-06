# Perfect exponential systems and the parameter-degree gap

## 1. Fibrewise perfectness

Fix distinct frequencies `lambda_1,...,lambda_B` and polynomial degree
bounds `n_j-1`.  The exponential system

```text
exp(lambda_1 u),...,exp(lambda_B u)                         (1.1)
```

is perfect for Hermite--Pade approximation: every multi-index is normal for
both type I and type II.  In particular, for arbitrary polynomials `Q_j`,

```text
ord_(u=0) sum_j Q_j(u)exp(lambda_j u)
 <=sum_j(deg Q_j+1)-1                                      (1.2)
```

unless the combination is zero.

For the rectangular degree `deg Q_j<=U`, the right side is

```text
R-1,       R=B(U+1),                                       (1.3)
```

exactly the confluent dimension in notes 229--232.  Perfectness also gives
canonical type-I/type-II bases and Mahler's matrix relation between them.

Thus every fixed generic direction has a completely normal radial jet
flag; there are no hidden fibrewise gaps beyond frequency collision.

## 2. Frequencies varying with direction

In the radial problem,

```text
lambda_nu=nu dot x,       |nu_i|<=V,                        (2.1)
```

where `x` varies on the direction cone.  The explicit Hermite--Pade
coefficients are polynomial/rational expressions in the frequency
differences.  Clearing their common discriminant produces polynomial
coefficients whose degree in the direction variables grows with the
approximation order.

The source, however, allows only additive-direction degree `U`, while the
useful zero order is

```text
T=Ux,       x->infinity.                                   (2.2)
```

Consequently the canonical order-`T` fibre approximants generally require
direction degree comparable to `T`, outside the available degree `U`.
Fibrewise perfectness therefore does not imply that the global kernel
surjects onto the complete fibre tail of dimension `R-T`.

This is the parameter-degree form of the global-generation gap identified
after Theorem 4.1 of note 229.

## 3. Minimal approximant-basis formulation

Let `A=K_0[C]` and form the `T by R` divided Taylor matrix

```text
M_T(x)=((q)_b (nu dot x)^(q-b))
       _(0<=q<T;(nu,b)).                                    (3.1)
```

The desired global relations are the elements of

```text
ker_A M_T(x)                                                (3.2)
```

whose direction degree is at most `U`.  After extension to `K_0(C)`,
perfectness says that (3.2) has dimension `R-T` and predictable pivot
orders.  The remaining question is the distribution of the minimal
direction degrees (Forney indices) of this kernel over `A`.

### TARGET 3.1 -- PARAMETRIC APPROXIMANT DEGREE PROFILE

Prove an asymptotic profile for the Forney indices of (3.2) strong enough
to show that its degree-`U` part has a near-full terminal Plucker coordinate
with the slope bound in Target 4.1 of note 232.

General minimal-approximant-basis algorithms prove existence and compute
these indices over a univariate polynomial coefficient ring.  They do not
give the required multivariate arithmetic degree/height profile on the
possibly singular cone `C`.

## 4. Exact contribution of the literature

The perfect-system theorem supplies:

```text
fibre rank, exact maximal order, and type-I/type-II duality. (4.1)
```

It does not supply:

```text
low direction degree over K_0[C],
integral Plucker slope after discriminant saturation,
or cancellation control after specialization.              (4.2)
```

Accordingly, the next useful import from approximant-basis theory would be
a degree-profile theorem over graded multivariate coefficient rings, not a
faster algorithm for a fixed numerical frequency matrix.

