# Universal Fermat norm resultant

## Setting and finite scheme

Let `a=(a_1,...,a_m)` be a counterexample of minimal arity. Its graph
closure `W` has `r=m-1`. After deleting the characteristic-zero torsion
closure from the torus projection, work on a smooth affine `W^o` where the
radial functions below have no common characteristic-zero zero.

Choose `r` ambient additive or multiplicative coordinates `z_j` with
independent differentials. After shrinking, their map from `W^o` to
`A^a x G_m^b` is finite etale. Fix

```
q=p^f,  T=p^s,  N=T(q-1).
```

For an additive `z_j` use `Phi_q(Z)=Z^q-Z`; for a multiplicative one use
`Psi_q(Z)=Z^(q-1)-1`. Let

```
Z_N=V(Phi_q(z_j)^T, Psi_q(z_k)^T) subset W^o.
```

At a retained `F_q`-point its completed local algebra is

```
F_q[[t_1,...,t_r]]/(t_1^T,...,t_r^T),
```

of exact length `T^r`.

## The global norm

For every torus coordinate put `f_i=y_i^N(y_i^N-1)`. In characteristic
`p`, near an `F_q`-point,

```
y_i^N-1=(y_i^(q-1)-1)^T.
```

The series inside the `T`-th power has zero constant term. Frobenius
multiplies every nonzero monomial exponent by `T`, so its `T`-th power
vanishes in the local algebra above.

Introduce variables `U_i` and define

```
h_U=sum_i U_i f_i,
R_N(U)=Norm_{Z_N/base}(h_U).
```

After clearing the fixed denominators of the affine model, `R_N` is a
homogeneous polynomial in `U`.

### Nonvanishing

At every characteristic-zero support point of `Z_N`, not all `f_i` vanish;
otherwise all `y_i` would be torsion, contrary to the torsion-saturation
step. A generic `h_U` is therefore a unit at every support point, and
`R_N(U)` is nonzero.

### Special-fibre content

On every retained `F_q` local block, all entries of multiplication by
`h_U` are divisible by `p`. Thus

```
v_p(content(R_N))
 >= #W^o(F_q) T^r
  = q^r T^r+O(q^(r-1/2)T^r).
```

Because `N=T(q-1)`, the main finite contribution has order `N^r`. This is
one nonzero global scalar and uses exact local length, avoiding the earlier
matrix-selection and rank-heuristic gaps.

## Absolute-capacity barrier

The algebraic and finite-place assertions above remain valid, but the
original proposed closure by a small coefficient norm is impossible. If
the nonzero integral polynomial `R_N` has content divisible by `p^K`, every
nonzero coefficient has absolute value at least `p^K`. No coefficient norm
can therefore be strictly smaller than the same finite content.

Note 38 proves this content floor, gives an exact defect-one model with
`N^(r+1)` Mahler growth, and records the corrected target. The determinant
must remain relative to the arithmetic model and carry a positive-capacity
neighborhood of the distinguished exponential germ; taking the absolute
norm over the full torsion grid averages that information away.

`UNIVERSAL-FERMAT-NORM-RESULTANT` is established only as a generic
nonvanishing and finite-divisibility construction. It is not itself a
product-formula contradiction.