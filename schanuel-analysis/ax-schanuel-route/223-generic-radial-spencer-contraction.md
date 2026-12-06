# Generic radial Spencer contraction in every arity

## 1. The normal component of the radial field

Let `G=G_a^m x G_m^m`, let `W` be the irreducible locus of a minimal
counterexample, and restrict to the smooth open set of note 158.  The radial
field

```text
R=sum_i x_i(partial_(x_i)+y_i partial_(y_i))                 (1.1)
```

has a normal component

```text
theta_R in Gamma(W,N_(W/G)).                                 (1.2)
```

### THEOREM 1.1 -- GENERIC TRANSVERSALITY

The section `theta_R` is nonzero at the generic point of `W`.

### Proof

If it vanished generically, `R` would preserve the prime ideal `I(W)`:
for every `f in I(W)`, the restriction of `Rf` to the dense smooth open
would be zero, hence `Rf in I(W)`.  Thus `W` would be `R`-invariant.
It contains the counterexample point and has dimension `m-1`, contradicting
the radial Ax--Schanuel bound `dim>=m+1` in note 157. QED.

## 2. Explicit normal-symbol contraction

At the generic point choose a conormal basis `e_1,...,e_(m+1)` such that

```text
theta_R(e_1)=u in K(W)^*,       theta_R(e_j)=0, j>1.         (2.1)
```

Let `i_theta` be contraction by `theta_R` on the exterior conormal algebra.

### THEOREM 2.1 -- GENERIC SPENCER ACYCLICITY

The complex

```text
(Lambda^* N_(W/G)^*, i_theta)                                (2.2)
```

is contractible over `K(W)`.  A contracting homotopy is

```text
h(omega)=u^(-1)e_1 wedge omega,                              (2.3)
```

and satisfies

```text
i_theta h+h i_theta=1.                                      (2.4)
```

### Proof

The standard contraction identity gives

```text
i_theta(e_1 wedge omega)=u omega-e_1 wedge i_theta(omega).
```

Divide by `u` and rearrange. QED.

This works in every exterior degree and is independent of the normal rank.

## 3. Filtered lift from the radial jet complex

Complete the ambient local ring along `W` and choose normal parameters
`z_1,...,z_(m+1)`.  Modulo the square of the normal ideal, the field is

```text
R=R_tan+sum_j theta_j partial_(z_j).                          (3.1)
```

The normal-order Rees symbol of the dual radial jet/Spencer differential is
exactly `i_theta`; tangential derivatives and nonlinear normal terms have
strictly lower normal order.

### THEOREM 3.1 -- FILTERED GENERIC CONTRACTION

On a dense open subset of `W`, every finite normal-degree and radial-jet
truncation of the radial comparison complex is filtered-contractible after
removing its canonical terminal pairing.

### Proof

Use (2.3) on the associated graded.  The error

```text
E=1-(dh+hd)                                                    (3.2)
```

strictly raises the normal-adic filtration because its principal symbol is
zero.  On a finite truncation, `E` is nilpotent.  Replacing `h` by the
finite homological-perturbation sum

```text
h(1+E+E^2+... )                                               (3.3)
```

gives an actual filtered contraction.  The canonical terminal pairing is
excluded because it is the boundary quotient rather than interior Spencer
homology. QED.

### COROLLARY 3.2

Positive normal-degree homology of the all-arity radial comparison is
supported on the proper tangency locus

```text
Z(theta_R) subsetneq W,                                     (3.4)
```

or on the projective/singular boundary.  There is no generic higher-arity
analogue of an unpaired `A_3` interior state.

## 4. Consequence and remaining global step

Theorem 3.1 proves clauses 1--2 of `GENERIC-KOSZUL RADIAL COMPARISON` in
note 158 and supplies the all-arity local replacement for the rank-two
four-state calculation.  Singular support has one lower Hilbert dimension
by note 158.

It does not yet prove the pointed clause.  A coherent boundary class may
be torsion over `W` and supported on (3.4) while still participating in a
global finite-degree identity for the anchor functional.  To finish the
higher-envelope branch one must prove that such a persistent torsion class
either:

1. radial-saturates to an invariant variety containing the counterexample
   point of dimension at most `m`, impossible by note 157; or
2. has lower-order rank and height and can be removed from the pointed
   Plucker line without changing its first surviving generic endpoint.

This is now a global support/saturation statement; generic normal-cone
acyclicity is no longer an open part of the all-arity comparison.
