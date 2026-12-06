# Projection rigidity of coincident dilation images

## 1. Propagation of a collision

Suppose `W` is irreducible and for distinct positive integers `k,l`,

```text
[k]W=[l]W.                                      (1.1)
```

### LEMMA 1.1

For every `r>=1`,

```text
[k^r]W=[l^r]W.                                 (1.2)
```

### Proof

For `r=1` this is (1.1).  If the assertion holds at `r`, apply `[k]` and
`[l]` and use commutativity:

```text
[k^(r+1)]W=[k l^r]W=[l k^r]W=[l^(r+1)]W.       (1.3)
```

QED.

## 2. The additive projection is a cone

Let `A` be the Zariski closure of the additive projection of `W`.  Equation
(1.1) gives

```text
kA=lA,       hence A=(l/k)A.                   (2.1)
```

### THEOREM 2.1 -- ADDITIVE CONE

The ideal of `A` is homogeneous; equivalently, `A` is invariant under the
full scalar `G_m` action.

### Proof

Put `q=l/k`, which is not a root of unity.  If

```text
f=sum_d f_d                                     (2.2)
```

is the homogeneous decomposition of a polynomial vanishing on `A`, then
`f(q^n x)` vanishes on `A` for every integer `n`.  The scalars `q^(nd)`
for the finitely many occurring degrees are distinct Vandermonde nodes.
Taking linear combinations in `n` isolates each `f_d`, so every homogeneous
component lies in the ideal.  QED.

## 3. The torus projection is a torsion coset

Let `T` be the irreducible closure of the torus projection of `W`, let

```text
d=dim T,
H=Stab_(G_m^m)(T),       h=dim H.               (3.1)
```

For the coordinatewise power map `[n]`, a generic fibre of

```text
T -> [n]T                                      (3.2)
```

has cardinality

```text
|H intersect mu_n^m|.                          (3.3)
```

Indeed, two preimages differ by an `n`-torsion point.  A torsion translate
`zeta T` meets `T` generically only when it equals `T`, namely when
`zeta in H`; all other intersections are proper and avoided by a generic
point.

On the standard toric compactification, the power map pulls an ample toric
class back to its `n`-th tensor power.  The degree formula is therefore

```text
deg([n]T)
 =n^d deg(T)/|H intersect mu_n^m|.              (3.4)
```

The finite component group of `H` gives constants `c_1,c_2>0` such that

```text
c_1 n^h <= |H intersect mu_n^m| <= c_2 n^h.    (3.5)
```

### THEOREM 3.1 -- TORUS COLLISION RIGIDITY

If (1.1) holds, then `T` is a torsion translate of a subtorus.

### Proof

By Lemma 1.1,

```text
[k^r]T=[l^r]T                                  (3.6)
```

for all `r`.  Their degrees are equal.  Formulas (3.4)--(3.5) imply that

```text
(k/l)^(r(d-h))                                  (3.7)
```

stays between two fixed positive constants.  Since `k!=l`, this forces
`d=h`.  The orbit of `H^0` through a generic point of `T` is then a closed
irreducible subset of the same dimension, so `T=tH^0` up to absorbing the
finite components into the translate.

Finally `[k]T=[l]T` gives `t^(k-l) in H`, so the image of `t` in the
quotient torus is torsion.  Hence `T` is a torsion coset.  QED.

## 4. Consequence of rational independence

At the counterexample point, `exp(c)` belongs to `T`.  Every independent
character equation of the torsion coset gives

```text
exp(nu dot c)=zeta,
nu dot c in 2 pi i Q.                           (4.1)
```

Two independent such equations would give a nonzero rational linear
relation among `c_1,...,c_m` by eliminating `2 pi i`.  Therefore the
character lattice cutting out `T` has rank at most one.

Since

```text
dim T<=dim W=m-1,                               (4.2)
```

it has codimension at least one.  Thus:

### COROLLARY 4.1 -- SHAPE OF A COLLIDING MINIMAL SUPPORT

If two dilation images of the minimal defect-one support coincide, then:

```text
the additive projection is a cone;
the torus projection is a codimension-one torsion coset;
W -> T is generically finite.                  (4.3)
```

This is a much smaller exceptional geometry than an arbitrary coincident
pair of `(m-1)`-folds.

## 5. The remaining mixed rigidity statement

Let `T=tH` be the codimension-one torsion coset from Corollary 4.1 and let
`W_tilde` be the normalization of `W`.  Its function field is finite over
`Qbar(T)`, while the additive coordinates are algebraic functions on this
finite cover.  Collision (1.1) induces a correspondence over the power
maps of `T` under which the additive coordinates scale by `l/k`.

### TARGET ALGEBRAIC-LOGARITHM COLLISION RIGIDITY

Prove that no nonzero finite algebraic cover of a torus coset admits
additive coordinate functions and a dominant `[k]`--`[l]` correspondence
with

```text
x after the l-branch=(l/k) x after the k-branch, (5.1)
```

unless the mixed variety is invariant under the algebraic radial field or
lies in a rational additive hyperplane.

The latter two outcomes are excluded respectively by note 157 and rational
independence.  This target is an algebraic version of the fact that a
logarithm on a torus cannot be an algebraic function.

Note 179 supersedes this target: a mixed additive--toric degree calculation
shows directly that collision forces the product decomposition
`A' x tH`, which rational independence excludes.  No separate algebraic-
logarithm theorem is required.

## 6. Impact on the multicenter packet

For distinct dilation images, pairwise intersections have dimension at
most `m-2` and enter only lower support strata.  Theorems 2.1 and 3.1 show
that every coincident image already lies in the cone/torsion-coset branch
(4.3).  Thus `DILATION-COLLISION STRATIFICATION` from note 177 is reduced
to the single mixed rigidity target above; its additive and multiplicative
projection classifications are closed.  Note 179 closes the mixed target
as well; only quantitative proper-intersection bounds remain.
