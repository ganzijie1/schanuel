# Padé curves versus the toric jet thickening

## 1. The one-parameter advantage of the cylinder

In the additive-cylinder branch,

```text
y(alpha)=(exp(a_1 alpha),...,exp(a_m alpha)) in Y,
dim Y=m-2.                                                 (1.1)
```

All exponential coordinates depend on the single scalar `alpha`.  Replacing
each exponential by its diagonal Padé approximant gives the rational curve

```text
C_N:u |-> (P_N(a_1u)/Q_N(a_1u),...,
           P_N(a_mu)/Q_N(a_mu)).                           (1.2)
```

Its degree is `O_a,m(N)`, not `N^m`.  At `u=alpha`, note 276 gives

```text
dist(C_N(alpha),Y)<=exp(-2N log N+O(N))                   (1.3)
```

in any fixed affine chart, because the exact exponential point lies on
`Y`.

## 2. Why the ordinary Chow resultant is still too large

The coefficient height of the parametrization (1.2) is

```text
H_N=N log N+O(N).                                         (2.1)
```

For two fixed local equations of the codimension-two variety `Y`,
substitution of (1.2) gives two univariate polynomials of degree `O(N)` and
height `O(H_N)`.  Their Sylvester resultant, or equivalently the relevant
Chow comparison, has height

```text
O(N H_N)=O(N^2 log N).                                    (2.2)
```

The near-intersection (1.3) contributes only `2N log N+O(N)` at one
parameter value.  Thus the simple algebraic distance comparison is short by
a factor of order `N`.  This is the one-parameter version of the conjugate
degree dilution in note 276.

If the two substituted equations have an accidental common algebraic root,
the resultant vanishes and gives even less information.  Varying among a
finite Padé family can generically remove such a component, but does not
change the scale (2.2).

## 3. Where the missing factor can come from

The toric differential-power kernel of note 247 supplies sections `P` with

```text
D_a^j P|_Y=0,       0<=j<T.                               (3.1)
```

Hence the exact exponential function

```text
u |-> P(exp(a_1u),...,exp(a_mu))                           (3.2)
```

has a zero of order `T` at `alpha`.  If the Padé comparison can transfer
the approximation error (1.3) independently through `T` saturated jet rows,
the potential second-smallness scale becomes

```text
2 T N log N.                                              (3.3)
```

Taking `T` of order `N` reaches the `N^2 log N` arithmetic-Chow scale.
This is the first parameter ledger in which the Khovanskii/Padé second
center can pay for its algebraic degree.

There is an additional composition cost that must not be hidden.  A Laurent
section of toric degree `V`, pulled back through (1.2) and cleared of
denominators, has raw coefficient height

```text
O(V N log N),                                             (3.4)
```

not merely `O(N log N)`.  Thus a columnwise determinant estimate loses an
extra factor `V` and cannot prove the desired surplus.  Target 4.1 is viable
only at the **saturated symmetric determinant** level, where the common
denominators, opposite Laurent frequencies, and tensor Newton factors may
cancel this raw pullback height.  Without that cancellation the combined
route is also blocked.

## 4. The combined target

### TARGET 4.1 -- PADE--TORIC JET SURPLUS

Construct an integral determinant for the comparison between

```text
the differential thickening I_[T](Y)
and the T-jet of the Pade curve C_N at alpha,              (4.1)
```

with `T asymp N`, such that after removing the universal confluent content
of note 269:

1. the arithmetic height is at most `(2-epsilon)TN log N+o(TN log N)` for
   some fixed `epsilon>0`; and
2. the Padé error contributes `2TN log N+o(TN log N)` at the chosen complex
   place.

The determinant must be defined over a fixed number field; introducing the
nearby algebraic root field from note 276 loses the gain by degree
normalization.

## 5. Interpretation

This target couples two mechanisms that are individually critical:

* the raw collision/jet determinant has its gain cancelled by confluent
  content (note 269);
* diagonal Padé gives exponent two but a one-point gain is diluted by
  resultant degree (note 276 and Section 2).

Their tensor comparison can in principle use the `T` jet rows to amplify
the Padé error while paying the curve height only once per algebraic row.
Whether the leading constant is strictly favorable is now a finite,
explicit determinant-line calculation, rather than an unspecified appeal
to approximation.
