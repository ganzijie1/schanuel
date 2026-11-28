# Obstruction to an integral PD lift of the mixed direction

## 1. The mixed direction

Put

```text
R=Z[Z,W,W^(-1)],       D=partial_Z+W partial_W.
```

Over `Q`, the directional divided jets are `D^k/k!`. The tempting finite
place argument was to regard these as integral invariant PD operators on
`Ga x Gm`. This is false already in order two.

## 2. Exact order-two obstruction

There is no `Z`-linear operator `Theta:R->R` whose scalar extension to `Q`
has the form

```text
Theta = D^2/2 + alpha D + beta                         (1)
```

and is integral while remaining triangularly equivalent to the flag
`(1,D,D^2/2)`.

Indeed, integrality on `1` gives `beta in Z`. Integrality on `Z` gives
`alpha in Z`, because `D(Z)=1` and `D^2(Z)=0`. But on `W`,

```text
Theta(W)=(1/2+alpha+beta)W,
```

which is not integral. Thus no integral second divided jet can differ from
`D^2/2` only by lower jets. In particular there is no integral triangular
basis representing the same one-dimensional directional vanishing flag.

The same defect is visible directly from `(D^2/2)(W)=W/2`. It is the prime
`2` instance of the restricted-Lie obstruction: in characteristic `p`, the
additive and multiplicative summands of `D` have different `p`-power
behaviour. The tangent line spanned by `(1,1)` is not the Lie algebra of a
one-dimensional subgroup of `Ga x Gm`.

## 3. What Berthelot operators do provide

The separate operators

```text
partial_Z^[r],       binom(W partial_W,s)
```

are integral. Combining all terms with `r+s=k` gives the coefficient of
`P(Z+t,W(1+t))`. This has the same first-order tangent as the exponential
trajectory, but it does not give the same higher directional flag. At order
two the difference contains `W partial_W`, which cannot be recovered from
the lower `D`-jets. Consequently vanishing of the Roy packet cannot be
replaced by vanishing of the integral two-variable PD packet.

Berthelot's finite-level operators therefore supply an ambient arithmetic
differential-operator algebra, not an integral divided-power sequence for an
arbitrary mixed tangent vector.

## 4. Consequence for the finite-place route

The proposed characteristic-free `PD product theorem` does not apply to the
available data: its hypothesis would concern the larger mixed-jet packet,
not the consecutive `D`-jets supplied by Roy. Hence it cannot prove small-
prime saturation of the actual certificate matrix.

The exact lattice statement in `DIVIDED-POWER-EXPONENT-LEMMA.md` remains
valid when two genuine lattices with the stated exponent comparison have
already been constructed. What fails is the attempted construction of the
larger integral lattice from `D^k/k!`.

The finite target must instead be proved directly for ordinary jets, prime by
prime, or by a structured syzygy/resultant identity whose integer content is
controlled. The experiments suggesting one factorial remain evidence for
that local Smith theorem, but no longer have a PD-saturation proof.
