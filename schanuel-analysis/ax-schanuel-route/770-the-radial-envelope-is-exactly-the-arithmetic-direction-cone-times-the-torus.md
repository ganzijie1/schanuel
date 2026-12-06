# 770. The radial envelope is exactly the arithmetic direction cone times the torus

The radial differential envelope of Notes 183 and 186 admits an exact
description over the field of definition. Its excess dimension is exactly
the arithmetic transcendence of the projective additive direction.

## 1. Arithmetic direction cone

Let `K_0` be a number field over which the irreducible minimal support `W` is
defined, and let

```text
p=(c,exp(c)) in W(C),  c=(c_1,...,c_m).
```

Define

```text
A_c=Zcl_(K_0)(C c) subset G_a^m.                              (1.1)
```

It is the smallest `K_0`-defined closed set containing every scalar multiple
of `c`. It is a scalar-invariant irreducible cone, so its ideal is homogeneous
and stable under the additive Euler field.

Let `E_R(W)` be the envelope from Note 183, defined by the largest `R`-stable
ideal contained in `I(W)`, where

```text
R=sum_i x_i(partial_(x_i)+y_i partial_(y_i)).                 (1.2)
```

## 2. Exact envelope theorem

### THEOREM 2.1

```text
E_R(W)=A_c x G_m^m.                                           (2.1)
```

### First inclusion

The radial flow through `p` is

```text
u |-> (u c,exp(u c)).                                         (2.2)
```

Every equation in the differential core vanishes on this orbit. By Note 186,
its complex Zariski closure is `C c x G_m^m`. The envelope is defined over
`K_0`, hence contains the `K_0`-Zariski closure of this product. A Laurent
polynomial over `K_0` vanishing on `C c x G_m^m` has every toric coefficient
vanishing on `C c`, so that closure is exactly `A_c x G_m^m`. Therefore

```text
A_c x G_m^m subset E_R(W).                                    (2.3)
```

### Reverse inclusion

The product `A_c x G_m^m` is `K_0`-defined and contains `p`; minimality of
the `K_0`-locus `W` gives `W subset A_c x G_m^m`. Its ideal is the extension
of the homogeneous ideal `I(A_c)`, hence is `R`-stable. It is therefore an
`R`-stable ideal contained in `I(W)`, so it is contained in the largest such
ideal `I_R(infinity)`. Reversing varieties gives

```text
E_R(W) subset A_c x G_m^m.                                    (2.4)
```

This proves (2.1).

## 3. Exact dimension formula

Choose `c_j!=0` and put

```text
S_c=Zcl_(K_0)([c_1:...:c_m]) subset P^(m-1).                 (3.1)
```

The nonzero part of `A_c` is the affine cone over `S_c`, and `[c]` is its
`K_0`-generic point. Consequently

```text
dim A_c
 =1+dim S_c
 =1+trdeg_(K_0) K_0(c_1/c_j,...,c_m/c_j),                    (3.2)

dim E_R(W)
 =m+1+trdeg_(K_0) K_0(c_1/c_j,...,c_m/c_j).                  (3.3)
```

In particular,

```text
dim E_R(W)=m+1
 iff [c] is K_0-rational
 iff c=alpha a for some alpha in C* and a in K_0^m.           (3.4)
```

This recovers and sharpens the minimal-envelope descent in Note 186. If the
envelope has dimension `m+a` with `a>=2`, exactly `a-1` independent
transcendence degrees already occur in the projective direction `[c]`.

## 4. Consequences for the pointed route

Write `a=dim A_c`. The quotient-source exponent in Note 188 is now explicit:
`e-m=a`, and its sufficient kernel inequality becomes

```text
x N^m=o(L^a).                                                  (4.1)
```

The difficult distinction is also exact:

- `a=1`: the projective direction is algebraic, radial coefficients descend
  after Note 189's normalization, and the remaining issue is the primitive
  pointed maximum slope;
- `a>1`: the additional source dimension is precisely the function-field
  dimension of the projective direction. It cannot simply be called an
  algebraic normal direction: a value at the selected generic embedding has
  no number-field product formula.

Thus higher envelope dimension gives both additional Hilbert room and an
equally explicit arithmetic coefficient field. A valid completion must spend
that room on a norm/resultant or a specialization theorem over `S_c`.

## Status

- `THEOREM`: the exact radial envelope identity (2.1).
- `THEOREM`: the exact dimension formula (3.3).
- `REFINEMENT`: the former `m+1` versus `>=m+2` dichotomy is exactly the
  arithmetic projective-direction stratification (3.4).
- `TARGET`: construct a height-compatible projective-direction norm in the
  `a>1` branch, while using the pointed Jacobi/Pluecker line in the `a=1`
  branch.

