# The one-chart Ferrers edge map has no second syzygies

Status: theorem.  The prospective elementary-square differential in Note
1014 is zero: the one-chart Pascal/Ferrers edge map is already injective.
The apparent `P''` square is a two-step propagation identity, not a cycle
among edge generators.

## 1. The source Weyl module

Let

```text
W=Q<z,D>/(Dz-zD-1)
```

and let `V_(c,H)` denote the formal generator whose Hermite realization is
`G_(c,H)` of Note 1014.  For every allowed `(c,H)`, `H>=1`, introduce an
edge generator `E_(c,H)`.  With `r_N,r_L,r_D,R` as in Note 1014, its first
differential is

```text
d1 E_(c,H)
 = P^(R-r_N) V_(c+1,H)
   -P^(R-r_L) V_(c,H)
   -{zP^(R-r_D)+R P'P^(R-1-r_D)}V_(c,H-1).       (1.1)
```

The Hermite realization of (1.1) is zero by the already proved Weyl edge
identity.

## 2. Triangular injectivity

### Theorem 2.1

For any finite Ferrers subset of the edge indices, `d1` is injective.
Consequently the one-chart Ferrers presentation has

```text
C2=0,             d2=0,             d1 d2=0.     (2.1)
```

### Proof

Suppose a finite combination

```text
sum_(c,H) Q_(c,H) d1 E_(c,H)=0,       Q_(c,H) in W                 (2.2)
```

is nonzero.  Choose the largest `c=c_*` occurring in its support.  At the
vertex `V_(c_*+1,H)`, after terms of larger `c` (of which there are none)
are removed, only `E_(c_*,H)` contributes.  Its coefficient is

```text
Q_(c_*,H) P^(R-r_N).                               (2.3)
```

The first Weyl algebra is a domain and `P^(R-r_N)` is nonzero, so (2.3)
forces every `Q_(c_*,H)=0`, a contradiction.  Descending induction in `c`
annihilates the whole combination.

The same proof works for an arbitrary Ferrers-shaped subset: it only uses
finite support and the unique highest-`c` pivot.  In particular, changing
the powers along an odd corner does not create a second syzygy.

## 3. Where the `P''` term really occurs

Two Pascal steps give

```text
F_(c+2,H)=F_(c,H)+2zF_(c,H-1)+z^2F_(c,H-2).       (3.1)
```

Normal ordering the last term requires

```text
P^R z^2
 =z^2P^R+2R zP'P^(R-1)
  +R P''P^(R-1)+R(R-1)(P')^2P^(R-2).              (3.2)
```

Thus the anticipated `P''` and `(P')^2` corrections are real, but (3.1)
still has the unique leading vertex `V_(c+2,H)`.  It is obtained by
substituting two instances of (1.1); it is not a signed square boundary and
does not lie in `ker d1`.

This distinction is important.  Adding a fictitious elementary-square
module would manufacture homology that is absent from the actual Pascal
presentation.

## 4. Symbolic verification

Run

```text
python tools/check-ferrers-edge-injectivity.py
```

The checker implements the Weyl product in normal form `z^aD^b`.  It
verifies (3.2), including the displayed `P''` and `(P')^2` expansion, for
`1<=R<=7`, and verifies 270 unique descending-`c` pivots through

```text
0<=c<=8,       1<=H<=30.                          (4.1)
```

It then checks the only correct degree-two map, the empty map `d2=0`, so
`d1d2=0` holds identically.

## 5. Consequence for the global construction

The local chart factor is a two-term presentation, not a three-term
cellular square complex.  The genuine degree-two terms in the eventual
global complex arise only after tensoring this injective chart
presentation with the frequency-grid and amplitude-rectangle Koszul
factors.  Their mixed Koszul signs must still be checked, but no additional
one-chart Ferrers square differential is missing.
