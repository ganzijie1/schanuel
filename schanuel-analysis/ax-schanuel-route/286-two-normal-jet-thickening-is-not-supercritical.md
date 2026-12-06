# Two-normal jet thickening is not supercritical

## Status

- `THEOREM`: the codimension-two dimension ledger prevents two independent
  normal directions from both having interpolation order larger than the
  exponential type.
- `BARRIER`: the passive conormal direction of the toric cylinder cannot by
  itself supply the missing second smallness mechanism.

## 1. A genuine second algebraic normal direction

Let

```text
Y subset G_m^m,          d=dim Y=m-2,
D_a=sum a_i y_i partial_(y_i)
```

be the cylinder setting of Note 247.  At the generic point, the normal
component of `D_a` is nonzero.  Since constant torus vector fields span the
ambient logarithmic tangent bundle, one can choose

```text
b in Qbar^m,
D_b=sum b_i y_i partial_(y_i)
```

whose normal component is generically independent of that of `D_a`.

For a Laurent packet `B_V`, consider the rectangular jet map

```text
P |-> (D_a^q D_b^r P |_Y)_(0<=q<T_a,0<=r<T_b).           (1.1)
```

Every entry is still a section on `Y` of Laurent degree `O(V)`.  Therefore

```text
rank J_(V,T_a,T_b)
 <=C_Y T_a T_b V^d.                                      (1.2)
```

Since `dim B_V asymp V^(d+2)`, an abundant kernel requires

```text
T_a T_b=o(V^2)                                           (1.3)
```

or at best `T_aT_b<C V^2` if only nontriviality is required.

## 2. Analytic interpretation

For `P` in the kernel define

```text
F_P(z,w)=P(exp(a z+b w)).                                 (2.1)
```

At the counterexample point `(alpha,0)`, (1.1) gives

```text
partial_z^q partial_w^r F_P(alpha,0)=0
       for q<T_a, r<T_b.                                 (2.2)
```

Equivalently, the `T_b` functions

```text
f_r(z)=partial_w^r F_P(z,0),       0<=r<T_b,              (2.3)
```

each have a zero of order `T_a` at `z=alpha`.

The exponential type in either variable is `O(V)`.  A logarithmic Schwarz
gain in the `a` direction needs

```text
T_a/V -> infinity.                                       (2.4)
```

But (1.3) then forces

```text
T_b/V ->0.                                               (2.5)
```

Thus the second direction cannot simultaneously enter its own
supercritical Schwarz regime.

### THEOREM 2.1 -- CODIMENSION-TWO PRODUCT BARRIER

For any rectangular two-normal thickening with an abundant degree-`V`
source,

```text
(T_a/V)(T_b/V)=o(1).                                     (2.6)
```

In particular at most one normal direction can have interpolation
order/exponential-type ratio tending to infinity.

The extra `T_b` functions in (2.3) can multiply the one-directional gain,
but they also multiply the same radial confluent determinant content.
By the coordinatewise version of the degree conservation in Note 285,
their polynomial derivative degrees and node degrees again sum to the
Taylor collision degree.  No strict surplus appears.

## 3. Total-order multiplicity is even more restrictive

Instead impose all derivatives

```text
D_a^q D_b^r P|_Y=0,             q+r<T.                   (3.1)
```

There are `asymp T^2/2` normal multiindices, so

```text
rank J<=C_Y T^2 V^d.                                     (3.2)
```

Nontriviality already requires

```text
T=O(V),                                                   (3.3)
```

and abundance requires `T=o(V)`.  Hence the optimized polydisk radius has
no growing ratio `T/V`, and there is no `log(T/V)` gain.

## 4. General codimension ledger

For `c` independent normal directions with rectangular orders
`T_1,...,T_c`, the same Hilbert estimate gives

```text
product_i T_i <= O(V^c).                                 (4.1)
```

Consequently the product of normalized orders `T_i/V` is bounded (and
tends to zero for an abundant kernel).  Several normal directions can
redistribute the interpolation budget but cannot make every direction
supercritical.

The one-long-direction choice of Note 247,

```text
T_a=V^2/omega,          T_b=1,
```

is therefore essentially the extremal allocation for producing a large
one-variable logarithm.  The second conormal generator is indispensable
for the Koszul geometry but not an independent source of analytic
smallness.

## 5. Consequence

The negative-predimension/codimension-two geometry does not lower the
arithmetic baseline merely by thickening both normal directions.  A valid
second mechanism must come from a different arithmetic place, an
approximation factor on high indices, or a pointed quotient not governed
by the square multivariate Taylor determinant.

This removes the most direct interpretation of the “defect-weight
improvement” proposed in Note 270: codimension alone changes the number of
available jet conditions but does not create a strict coefficient in the
product-formula ledger.
