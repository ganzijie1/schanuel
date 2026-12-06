# A coefficient-gap proof of simple-jet presaturation

## 1. Scope

This note proves Target 1.1 of note 256 in the complete simple-value case

```text
U=0,                 T<n.                                  (1.1)
```

The proof is uniform in the invertible oblique frame and works over every
field of characteristic zero.  It does not yet prove the confluent case
`U>0` required by the Schanuel collision determinant.

## 2. The coefficient-gap lemma

### LEMMA 2.1

Let `K` have characteristic zero and let

```text
g(z)=sum_(j=0)^N c_j z^j in K[z]
```

have nonzero constant and leading coefficients.  If `g` has at most `k`
distinct nonzero roots in an algebraic closure, then no `k` consecutive
internal coefficients of `g` can all vanish.

### Proof

After extending scalars, write

```text
g(z)=c product_(i=1)^h (1-lambda_i z)^(m_i),       h<=k,
D(z)=product_(i=1)^h (1-lambda_i z).
```

The logarithmic derivative gives a first-order equation

```text
D(z)g'(z)=E(z)g(z),             deg E<=h-1.                 (2.1)
```

Write `D=sum_(i=0)^h d_i z^i`.  Both `d_0` and `d_h` are nonzero, and
comparison at infinity gives

```text
[z^(h-1)]E=N d_h.                                      (2.2)
```

The coefficient of `z^m` in (2.1) is a recurrence involving exactly

```text
c_(m+1),c_m,...,c_(m-h+1).                              (2.3)
```

Its forward coefficient is `d_0(m+1)`, and its backward coefficient is

```text
d_h(m-h+1-N).                                           (2.4)
```

They are nonzero whenever the corresponding coefficient is internal.
Thus `h` consecutive zero coefficients propagate both forward and
backward, forcing every coefficient to vanish, a contradiction.  A run of
`k>=h` zeros contains a run of `h` zeros.  This proves the lemma. `square`

The endpoint hypothesis is harmless: powers of `z` may first be removed.
Equivalently, a homogeneous binary form with at most `k` distinct
projective roots cannot have an internal coefficient gap of length `k`.

## 3. Homogeneous rectangle lemma

Let `s,t` and `x,y` be two invertible systems of homogeneous coordinates.

### LEMMA 3.1

For `T<n` there is no nonzero homogeneous form `H` satisfying both

```text
H in (s^n,t^n),
deg_x H<T,             deg_y H<n.                         (3.1)
```

### Proof

Put `deg H=n+r`.  Since the ideal has no element below degree `n`, one has
`r>=0`; since the rectangle in (3.1) has maximum total degree
`T+n-2`, one has `r<=T-2`.

The rectangle bounds force

```text
H=x^(r+1)y^(n+r-T+1)Q,       deg Q=T-r-2.                 (3.2)
```

Hence `H` has at most

```text
2+deg Q=T-r                                             (3.3)
```

distinct projective roots.  On the other hand, membership in
`(s^n,t^n)` says that the coefficients of

```text
s^(r+1)t^(n-1),...,s^(n-1)t^(r+1)                        (3.4)
```

all vanish.  This is an internal coefficient gap of length

```text
n-r-1 >= T-r,                                           (3.5)
```

where the inequality is exactly `T<n`.  Lemma 2.1 gives a contradiction.

It remains to handle a one-sided support.  If the upper block is zero,
then `H=t^nB`, so `t` is a projective root of multiplicity at least `n`.
In the factorization (3.2), the multiplicity of `t` is at most `deg Q` if
`t` differs from `x,y`, at most `r+1+deg Q=T-1` if `t=x`, and at most
`n+r-T+1+deg Q=n-1` if `t=y`.  Every case is impossible.  The lower-block
case `H=s^nA` is identical. `square`

## 4. Uniform simple-value interpolation

Let `S` be any set of `n` distinct scalars and put

```text
F(Z)=product_(a in S)(Z-a).
```

The vanishing ideal of the Cartesian grid `S^2` in the original
coordinates is

```text
I(S^2)=(F(s),F(t)).                                      (4.1)
```

The top homogeneous forms `s^n,t^n` are relatively prime.  Therefore
`F(s),F(t)` form a standard basis for the total-degree filtration: if the
top terms of `AF(s)+BF(t)` cancel, their coefficients are a multiple of
the unique leading syzygy `(t^n,-s^n)`, and subtracting the corresponding
multiple of the exact syzygy `(F(t),-F(s))` lowers the representation.
Iteration shows

```text
gr I(S^2)=(s^n,t^n).                                     (4.2)
```

### THEOREM 4.1 -- SIMPLE-JET PRESATURATION

Let `(x,y)` be any invertible affine-linear coordinate system.  If

```text
P(x,y)=sum_(q<T,k<n)c_(qk)x^q y^k,
T<n,
P|_(S^2)=0,                                              (4.3)
```

then `P=0`.

### Proof

Suppose `P` is nonzero and take its highest homogeneous part `H`.  From
(4.1)--(4.2) one has

```text
H in (s^n,t^n).                                          (4.4)
```

The affine translations in `x,y` do not affect their highest homogeneous
parts, so the rectangle bounds in (4.3) give `deg_x H<T` and `deg_y H<n`.
Lemma 3.1 contradicts `H!=0`. `square`

Consequently the `U=0` matrix of note 256 has row rank `Tn` for every
invertible frame and every strict presaturation order `T<n`.  The proof
also explains why equality is different: at `T=n`, (3.5) loses one zero,
so a two-root form can meet the terminal gap at exceptional frames.  Those
are precisely the extra terminal factors seen in equation (3.1) of note
256.

## 5. What must replace the grid ideal for `U>0`

For confluent jets the local ideals are

```text
I_nu=(y-y_nu,(x-x_nu)^(U+1)),
I_U=intersection_nu I_nu.                                (5.1)
```

The next target is an analogue of Lemma 3.1 for the associated homogeneous
ideal of (5.1): a nonzero rectangle form of width
`T<(U+1)n` should force a coefficient gap longer than the number of
distinct projective roots allowed by its directional-jet factorization.

The simple-value proof shows exactly what a confluent proof must preserve:

1. a two-block description replacing `(s^n,t^n)`;
2. a central gap whose length records the unused radial layers; and
3. a first-order recurrence, or a block version of it, whose order is at
   most the number of remaining factors.

Producing that block recurrence over divided powers is now the precise
algebraic task.  It is stronger than a generic-rank computation but narrower
than general rectangular Birkhoff interpolation.
