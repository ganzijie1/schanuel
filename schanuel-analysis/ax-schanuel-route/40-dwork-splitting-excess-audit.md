# Dwork splitting functions as a p-curvature lift

> **Correction (note 41).** Dwork theory is not needed to lift projected
> p-curvature: that map already has a characteristic-zero integral unit
> lift. The coefficient and ramification audit below remains valid. Dwork's
> only possible role is as an additional overconvergent/two-radius auxiliary
> operator, and its uniformizer must not be counted as a second finite gain.

## 1. The candidate

Fix an odd prime `p` and choose

```
pi_p^(p-1)=-p.
```

Dwork's splitting series is

```
theta_p(t)=exp(pi_p(t-t^p)).
```

Its coefficients lie in the valuation ring of `Q_p(pi_p)`, and its p-adic
radius of convergence is strictly greater than one. It is designed to turn
additive characters and Frobenius into an integral overconvergent operator.
This makes it a genuine candidate for lifting the projected p-curvature of
note 39 without expanding an ordinary characteristic-zero Frobenius
syzygy term by term.

## 2. Exact coefficient formula

Writing `theta_p(t)=sum_n c_n t^n`, direct multiplication of the two
exponentials gives

```
c_n = sum_(0<=b<=n/p)
      (-1)^b pi_p^(n-(p-1)b)/((n-pb)! b!).
```

Using `pi_p^(p-1)=-p`, the signs cancel and

```
c_n = pi_p^n sum_b 1/(p^b (n-pb)! b!).
```

The nontrivial Dwork integrality statement is that the `pi_p`-valuation of
this expression is nonnegative for every `n`. The checker verifies the
formula and integrality for several primes and initial coefficient ranges;
the general assertion is imported from the Artin--Hasse product argument.

## 3. The ramification term is exactly critical

Let `K_p=Q(pi_p)`. Its degree is `p-1` and

```
|Norm_(K_p/Q)(pi_p)|=p.
```

Every complex conjugate of `pi_p` has modulus `p^(1/(p-1))`. Therefore

```
(1/[K_p:Q]) log |Norm(pi_p)|
 = log p/(p-1)
 = log |sigma(pi_p)|
```

for every complex embedding `sigma`. The finite contribution of a bare
`pi_p` factor is paid exactly by its archimedean size. Ramified base change
alone creates no strict slope gain.

### BARRIER DWORK-RAMIFICATION-EQUALITY

Any use of `theta_p` which counts only powers of `pi_p` as the finite gain
is critical after normalization over `K_p`. Discriminants and lattice
covolumes can only add costs; they cannot turn this equality into a gain.

## 4. Complex growth

For a complex embedding and `|t|<=R`,

```
log |theta_p(t)|
 <= p^(1/(p-1)) (R+R^p).
```

On a disk with `R>=1`, the `R^p` term is too large for a dilation packet.
On a strict subunit disk it is controlled, but such a disk only sees a
neighborhood of the rational anchor and does not contain the integer
centers representing a large dilation packet. Rescaling those centers back
into the disk introduces denominator and capacity terms which must be
counted.

Thus Dwork overconvergence is potentially useful only in a genuine
two-radius construction. It is not a global small auxiliary function over
the complex numbers.

## 5. Relation to the excess line

The projected p-curvature

```
F^(p) -> E
```

from note 39 is rank one for a minimal counterexample. A Dwork lift should
not be built on the full ambient function space. The economical object
would be a rank-one overconvergent Frobenius module whose first-order
reduction is precisely this quotient and whose determinant is the same
characteristic-zero excess line from note 25.

### TARGET DWORK-EXCESS

Construct such a rank-one module and prove:

1. after removing the critical `pi_p` factor, its Frobenius determinant is
   an integral unit rather than an object with hidden trace denominators;
2. its overconvergence radius is uniform on the coordinatewise packet after
   quotienting genuine torus collisions;
3. the complex comparison map extends to two nested domains with a strict
   radius surplus exceeding ramification, discriminant, and endpoint metric
   costs;
4. the comparison is compatible with the `B(D+1)-1` nonvanishing range;
5. the construction is available for enough primes without changing the
   characteristic-zero determinant line.

## 6. Verdict

Dwork theory survives the first integrality test and is more credible than
an ordinary Frobenius lift. It does not yet solve the bridge: its uniformizer
contribution is exactly critical and its complex growth excludes a naive
large-disk argument. The only remaining possible surplus is the difference
between p-adic overconvergence and a two-radius complex continuation on the
same excess line.
