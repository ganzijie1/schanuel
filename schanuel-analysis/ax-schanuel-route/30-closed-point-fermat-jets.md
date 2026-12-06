# Closed-point Fermat jets as a genuine rank-collapse mechanism

## 1. Repairing the generic-residue obstruction

At the generic point of a positive-dimensional special fiber, a torus
coordinate is transcendental and need not satisfy any Fermat congruence.
This was the obstruction in `16-frobenius-prank-defect.md`.

At a closed point with finite residue field, the situation is different. Let
`xi` be a point of a good special fiber with residue field `F_q`, where
`q=p^f`. For an integer `s>=1`, put

```text
N=p^s(q-1).
```

## 2. High-jet collapse theorem

### THEOREM 2.1 (closed-point Fermat jet collapse)

On `G=Ga^m x Gm^m`, the reduction of `[N]` maps every `F_q`-point to the
identity:

```text
[N](x,y)=(0,1) mod p.
```

More strongly, all positive Hasse derivatives of total order less than
`p^s` vanish. Equivalently, `[N]` maps the `(p^s-1)`-st infinitesimal
neighborhood of every `F_q`-point into the corresponding infinitesimal
neighborhood of the identity with zero linear-through-`(p^s-1)` jet.

### Proof

The additive coordinates are multiplied by `N`, hence vanish modulo `p`;
all their higher derivatives are zero. For a torus coordinate, write locally
`y=y_0(1+T)` with `y_0 in F_q^*`. Then

```text
y_0^N=1
```

and in characteristic `p`

```text
(1+T)^N
 = ((1+T)^(p^s))^(q-1)
 = (1+T^(p^s))^(q-1).
```

There are no terms of degree strictly between zero and `p^s`. These
coefficients are exactly the Hasse derivatives. QED.

## 3. Why this differs from the p-rank mismatch

The collapse in Theorem 2.1 concerns an actual algebraic morphism on finite
jet schemes. Therefore an evaluation matrix obtained by restricting global
sections after `[N]` to these closed-point jets genuinely has low rank modulo
`p`.

It does not infer rank loss from an `L^p`-linear dependency, and it does not
compare that dependency to a full Vandermonde by a hidden basis change. The
counterexample in `23` is therefore avoided.

## 4. Size of the collision packet

If the special fiber of the arithmetic model of `W` is geometrically
irreducible of dimension `r`, Lang--Weil predicts about `q^r` rational points
over `F_q`. An order-`p^s-1` jet neighborhood on a smooth `r`-fold has length

```text
binom(p^s-1+r,r) asymptotic to p^(sr)/r!.
```

Thus the total collapsed target has scale

```text
q^r p^(sr),
```

while the natural exponential/dilation monomial packet in `m` independent
directions has scale `p^(sm)`. The ratio again contains the Schanuel defect

```text
p^(s(m-r)),
```

but now it arises from a concrete finite collection of closed-point jets.

## 5. Exact verification

The checker

```text
python ax-schanuel-route/tools/check-closed-point-fermat-jets.py
```

verifies for several primes, residue degrees, and jet levels that

```text
binom(p^s(q-1),j)=0 mod p,  1<=j<p^s,
```

and checks the pointwise collision on prime-field torus points.

## 6. Remaining global bridge

The closed points live only in the special fiber and do not have one
canonical collection of complex lifts. The right construction is therefore
not a square complex-evaluation determinant. It is an arithmetic restriction
map from a lattice of global sections to the torsion jet scheme in the
special fiber. Its kernel supplies integral auxiliary sections; those
sections are then restricted separately to the complex exponential graph.

This is exactly the rectangular architecture required by `24`.

## 7. TARGET FERMAT-JET-SLOPE

On a fixed projective arithmetic model of `W`, construct a section lattice
`S_D` and the restriction map

```text
S_D -> H^0(Z_(p,f,s), L^D),
```

where `Z_(p,f,s)` is the union of the collapsed order-`p^s-1` neighborhoods
of the `F_q`-points, such that:

1. the source rank exceeds the effective collapsed target rank by the scale
   predicted from `m-r`;
2. an arithmetic Siegel/slope lemma produces a primitive nonzero kernel
   section with complete height control;
3. Theorem 2.1 yields the required finite-place divisibility without a
   Cartier/Vandermonde comparison;
4. the exponential-polynomial zero estimate in `26` proves that the complex
   restriction is not identically zero;
5. a multicenter or two-radius estimate makes its first nonzero complex jet
   smaller than its coefficient, capacity, and horizontal-divisor costs.

Theorem 2.1 completes the finite-jet collision input. Clauses 1--5 require a
global choice of section space and metric; clause 5 remains the strictness
gate.
