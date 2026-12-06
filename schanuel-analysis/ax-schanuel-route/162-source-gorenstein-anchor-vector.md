# The rational anchor is an explicit source socle vector

## 1. The finite source algebra

Shift each Laurent frequency box `-L<=nu_i<=L` by writing

```text
z_i=y_i times a formal degree shift,
0<=deg_(z_i)<=2L.
```

As a coefficient vector space, the finite box is identified with the
Artinian complete intersection

```text
B_L=K[x_1,...,x_m,z_1,...,z_m]
 /(x_1^(L+1),...,x_m^(L+1),
   z_1^(2L+1),...,z_m^(2L+1)).                  (1.1)
```

Let `Lambda_L` extract the coefficient of

```text
Omega_L=product_i x_i^L z_i^(2L).              (1.2)
```

Multiplication followed by `Lambda_L` is a perfect Gorenstein pairing on
`B_L`.

This multiplication is an auxiliary duality model for the truncated
coefficient box.  It is not the multiplication inherited from the full
Laurent polynomial ring after truncation.  In particular it does not make
the terminal row space a source module; the obstruction in note 77 remains
in force.

## 2. Exact dual of anchor evaluation

The rational identity anchor is

```text
o=(x_1=...=x_m=0,
   z_1=...=z_m=1).                              (2.1)
```

Define

```text
v_(o,L)=product_i x_i^L
        product_i(1+z_i+...+z_i^(2L)).          (2.2)
```

### THEOREM 2.1 -- SOURCE-ANCHOR DUAL VECTOR

For every `f in B_L`,

```text
f(o)=Lambda_L(f v_(o,L)).                       (2.3)
```

Thus `v_(o,L)` is the exact Gorenstein-dual vector of anchor evaluation.

### Proof

It suffices to check a monomial

```text
f=x^a z^b,
0<=a_i<=L,       0<=b_i<=2L.
```

If some `a_i>0`, then multiplication by `product x_i^L` is zero in `B_L`,
and both sides of (2.3) vanish.  If `a=0`, the unique term in (2.2) which
completes `z^b` to `product z_i^(2L)` is

```text
product_i z_i^(2L-b_i),
```

with coefficient one.  Hence the right side is one, equal to `f(o)`.

## 3. Linear-algebra form of radial anchor separation

Let

```text
J_L:B_L -> T_(L,N,T)                            (3.1)
```

be the finite radial jet map, and suppose the relevant target quotient has
a perfect pairing, such as the canonical radial socle pairing of note 161
on the transverse locus.  Let

```text
J_L^dagger:T_(L,N,T) -> B_L                     (3.2)
```

be its adjoint under the two pairings.

### THEOREM 3.1 -- POINTED-ADJOINT CRITERION

One has

```text
ker J_L contains f with f(o)!=0
if and only if
v_(o,L) notin image J_L^dagger.                 (3.3)
```

### Proof

By Theorem 2.1, the annihilator of `ker J_L` under the source pairing
contains `v_(o,L)` exactly when anchor evaluation vanishes on `ker J_L`.
For perfect finite-dimensional pairings,

```text
(ker J_L)^perp=image J_L^dagger.
```

This proves (3.3).

## 4. Structure of the pointed vector

The vector (2.2) is a tensor product of:

1. the top additive socle vector `x_i^L` in every coordinate;
2. the all-ones cyclic vector in every frequency box.

The frequency factor is

```text
1+z_i+...+z_i^(2L)=(z_i^(2L+1)-1)/(z_i-1).     (4.1)
```

It is nonzero in the truncated box and is cyclic for the centered
Krawtchouk/Hahn spectral algebra.  In the rank-two computation this is the
frequency-unit stability and lowest-weight functional of notes 60, 96,
and 155--156.

## 5. Refined all-arity target

Combining notes 157--161 with Theorem 3.1 gives the exact pointed statement:

### TARGET POINTED-SOCLE EXCLUSION

Assume `o` is outside all selected dilation supports.  Prove that if
`v_(o,L)` belongs to `image J_L^dagger` along every
fixed-margin parameter sequence, then the Fitting support of the adjoint
comparison contains the formal radial flowout of `W`.  Its Zariski closure
must then be an `R`-stable variety of dimension at most `m`, contradicting
note 157.

Equivalently, along some admissible sequence the explicit vector (2.2)
survives in the cokernel of the adjoint.  By (3.3) this is precisely the
anchor-normal auxiliary polynomial required by notes 45 and 51.

When `o in W`, Theorem 3.1 correctly says that `v_(o,L)` always belongs to
the adjoint image, because every kernel polynomial vanishes at `o`.  The
explicit vector remains useful for identifying this base component, but it
does not solve the identity stratum; the leading-jet alternative of note 44
is still required.

## 6. No hidden coefficient choice

Both source and target pairings are canonical coefficient-extraction
pairings with unit anti-diagonal matrices in divided-power bases.  Hence the
pointed comparison can be packaged as one determinant/Fitting line; no
prime-dependent or basis-dependent coefficient selection is needed.  Any
remaining determinant cost comes from the finite filtered comparison map,
not from Gorenstein duality itself.
