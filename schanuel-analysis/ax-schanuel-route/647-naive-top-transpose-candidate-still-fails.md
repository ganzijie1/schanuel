# The naive top transpose candidate is still insufficient

## Test

Note 646 identifies the top kernel with the dual of the interior (b=L-2)
cokernel. A first attempt at the corresponding centered-Stirling row was to
keep the top layer (h=2L+1) but replace the endpoint annihilator power
(P^{L+2}) by the interior power (P^L).

For (L=5), the exact finite-field check over (mathbf F_{1000003}) gives:

```text
top layer h=11, candidate power=5
lower: constraints=3080, rank=184, augmented_rank=185
upper: constraints=3080, rank=184, augmented_rank=185
```

So merely changing (P^7) to (P^5) does not produce a valid top relation.

## Meaning

The Gorenstein identity in Note 646 is an identity of graded multiplication
maps. The actual centered-Stirling row map also contains:

1. the Appell/Weyl normal-ordering coefficients;
2. the reflection sign and frequency reversal;
3. the vertex Koszul transpose, which may mix several radial layers.

Those transformations cannot be replaced by a scalar change of annihilator
power. The top comparison must be built as the full transpose of the filtered
interior chain map, not by substituting the interior polynomial into the top
layer formula.

## Revised endpoint target

Let (Phi_{L-2}) denote the complete filtered interior chain map, including
its lower-tail corrections. Construct its finite Gorenstein transpose

```text
Phi_top = K_vertex o Reflection o Phi_(L-2)^t o K_vertex^(-1),
```

on the top block. The required top row is the image of the endpoint kernel
under this composite. This target is finite and explicit once
(Phi_{L-2}) is known, but it is not the one-layer `P^L` candidate tested
above.

## Status

`EVIDENCE`: direct (L=5) test rejects the scalar power-substitution.

`TARGET`: compute the full reflected Gorenstein transpose of the interior
filtered chain map.
