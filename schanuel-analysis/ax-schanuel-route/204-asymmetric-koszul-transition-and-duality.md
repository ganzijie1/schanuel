# Asymmetric Koszul transition and opposite-parity duality

## 1. Arbitrary rectangular truncation

Let

```text
S=K[x,y],       A_(P,Q)=S/(x^P,y^Q),            P,Q>=1.       (1.1)
```

Its Koszul resolution is

```text
K_(P,Q)=S tensor Lambda(e_x,e_y),
d(e_x)=x^P,       d(e_y)=y^Q.                                  (1.2)
```

Use the same odd cone-transition vector field as note 90,

```text
D_S=v(x)partial_x-v(y)partial_y,       v(z) in z^3K[[z^2]].    (1.3)
```

### THEOREM 1.1 -- ASYMMETRIC KOSZUL TRANSITION LIFT

There is an even derivation `D_K` of `K_(P,Q)` extending `D_S` and given on
the Koszul generators by

```text
D_K(e_x)= P v(x)/x e_x,
D_K(e_y)=-Q v(y)/y e_y.                                      (1.4)
```

It commutes with the differential.  Hence `exp(D_K)` is a filtered chain
automorphism for every finite jet truncation.  It preserves the even/odd
Veronese character splitting.

### Proof

The coefficients `v(x)/x` and `v(y)/y` have positive even order, so (1.4)
is defined and parity preserving.  On the first generator,

```text
dD_K(e_x)=P v(x)x^(P-1)=D_S(x^P)=D_Kd(e_x).                  (1.5)
```

On the second,

```text
dD_K(e_y)=-Q v(y)y^(Q-1)=D_S(y^Q)=D_Kd(e_y).                 (1.6)
```

The derivation rule proves `[d,D_K]=0` everywhere.  Since `D_K` raises the
filtration, its exponential is finite at each truncation and is a chain
automorphism.  QED.

For the missing-edge rectangle one takes

```text
(P,Q)=(L,L+1).                                                (1.7)
```

Thus equality of the two amplitude side lengths was not used by the cone
gauge transition.  The asymmetric module has exactly the same filtered
chain conjugacy as the square module.

## 2. Parity-projected exactness

Let `iota(x,y)=(-x,-y)`.  Give `e_x,e_y` the inverse characters of `x^P`
and `y^Q`.  The Koszul differential and the lift (1.4) are equivariant.

### COROLLARY 2.1 -- ASYMMETRIC VERONESE EXACTNESS

Both character projections of (1.2) are exact complexes over the even
Veronese ring.  Replacing every odd character module by the matrix
factorization of note 63 gives an explicit free resolution.  The transition
`exp(D_K)` acts by chain automorphisms on these resolutions.

### Proof

The ordinary Koszul complex is exact because `x^P,y^Q` is a regular
sequence.  In characteristic zero the two character idempotents are exact.
The matrix-factorization splice and Theorem 1.1 preserve exactness.  QED.

This proves that changing the square amplitude box to the missing-edge
rectangle creates no new cone-vertex homology and no obstruction to the
lower/upper chart gluing.

## 3. Gorenstein pairing and the parity switch

The socle of `A_(P,Q)` is `x^(P-1)y^(Q-1)`.  Define

```text
<f,g>=[x^(P-1)y^(Q-1)]fg.                                    (3.1)
```

### THEOREM 3.1 -- RECTANGULAR PERFECT DUALITY

The pairing (3.1) is perfect.  It sends total degree `b` to
`P+Q-2-b`, Hamiltonian weight `e` to `P-Q-e`, and parity character
`epsilon` to

```text
epsilon+(P+Q-2) mod 2.                                      (3.2)
```

### Proof

The unique complement of `x^i y^j` is
`x^(P-1-i)y^(Q-1-j)`.  The degree, weight, and parity formulas follow by
addition.  QED.

For `(P,Q)=(L,L+1)`, the socle degree is `2L-1`, so duality exchanges the
two parity sectors.  This differs from the square `(L+1,L+1)` source,
whose socle degree `2L` preserves parity.  The exchange matches the two
checkerboards of note 202 and must be retained in any terminal mapping-cone
argument.

## 4. Refined remaining comparison

Theorems 1.1 and 3.1 close the pure amplitude and cone-transition parts of
the asymmetric reduction.  The unresolved map is now precisely

```text
actual asymmetric Appell coefficient complex
       -> parity-projected K_(L,L+1) Weyl--Veronese complex. (4.1)
```

Its associated graded is the local checkerboard triangle of note 202, and
its untruncated chart transition is the chain automorphism of Theorem 1.1.
To prove the regularity bound of note 203 it remains to show that the
mapping cone of (4.1) has no generator beyond radial shift

```text
LB+L=2L(L+1).                                                (4.2)
```

No additional loss can be attributed to unequal rectangle exponents,
parity projection, cone-vertex torsion, or gauge transition; all four are
resolved explicitly above.  The only remaining possible loss lies in the
filtered frequency-grid comparison at the terminal row staircase.

