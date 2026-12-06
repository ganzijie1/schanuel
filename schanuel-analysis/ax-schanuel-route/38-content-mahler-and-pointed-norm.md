# Content, Mahler measure, and the failure of the absolute norm resultant

## 1. An elementary obstruction

### THEOREM 1.1 (content floor)

Let `R(U)` be a nonzero polynomial in `Z[U_1,...,U_m]`. If

```
v_p(content(R)) >= K,
```

then every nonzero coefficient has absolute value at least `p^K`, and hence

```
log ||R||_coeff >= K log p.
```

This is immediate: every coefficient is an integer divisible by `p^K`.
The same statement over a number field is the product formula after all
archimedean embeddings and the discriminant/covolume normalization are
included.

### BARRIER ABSOLUTE-NORM-CAPACITY

The `NORM-CAPACITY` target in note 36, if interpreted as a coefficient norm
of the integral polynomial `R_N` strictly smaller than its finite content,
is false. A nonintegral change of basis or metric cannot evade the theorem:
its denominator or lattice covolume restores the missing term.

The global norm remains useful as a certificate of finite divisibility and
generic nonvanishing, but it cannot by itself yield the product-formula
contradiction.

## 2. Exact defect-one toy model

Take `r=1,m=2` and the torus curve

```
W: y_1=z, y_2=a,
```

where `a>=2` is an integer. It has no point at which both torus coordinates
are torsion. Put `q=p`, `T=p^s`, `N=T(p-1)`, and use the finite scheme

```
Z_N=V((z^(p-1)-1)^T),       length(Z_N)=N.
```

For the original radial function `g_2=a^N-1`, the pure coefficient of the
norm polynomial is exactly

```
[U_2^N] R_N = (a^N-1)^N.
```

Its logarithmic size is

```
N log(a^N-1)=N^2 log a+o(N^2),
```

whereas LTE gives

```
v_p((a^N-1)^N)
 =N(s+v_p(a^(p-1)-1))
 =O(N log N).
```

Thus the absolute norm has an unavoidable `N^2` archimedean term already in
the smallest defect-one model.

Replacing `a` by `a^(-1)` only moves this term into denominator clearing.
This is the local form of the product formula, not an orientation gain.

## 3. Torsion grids and Mahler measure

For a nonconstant Laurent polynomial, averages of `log|P|` over increasingly
generic torsion grids converge, under the standard nondegeneracy hypotheses,
to the logarithmic Mahler measure

```
m(P)=integral_(S^1)^r log|P|.
```

Consequently a norm over the full characteristic-zero torsion grid measures
a global height/Mahler energy. It does not concentrate on the distinguished
contracting complex neighborhood. Lawton's theorem is the basic limit
statement behind this interpretation.

For integral Laurent polynomials this energy is nonnegative; zero is the
cyclotomic/monomial exceptional regime. Laurent torsion saturation removes
common torsion zeros, but it does not make the remaining Mahler energy
negative. Hence replacing a crude root bound by equidistribution cannot
repair the absolute norm construction.

## 4. Raising the Fermat polynomial

There is a legitimate strengthening worth retaining. Instead of

```
y^(T(p-1))-1,
```

use

```
G_T(y)=(y^(p-1)-1)^T.
```

At every integral lift of an `F_p`-point, `G_T` is divisible by `p^T`, not
merely by about `p^(s+1)`. On a local block of length `L`, its multiplication
determinant is therefore divisible by `p^(TL)`.

But the coefficient `l1`-norm of `G_T` is `2^T`, and substitution on an
arithmetic model adds the pole/height energy of `y^(p-1)-1`. The normalized
formal surplus before model-height costs is

```
T(log p-log 2).
```

Per Laurent degree it is

```
c_p=(log(p/2))/(p-1).
```

Among primes, this is maximized at `p=5`, with

```
c_5=log(5/2)/4 = 0.2290726829...
```

This gives a genuine low-height stratum, but no uniform theorem: the Mahler
or arithmetic height of a coordinate on `W` can exceed this fixed constant.
The content-floor theorem still prevents an absolute integer norm from
turning the formal surplus into a contradiction.

## 5. Correct replacement target

The determinant must remain relative to the arithmetic model and retain the
distinguished analytic germ. Taking its absolute norm or its coefficient
vector too early averages away precisely the complex information needed for
smallness.

### TARGET POINTED-RELATIVE-NORM

Construct on an arithmetic model of `W` a determinant line `L_N` with:

1. a vertical divisor of order supplied by the powered Fermat sections and
   Cartier--Gorenstein local duality;
2. a nonzero generic section after quotienting torsion-coset collisions;
3. an archimedean metric evaluated on a positive-capacity neighborhood of
   the distinguished exponential intersection, rather than on the full
   torsion grid;
4. a two-radius or multicenter estimate whose Green/capacity contribution
   is strictly better than the vertical order after all horizontal divisor
   and lattice-covolume terms;
5. no passage to an integral scalar before the arithmetic intersection or
   slope inequality is applied.

The relevant complex support should therefore come from relative diagonal
or dilation correspondences tied to the exponential point. The absolute
torsion-grid scheme `Z_N` in note 36 is too global.

## 6. Revised boundary

The finite result of note 36 is correct. Its proposed coefficient-capacity
closure is not. The proof program must now combine the stronger powered
Fermat divisibility with the pointed relative determinant framework of
notes 21--22. This correction prevents the finite content of an integer
polynomial from being counted as though it were independent of the same
polynomial's archimedean coefficient floor.
