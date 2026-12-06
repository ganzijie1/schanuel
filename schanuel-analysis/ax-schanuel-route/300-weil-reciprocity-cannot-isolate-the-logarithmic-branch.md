# Weil reciprocity cannot isolate the logarithmic branch

## Status

- `AUDIT` tests the most natural multi-center reciprocity mechanism left by
  Note 299.
- `THEOREM` identifies complete fiber products with function-field norms and
  tracks the selected branch through logarithmic differentials.
- `BARRIER` proves that reciprocity requires a complete algebraic divisor,
  whereas the Schanuel smallness is a normalization of one transcendental
  analytic branch.

## 1. Fiber products are norms

Let `K` be a number field over which the smooth projective curve `C` and a
finite map

```text
t:C -> P^1
```

are defined.  For `f in K(C)^*`, away from branch values and zeros or poles,

```text
N_(K(C)/K(t))(f)(r)
 = product_(P in t^(-1)(r)) f(P)^(e_P).             (1.1)
```

The right side is the evaluation of one rational function in `K(t)`.
Weil reciprocity gives the equivalent divisor identity

```text
product_P f(P)^(ord_P g)
 = product_P g(P)^(ord_P f)
```

with the usual local-symbol conventions.  Thus reciprocity can move an
evaluation divisor, but it never selects one non-Galois-stable point from a
fiber.

At an algebraic parameter `r`, isolating one lifted point requires extending
the number field to contain it.  Taking the arithmetic norm then restores
all its conjugates.  This is exactly the `d/s` ledger of Note 298.

## 2. No algebraic function vanishes at the counterexample point

The selected point

```text
y=(exp(a_1 alpha),exp(a_2 alpha),exp(a_3 alpha))
```

is generic on `C/Qbar`.  Therefore evaluation at `y` gives an embedding

```text
Qbar(C) -> C.
```

Consequently

```text
f(y)=0, f in Qbar(C)  =>  f=0.                     (2.1)
```

This elementary observation blocks a direct reciprocity construction.  The
two quantities which vanish at `y`,

```text
Lambda_2=a_2 log x_1-a_1 log x_2,
Lambda_3=a_3 log x_1-a_1 log x_3,
```

are not rational functions on `C`.  No nonzero algebraic section can encode
their exact zero at the generic point.

## 3. The differential is algebraic; the zero constant is not

Their differentials are algebraic logarithmic differentials:

```text
omega_2=a_2 dx_1/x_1-a_1 dx_2/x_2,
omega_3=a_3 dx_1/x_1-a_1 dx_3/x_3.
```

Locally, `Lambda_i(P)=integral_y^P omega_i`.  The vanishing at `P=y` is the
choice of integration constant.  It is not a zero of `omega_i` and not an
algebraic divisor condition.

Tracing `omega_i` through `t` produces a logarithmic differential on the
base.  Integrating from `theta=t(y)` to an algebraic `r` gives expressions of
the shape

```text
log R(r)-log R(theta),   R in Qbar(t)^*.
```

The first term is logarithmic-arithmetic, but `R(theta)` is generally
transcendental.  The product formula supplies no lower bound for the
difference.  On the other sheets one must subtract separate constants at
the other points above `theta`; the original counterexample relation says
nothing about those constants.

In generalized-Jacobian language, the relevant divisor is `P-y`.  Since the
base point `y` is transcendental, this is not an algebraic point of the
generalized Jacobian over `Qbar`, so the arithmetic analytic-subgroup theorem
does not apply.

## 4. Why a full fiber does not help

Let `y_1=y,y_2,...,y_d` be the analytic sheets above `theta`, and let
`P_j(r)->y_j`.  For an algebraic differential one can sum

```text
sum_j integral_(y_j)^(P_j(r)) omega=O(r-theta).
```

This is a trace identity, but it subtracts all `d` transcendental branch
constants.  Replacing it by a norm of an algebraic function removes those
constants and also removes the special equality `Lambda_i(y)=0`.  The
selected small term survives in an arithmetic norm only if the other sheets
carry compatible logarithmic identities, precisely Target 298.1.

## 5. Pade algebraization returns the same cost

One may approximate the logarithmic primitive by rational functions with
algebraic coefficients.  At the generic point these approximants do not
vanish by (2.1).  Subtracting their value at `y` would force a transcendental
coefficient.  If instead one specializes first at an algebraic point and
takes a norm, then:

1. degree and denominator growth of the Pade approximant contribute the
   usual evaluation height;
2. the norm repeats this cost at every conjugate sheet;
3. the enhanced analytic smallness occurs only at the selected sheet.

This is the degree dilution of Notes 276--277 and the exact norm loss of Note
298.  Weil reciprocity reorganizes those factors but creates no extra finite-
place divisibility.

## 6. Consequence

The proposed fourth mechanism of Note 299 -- multi-center reciprocity -- does
not work in its ordinary algebraic form.  It would become useful only after
one of the genuinely missing inputs had already been proved:

```text
- all-sheet/conjugate logarithmic matching;
- an algebraic endpoint replacing the transcendental base point y;
- a new reciprocity law for selected logarithmic branches with an arithmetic
  product formula stronger than the ordinary function-field norm.
```

Ordinary Weil reciprocity therefore does not provide the second arithmetic
smallness needed for WAMS_3.

## Sources

- Weil reciprocity and norm/resultant identities on smooth projective
  curves.
- The trace map on logarithmic differentials and the generalized Jacobian
  interpretation of divisors of degree zero.
- Notes 276--277 and 296--299 for the specialization and norm ledgers used
  here.

