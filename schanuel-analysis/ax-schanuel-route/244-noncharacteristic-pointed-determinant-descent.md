# Noncharacteristic pointed descent by the determinant functor

## 1. The finite pointed Rees cone

Let `B_(U,V)` be the minimal-envelope source and let `J_T` be the global
radial restriction map of orders `<T` on `W`.  In the dual source lattice
put

```text
F_s=Sat(im(J_T^*)+K ell_0+...+K ell_s),                    (1.1)
```

as in notes 190--191.  At the first survival order `S`, the pointed line is

```text
P_S=F_S/F_(S-1).                                           (1.2)
```

Resolve `im(J_T^*)` by the finite radial Rees/Spencer complex, include the
lower anchor rows as the zero-mode boundary chain of note 184, and take the
mapping cone of the last row `ell_S`.  Denote this bounded pointed complex
by `C_(U,V,T,S)`.  Its only generic terminal homology is (1.2); note 223
contracts the nonterminal normal symbol, while notes 160--161 identify the
terminal class with the curvilinear socle.

The Knudsen--Mumford determinant functor gives, without choosing bases,

```text
det C = tensor_i (det C^i)^((-1)^i)
      =P_S tensor det(H_tors),                              (1.3)
```

where `H_tors` is supported on the tangency, singular, and projective
boundary loci.

## 2. Exact cancellation of the tangential state count

Assume the noncharacteristic condition of note 243:

```text
dh_1(a)!=0.                                                (2.1)
```

Over `K_0(W)`, tangential Hasse polarization identifies the frequency
associated graded of `C` with

```text
(pointed rank-two normal/radial complex)
 tensor
(tensor Newton complexes in m-1 tangent directions).       (2.2)
```

### THEOREM 2.1 -- POINTED DETERMINANT CANCELLATION

After saturation by the fixed tangent-frame and normal divisors, the
determinant of (2.2) is the determinant of its pointed rank-two factor.
No exponent proportional to the number of tangential standard monomials
survives.

### Proof

Every tensor Newton comparison is upper unitriangular on its actual pivot
subset by note 235, hence has determinant one.  For every nonterminal
Koszul pair, note 228 gives the alternating exponent

```text
sum_j (-1)^j binom(m-1,j)=(1-1)^(m-1)=0.                  (2.3)
```

The filtered perturbations have diagonal one and do not change the
determinant line.  Only the excluded terminal socle/anchor factor remains.
This is precisely the pointed rank-two determinant. QED.

This is an equality of determinant lines, not an average-slope estimate.
It therefore avoids the invalid inference from a small total degree to a
small maximum slope noted in note 191.

## 3. Integral descent

The tangent frame in note 243 is defined only over `K_0(W)`.  Its wedge
defines, however, a rational section of the algebraic line

```text
det Omega_W tensor det(N_(W/E))^(-1),                       (3.1)
```

on the fixed model of `W`.  Saturating by its divisor makes (1.3) and
Theorem 2.1 coordinate free.  The divisor is fixed independently of
`U,V,T,S`; tensor Pascal and Stirling gauges contribute only the explicit
divided-power factors of notes 176, 221, and 241.

### REDUCTION 3.1 -- NONCHARACTERISTIC POINTED HEIGHT

Assume that the determinant of the boundary/tangency torsion in (1.3),
after the fixed normal and frame divisors are saturated, is a product of
paired unit determinant lines and fixed boundary lines of slope
`O_W(U+V+T)`.  Then the primitive pointed line satisfies

```text
h(P_S)<=C_W[U log(U+2)+V log(V+2)+T+log(S+1)].             (3.2)
```

There is no multiplier equal to `dim B_(U,V)`, the jet-row rank, or a
tangential Hilbert function.

### Proof

Use (1.3) and Theorem 2.1.  The surviving rank-two factor has consecutive
Jacobi Smith slope `O((U+V)log(U+V+2)+log(S+1))` by notes 193 and 221.
The invariant-coordinate and graph gauges add `O_W(T+U+V)` by note 241.

The divisor in (3.1), the normal gcd of note 228, and compactification
boundaries are fixed line bundles.  Their contribution to one terminal
string is linear in its displayed source degrees, not in the number of
tangent states.  The stated torsion hypothesis and shifted truncation from
note 224 absorb the remaining contribution in the right side of (3.2).
QED.

The key point is exact alternating cancellation before applying any
Arakelov norm.  Bounding the terms of (1.3) separately would reintroduce a
false factor equal to their ranks.

The torsion hypothesis is not implied merely by its support having one
lower dimension.  In the anisotropic regime its raw rank can contain a
term of order `T^2 V^(m-3)`, much larger than the single-line analytic
gain.  Notes 224--225 prove the required pairing only for the explicit
arity-two checkerboard boundary.  An all-arity boundary-torsion
determinant pairing is still required here.

### Determinant-level progress and remaining saturation

Note 245 observes that every nonterminal boundary class retains the full
`m-1` tangent Koszul packet and one active normal factor.  These give `m`
finite differences on an arithmetic model of dimension `m`, annihilating
all positive-degree arithmetic Hilbert terms.  The curvilinear thickness
then costs only `O_W(T)` at the level of the total determinant.

This does not yet prove the hypothesis of Reduction 3.1 for a single
pointed quotient.  One still needs Target 4.1 of note 245: an integral
self-dual saturation identifying the first quotient with an opposite
primitive subline under the socle pairing.

Note 248 proves this primitive identification at every height-one prime,
but also proves that primitive self-duality does not bound an individual
Arakelov slope. Reduction 3.1 therefore still requires the opposite line
to be represented in a fixed global Newton/Hasse lattice with the stated
archimedean norm bound.

## 4. Product formula in the noncharacteristic branch

For `m>=3`, use note 192's one-center parameters

```text
U asymp V asymp L,
T=L sqrt(L/omega),       omega->infinity slowly.            (4.1)
```

Note 190 gives `log(S+1)=O_m(log L)`, and note 189 gives uniformly

```text
G(S)>=T log(T/L)-O_W(T)
    =(1/2+o(1))T log L.                                   (4.2)
```

Under Reduction 3.1, equation (3.2) yields

```text
h(P_S)=O_W(L log L+T)=o(G(S)).                             (4.3)
```

The normalized leading anchor coordinate is algebraic by note 189.
Applying the product formula exactly as in note 222 contradicts (4.2)--
(4.3).

### CONDITIONAL COROLLARY 4.1

If Self-Dual Boundary Saturation in note 245 holds, no higher-arity
minimal-envelope counterexample can satisfy `dh_1(a)!=0`.

## 5. Scope of the theorem

Theorem 3.1 uses the full pointed determinant complex, not merely the local
flowbox.  Its inputs are:

1. generic Spencer contraction, note 223;
2. curvilinear socle duality, notes 160--161 and 240;
3. tangential Hasse polarization, note 243;
4. tensor pivot invariance, notes 235 and 241; and
5. rank-two integral terminal slope, notes 193 and 221--225.

Note 245 supplies total determinant cancellation but not yet the required
maximum-slope saturation.  This note also does not address `dh_1(a)=0`,
where the first frequency symbol loses one rank and the determinant
cancellation must use a weighted characteristic flag.
