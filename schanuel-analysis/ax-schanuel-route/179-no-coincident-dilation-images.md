# Distinct dilation images of a minimal counterexample support

## 1. The mixed degree polynomial

Let `W` be the irreducible minimal support of dimension `r=m-1`.  Embed the
ambient group in

```text
P^m x (P^1)^m.                                  (1.1)
```

Let `A` be the additive hyperplane class and `M` the sum of the toric
hyperplane classes.  The integer dilation extends to a finite morphism and

```text
[n]^*A=A,       [n]^*M=nM.                     (1.2)
```

Define

```text
P_W(n)=((A+nM)^r . closure(W)).                 (1.3)
```

It is a polynomial with nonnegative intersection coefficients.

## 2. Degree of the restricted power map

Let the vertical torus stabilizer be

```text
H={z in G_m^m:(x,yz) in W whenever (x,y) in W},
h=dim H.                                        (2.1)
```

### LEMMA 2.1 -- GENERIC FIBRE DEGREE

For every `n`,

```text
deg([n]|_W)=|H intersect mu_n^m|.               (2.2)
```

### Proof

If two points of `W` have the same `[n]`-image, their additive coordinates
are equal and their torus coordinates differ by `zeta in mu_n^m`.  For a
generic point of `W`, the translate `zeta W` can contain it only when
`zeta W=W`; otherwise `W intersect zeta W` is a proper closed subset.
This is precisely `zeta in H`.  QED.

The connected component gives

```text
c_1 n^h <= |H intersect mu_n^m| <= c_2 n^h      (2.3)
```

for fixed positive constants depending only on the finite component group.
Projection formula gives

```text
deg_(A+M)([n]W)
 =P_W(n)/|H intersect mu_n^m|.                  (2.4)
```

## 3. Meaning of the polynomial degree

Pass to the quotient by `H^0`.  The irreducible quotient

```text
W_bar=W/H^0                                    (3.1)
```

has dimension `r-h`.  Let `d_bar` be the dimension of its projection to
the quotient torus `G_m^m/H^0`.

### LEMMA 3.1 -- MIXED-DEGREE DIMENSION

```text
deg P_W=h+d_bar.                                (3.2)
```

### Proof

The `h` vertical stabilizer directions contribute the top toric
intersection on each `H^0`-orbit.  After quotienting them, the pullback of
the toric ample class has numerical dimension exactly `d_bar`: `d_bar`
generic toric hyperplanes cut the torus projection to finitely many fibres,
and the remaining `r-h-d_bar` dimensions are cut by additive hyperplanes.
The additive projection is finite on each fixed-torus fibre because the
ambient pair of projections is an embedding.  Thus the mixed coefficient
with `h+d_bar` toric factors is nonzero, while every coefficient with more
toric factors vanishes.  QED.

This is the mixed-product version of the standard fact that the numerical
dimension of a pulled-back ample class equals the dimension of the image.

## 4. Collision forces a product

Assume for contradiction that

```text
[k]W=[l]W,       k!=l.                          (4.1)
```

By Lemma 1.1 of note 178,

```text
[k^s]W=[l^s]W                                  (4.2)
```

for every `s>=1`.  Their degrees in (2.4) are equal.  If

```text
e=deg P_W,                                      (4.3)
```

then (2.3)--(2.4) imply that

```text
(k/l)^(s(e-h))                                  (4.4)
```

stays between two fixed positive constants.  Hence `e=h`.  Lemma 3.1
gives `d_bar=0`.

Therefore the quotient torus coordinate is constant.  Since `W` is
`H^0`-stable and irreducible,

```text
W=A' x tH^0                                    (4.5)
```

up to absorbing the finite stabilizer components into the torsion
translate.  Note 178 proves that `A'` is a scalar cone.  Equality (4.1)
also gives `t^(k-l) in H`, so `tH^0` is a torsion coset.

## 5. Exclusion by rational independence

Because `(c,exp(c)) in W`, every character cutting out `tH^0` gives

```text
nu dot c in 2 pi i Q.                           (5.1)
```

As in Corollary 4.1 of note 178, rational independence of the `c_i` shows
that the character lattice has rank at most one.  On the other hand,

```text
dim W=dim A'+dim H^0=m-1.                       (5.2)
```

The case `dim H^0=m` is impossible in (5.2).  Hence `H^0` has codimension
exactly one,

```text
dim H^0=m-1,       dim A'=0.                    (5.3)
```

A zero-dimensional irreducible scalar cone is `{0}`.  But `A'` contains
the nonzero rationally independent tuple `c`, a contradiction.

### THEOREM 5.1 -- NO DILATION COLLISIONS

For the minimal support of a putative Schanuel counterexample,

```text
[k]W != [l]W       for all distinct k,l>=1.     (5.4)
```

## 6. Multicenter consequence

Every pair of selected dilation images is now a pair of distinct
irreducible `(m-1)`-folds.  Hence

```text
dim([k]W intersect [l]W)<=m-2.                  (6.1)
```

The generic Chinese-remainder decomposition of their radial thickenings is
therefore automatic.  There is no loss in the number of generic centers in
the multicenter analytic packet.

Note 180 shows that the auxiliary map should be kept as a direct sum of
center blocks.  Its rank upper bound, arithmetic height, and analytic zeros
do not require a CRT decomposition, so the proper intersections in (6.1)
do not create a new critical Tor term.
