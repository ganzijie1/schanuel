# Faithful theta descent of the relation is already deck closure

The finite Heisenberg/theta representation acts on sections of a line
bundle that already descends to a complex torus.  An arbitrary polynomial
relation of `W` does not have that property.  The obstruction can be stated
without representation theory.

## Faithful-gauge lemma

Let `P(s)` be a polynomial and suppose there are entire nowhere-vanishing
functions `Q(s)` and `A(s)` such that
\[
 F(s)=P(s)Q(s),
 \qquad F(s+1)=A(s)F(s).                               \tag{1}
\]
Then either `P` has no zero or `P` is identically zero.

Indeed, `Q` and `A` never vanish, so (1) implies
\[
 P(s)=0\quad\Longleftrightarrow\quad P(s+1)=0.         \tag{2}
\]
If `P` has one zero, (2) gives infinitely many distinct zeros; hence the
polynomial is zero.

Apply this to the deck restriction
\[
 P_f(s)=f(T,b+sTv,e^b).                                \tag{3}
\]
Because `p in W`, `P_f(0)=0`.  Therefore a nowhere-vanishing gauge turning
`P_f` into a theta/quasi-periodic section forces `P_f=0`, which is exactly
the full deck-line conclusion of Notes 2286--2288.

## Consequence

A direct faithful embedding of the relation ideal into a theta line bundle
cannot be the missing proof: its existence already assumes the desired
periodic zero divisor.  Allowing a gauge with zeros or poles avoids the
lemma only by adding or cancelling zeros, so evaluation of the theta
section no longer faithfully detects `f=0`.  One must then separately
control those extra divisors, which restores the original problem.

The standard Heisenberg action and its positive Hermitian metric therefore
transport descended theta sections, but do not create descent for
`I(W)`.  The positive-Gram criterion of Note 2296 remains valid as a
conditional closure theorem; this lemma shows that its comparison functor
must contain new arithmetic zero-production, not merely a theta
trivialization or a unitary torsion translation.

This also identifies the legitimate role of the Catalan/Hermite
determinant: it must first force an additional translated zero (or a
vertical derivative zero).  Theta quasi-periodicity can amplify that zero,
but cannot supply the first one by a faithful nonvanishing gauge.
