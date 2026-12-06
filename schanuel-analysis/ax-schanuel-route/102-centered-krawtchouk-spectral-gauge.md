# The centered Krawtchouk spectral gauge

## 1. Center the finite spectral nodes

After the binomial transform of note 97, a source column has generating
series

```text
z^(i-j)(1+t)^(i+j) exp(t(kz+l/z)),
0<=k,l<=2L.                                       (1.1)
```

Multiply every output series by the common unit

```text
Gamma_L(t,z)=exp(-Lt(z+z^(-1))).                  (1.2)
```

This is an invertible unitriangular row operation on every finite radial
truncation.  It changes (1.1) into

```text
z^(i-j)(1+t)^(i+j) exp(t(az+b/z)),                (1.3)
a=k-L,       b=l-L,       -L<=a,b<=L.             (1.4)
```

Thus the frequency rectangle is centered at the origin.

## 2. The involution becomes spectral reflection

In the spectral basis `(1+U)^k`, the Krawtchouk involution satisfies

```text
sigma_(2L)((1+U)^k)=(1+U)^(2L-k).                (2.1)
```

Hence the source involution of note 99 acts on the centered labels by

```text
(i,j,a,b) -> (-1)^(i-j)(i,j,-a,-b).              (2.2)
```

### THEOREM 2.1 -- GLOBAL PARITY INTERTWINING

Let `G_L=Gamma_L E` be the gauged generating map.  Then

```text
G_L(Sv)(t,z)=G_L(v)(t,-z).                        (2.3)
```

### Proof

Equation (2.2) changes the exponential in (1.3) from
`exp(t(az+b/z))` to `exp(-t(az+b/z))`, while the additive sign changes
`z^(i-j)` to `(-z)^(i-j)`.  This is exactly substitution `z->-z`.
Equivalently, multiply the reflection identity (2.2) of note 99 by
`Gamma_L`; since `Gamma_L(t,-z)=Gamma_L(t,z)^(-1)`, the exponential units
cancel.

## 3. Exact block decomposition

Because the characteristic is zero, split the source with the idempotents

```text
e_+=(1+S)/2,       e_-=(1-S)/2.                  (3.1)
```

Theorem 2.1 gives

```text
G_L(e_+V_L) subset K[[t]][z^2,z^(-2)],
G_L(e_-V_L) subset z K[[t]][z^2,z^(-2)].         (3.2)
```

Therefore the entire finite radial coefficient matrix, after the common
output gauge and an invertible source basis change, is block diagonal with
respect to even and odd angular exponents.  This is stronger than the
terminal parity statement of note 99.

The raw even and odd row spaces overlap because the unit (1.2) was not
removed there.  This explains the apparent contradiction recorded in note
96: parity is global in the centered gauge, not in the original rows.

## 4. Terminal determinant factorization

At the last nonsaturated order, the old central rows and the terminal quota
comb inherit the two blocks in (3.2).  The quotient by the universal boundary
relations is preserved by the cone-gauge chain equivalence of note 94, so the
induced row operation on the central normal form is invertible and triangular
in radial order.

Let `D_L^+` and `D_L^-` be the two square terminal determinants after taking
the exact quotas `k_even,k_odd` from note 99.  Up to the nonzero determinants
of the binomial, gauge, and idempotent basis changes,

```text
D_L=D_L^+ D_L^-.                                  (4.1)
```

Inside each block, divide the angular exponent by two (and remove one factor
of `z` in the odd block).  The terminal quota rows become consecutive
integer spectral weights even when their union in the original angular line
is the nonconsecutive comb first seen at `L=6`.

### REDUCTION 4.1 -- TWO PARITY BLOCKS

Finite-source saturation follows if both centered parity block determinants
`D_L^+,D_L^-` are nonzero for every `L`.

This reduction removes the false demand that a single consecutive angular
window work in the unsplit matrix.  It also turns the remaining row sets into
ordinary consecutive sets, the natural setting for confluent
Vandermonde--Schur or one-dimensional Birkhoff arguments.

## 5. Remaining block target

### TARGET CENTERED-PARITY-BLOCK-REGULARITY

Apply the lower and upper cone gauges of notes 88--94 inside each block of
(3.2).  Construct a filtered comparison with a one-dimensional confluent
Hermite--Birkhoff scheme whose nodes are the centered spectral pairs
`(a,b)` modulo simultaneous sign.  Prove that the consecutive terminal
weights give a regular scheme.

The common centering gauge is exact and global; the remaining issue is the
shared-order cone convolution inside one parity block, not parity mixing.
