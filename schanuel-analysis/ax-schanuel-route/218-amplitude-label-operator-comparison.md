# Amplitude-label operators and the truncation boundary

## 1. Exact commuting label operators

For a spectral column write

```text
F_(e,d,u,v)(w,s)
 =s^e(1+w)^d exp(usw+avw/s).                                (1.1)
```

Define

```text
Ehat=s partial_s-usw+avw/s,                                 (1.2)
Dhat=(1+w)partial_w-(1+w)(us+av/s).                         (1.3)
```

### THEOREM 1.1 -- AMPLITUDE LABEL DIAGONALIZATION

The operators (1.2)--(1.3) commute and satisfy

```text
Ehat F_(e,d,u,v)=e F_(e,d,u,v),
Dhat F_(e,d,u,v)=d F_(e,d,u,v).                             (1.4)
```

### Proof

Put `X=usw+avw/s`.  Then

```text
Ehat=exp(X)(s partial_s)exp(-X),
Dhat=exp(X)((1+w)partial_w)exp(-X).                          (1.5)
```

The two ungauged Euler operators commute and have eigenvalues `e,d` on
`s^e(1+w)^d`.  Conjugation proves both assertions. QED.

On the lower chart `w=sz`, these become

```text
Ehat=s partial_s-z partial_z-us^2z+avz,
Dhat=(1+sz)/s [partial_z-(us^2+av)].                         (1.6)
```

This is the previously missing concrete meaning of the map `Phi_low` in
Reduction 4.1 of note 217.

## 2. Substitution in the banded resolution

Let `H(e,d,t)` be the odd-degree Hilbert--Burch matrix of note 217 and set
`t=1`.  Since `Ehat,Dhat` commute, entrywise substitution gives a complex

```text
H(Ehat,Dhat,1).                                              (2.1)
```

### THEOREM 2.1 -- UNTRUNCATED SPECTRAL FIBRE DIAGNOSIS

On the direct sum of the complete spectral columns indexed by the proper
checkerboard, (2.1) decomposes into the scalar Hilbert--Burch fibres.  At
each reduced checkerboard point their homology is the local complete-
intersection Koszul fibre, with dimensions

```text
1,2,1.                                                       (2.2)
```

### Proof

Theorem 1.1 gives the simultaneous eigenspace decomposition, and substitution
therefore gives the scalar fibre of the Hilbert--Burch resolution.  A reduced
point of a plane point scheme is locally cut out by a regular system of two
parameters.  Tensoring its local resolution with the residue field gives the
two-generator Koszul homology `Lambda^*(K^2)`, whose dimensions are (2.2).
Equivalently, `H(e,d,1)` has rank `k-1`, not rank `k`. QED.

This persistent local Tor is expected: it is the vertex Koszul module already
present in notes 64, 87, and 204.  The operator substitution does not remove
it; it identifies it exactly and prevents it from being confused with an
additional checkerboard comparison class.

## 3. The sole remaining defect is the top radial edge

Let `Pi_T` project a formal series to radial orders `<T`.  The exponential
conjugations in (1.5) are finite unitriangular automorphisms after applying
`Pi_T`.  Derivatives preserve the truncation, while multiplication by `w`
or `z` fails to commute with it only at order `T-1`:

```text
[Pi_T,w]f=-w [w^(T-1)]f,
[Pi_T,z]f=-z [z^(T-1)]f.                                    (3.1)
```

### COROLLARY 3.1 -- BANDED EXTRA-HOMOLOGY REDUCTION

For odd `L`, after quotienting by the expected local Koszul fibres (2.2),
any *additional* homology of the truncated complexes in (4.1) of note 217
is supported on the final radial layer.  It is computed by applying the
boundary functional (3.1) to the at-most-three nonzero quadratic entries in
each column of `H`.

### Proof

Away from the final layer, truncation commutes with every term of
(1.2)--(1.3), so the fibre homology remains precisely (2.2).  The commutator
formula shows that the difference between the full and truncated complexes
factors through the final coefficient projection.  Bandedness of `H` gives
the last assertion. QED.

This is the operator version of the boundary defect in note 214.  It also
shows why full-rectangle strictness alone was insufficient: the quotient
does not create interior Tor, but its top-edge commutator must still be
shown surjective.

## 4. New reduced target

### TARGET ODD BANDED ENDPOINT SURJECTIVITY

At the paired orders `(T_L^--1,q_L^-)`, prove that the top-edge map obtained
from (3.1) and `H(Ehat,Dhat,1)` creates no homology beyond the local Koszul
fibres (2.2), and that those fibres map exactly to the four chart classes
already counted in note 87.

Its associated-graded determinant is the nonzero central-binomial square

```text
[binom(2k,k)/4^k]^2,       L=2k+1,                           (4.1)
```

from note 216.  What remains is to prove that lower normal-ordering terms
cannot cancel this endpoint pivot.  The frequency order lies strictly below
`2B`, so note 86 excludes a lower/upper grid-overlap correction.  Thus the
universal odd-degree comparison has been reduced to one explicit
upper-triangular endpoint calculation modulo a known Koszul fibre, not a
claim of absolute Tor-vanishing.

This target is proved in note 219 by the raising-symbol filtration and the
finite-grid degree bound.
