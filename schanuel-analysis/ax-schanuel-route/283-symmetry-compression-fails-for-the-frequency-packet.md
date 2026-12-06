# Symmetry compression fails for the two-frequency packet

## Status

- `THEOREM`: the Galois/inversion representation of the packet has growing
  multiplicities, so the multiplicity-free mechanism of Note 282 is absent.
- `THEOREM`: symmetrizing the aligned determinant preserves, and under a
  field norm multiplies, the exact factorial deficit of Note 269.
- `BARRIER`: finite orbit closure alone cannot compress the terminal jet
  determinant to a bounded-support frequency relation.

## 1. The packet and its only universal finite symmetry

For the two-frequency packet of Note 266 put

```text
P=P_(U,V)={(b,i,j):0<=b<=U, -V<=i,j<=V},
n=2V+1,
N=|P|=(U+1)n^2.
```

The universal involution on the symmetric frequency box is

```text
iota(b,i,j)=(b,-i,-j).
```

It has

```text
F=U+1
```

fixed columns, namely `(b,0,0)`.  Hence, as a rational representation of
`C_2=<iota>`,

```text
Q[P] = Q[P]^+ direct_sum Q[P]^-,
dim Q[P]^+=(N+F)/2,
dim Q[P]^-=(N-F)/2.                                     (1.1)
```

### THEOREM 1.1 -- GROWING MULTIPLICITY

The trivial and sign representations occur in `Q[P]` with the
multiplicities displayed in (1.1), both of order `(U+1)n^2`.  In
particular the packet representation is maximally far from the
multiplicity-free module used in the CM-period argument.

This conclusion is unchanged by replacing point columns with the integral
Newton columns of Note 267: the binomial change is equivariant up to the
corresponding triangular realization of inversion, so the dimensions of
the two eigenspaces are invariant.

## 2. Galois conjugation only adds copies

Let `K` contain the entries of the algebraic radial/tangent frame and let
`Gamma` be a finite Galois group through which all coefficient conjugates
factor.  Closing the jet matrix under Galois conjugation produces the
direct sum of the conjugate matrices.  After restriction of scalars its
column representation is a summand/quotient of the evident module

```text
Q[Gamma] tensor Q[P].                                   (2.1)
```

Even when `Gamma` is abelian and `Q[Gamma]` itself is multiplicity-free,
each of its rational simple constituents is repeated at least

```text
dim Q[P]^+  or  dim Q[P]^-,
```

according to the inversion parity.  Thus Galois closure does not repair
the growing multiplicity.

### THEOREM 2.1 -- NO BOUNDED-SUPPORT ORBIT LEMMA

Galois/inversion stability by itself cannot imply that a nonzero relation
subspace contains a vector of bounded frequency support.

### Proof

The group `C_2` acts as the scalar `+1` on `Q[P]^+`.  Consequently **every**
rational subspace of `Q[P]^+` is `C_2`-stable.  A generic rational line in
this eigenspace has a nonzero coefficient on every inversion orbit, hence
support of order `N`, while a prescribed finite collection of
bounded-support vectors is avoided by a generic line.  Tensoring with the
Galois regular representation does not remove these multiplicity spaces.
Therefore no analogue of the CM `{0,+/-1}` witness lemma follows from the
available symmetries. `square`

This is exactly the phenomenon described abstractly in Remark 6.1 of the
CM paper: once a simple representation occurs with multiplicity, stable
copies form a positive-dimensional family and almost all copies avoid any
fixed finite set of short weight differences.

## 3. The determinant content is symmetry invariant

In the aligned model of Note 269, with `T=mn`, the two-dimensional square
minor is

```text
Delta_2=
 [G(m+1)^n G(n+1)^(m^2)/G(mn+1)]^n                    (3.1)
```

up to the harmless source-column convention recorded there.  It is a
rational number determined solely by the integer nodes and confluence
orders.

Frequency inversion replaces every node by its negative.  The confluent
Vandermonde changes only by a sign, so

```text
|iota(Delta_2)|=|Delta_2|.                              (3.2)
```

Galois conjugation of the algebraic frame fixes (3.1) in the aligned
rational model.  More generally the universal factorial factor in any
conjugate minor is the same.  Therefore for a coefficient field of degree
`d`, taking a norm gives

```text
log |Norm(Delta_2)|
=d log|Delta_2|
=-(d/2)nT^2 log m+O_m(d nT^2).                          (3.3)
```

### THEOREM 3.1 -- ORBIT CLOSURE CREATES NO SURPLUS

Neither inversion averaging nor Galois norm removes a positive fraction of
the factorial/Vandermonde determinant line.  A norm multiplies the
collision gain and the exact arithmetic content by the same field degree.
Thus orbit symmetrization remains arithmetically critical.

## 4. Consequence for the Ax--Schanuel route

The CM-period proof succeeds because its relation lattice is a rational
submodule of

```text
Q*1_G direct_sum Q[G]^-
```

with every simple constituent occurring once and because every odd
constituent contains a difference of two actual `H^1` weights.  Neither
property survives in the jet-frequency packet.

Accordingly, the proposed test in Note 282 has the answers:

1. multiplicity-free: **no**, with multiplicity `Theta((U+1)n^2)`;
2. bounded-support witness from symmetry alone: **no**;
3. orbit cost below the factorial scale: **no**, by (3.3).

This rules out finite Galois/inversion closure as the missing surplus in
Note 269.  A successful compression would need an additional algebraic
structure selecting one canonical copy inside each multiplicity space,
such as a commuting self-adjoint operator with simple spectrum, together
with a theorem that the terminal relation lattice is stable under it.
No such operator is presently supplied by the counterexample geometry.

## 5. Revised search target

The viable alternatives remain mechanisms which genuinely change the
determinant ledger:

1. quotient a positive-density family of confluence layers using equations
   of the counterexample locus;
2. obtain smallness at a second set of places not already encoded in the
   confluent determinant;
3. construct a high-index approximation alternative analogous to the
   second half of the `pi` proof; or
4. prove that minimal-counterexample geometry canonically diagonalizes the
   large inversion/Galois multiplicity spaces and eliminates most of them.

Finite symmetry without one of these additions cannot suffice.
