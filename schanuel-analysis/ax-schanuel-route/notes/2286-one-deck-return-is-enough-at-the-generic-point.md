# One deck return is enough at the generic point

Let `K=Qbar`, let `W` be the irreducible `K`-locus of the
kernel-anchored point
\[
 p=(T,b,e^b),
\]
and let `v in Z^r` be nonzero.  The rational additive action is
\[
 \tau_s(Z,X,Y)=(Z,X+sZv,Y).
\]

## Generic one-return lemma

**Lemma.** If `tau_1(p) in W`, then `tau_s(W)=W` for every `s in C`.

**Proof.** For `f in I(W)`, the assumed membership gives
\[
 (\tau_1^*f)(p)=f(\tau_1p)=0.
\]
The point `p` is `K`-generic in `W`, so every `K`-polynomial vanishing at
`p` belongs to `I(W)`.  Hence
\[
 \tau_1^*I(W)\subseteq I(W).
\]
Both ideals are prime of the same height, because `tau_1^*` is an
automorphism.  The inclusion is therefore equality.  Thus `tau_k(W)=W`
for every integer `k`.

The stabilizer of `W` inside `G_a` is Zariski closed: it is cut out by the
coefficients in `s` of the remainders of `tau_s^*f` modulo `I(W)` for a
finite generating set (equivalently, use the standard closedness of the
stabilizer of a closed subvariety under an algebraic group action).  It
contains every integer.  Since the integers are Zariski dense in `A^1` in
characteristic zero, the stabilizer is all of `G_a`.  `square`

An elementary last step avoids any stabilizer theorem.  For every integer
`k`, every `f in I(W)`, and the generic point `p`, one has
`f(tau_k p)=0`.  But `f(tau_s p)` is a polynomial in `s` with coefficients
in `C`; it vanishes at infinitely many integers, hence is identically zero.
This puts the full line `tau_s(p)` in `W`, which is all that the minimality
contradiction needs.

## One-step deck principle

The former finite directional deck principle can therefore be replaced by:

> For the `K`-locus of every kernel-anchored minimal Schanuel
> counterexample, there is a primitive `v in Z^r` such that
> `tau_1(p) in W`.

If this one-step deck principle holds, the lemma supplies the whole affine
line.  Projecting away the corresponding additive coordinate, exactly as
in Notes 2279 and 2280, produces a shorter tuple still containing `T` with
transcendence degree at most its length minus one.  This contradicts
kernel-anchored minimality.  Hence the one-step principle implies
Schanuel's conjecture.

## Consequences for the determinant route

There is no intrinsic required order `D_v`, no need to overcome arbitrary
multiplicity, and no need to propagate `D_v+1` remote values.  The exact
missing equality is simply
\[
 f(T,b+Tv,e^b)=0\qquad(f\in I(W)).                         \tag{1}
\]
Equivalently,
\[
 (\Delta_v f)(p)=0,
 \qquad \Delta_v=\tau_1^*-1,                              \tag{2}
\]
because `f(p)=0`.  Once (2) holds on a finite generating set, genericity
upgrades it to ideal invariance and all higher finite differences vanish
automatically.

Thus a theta, period, height, or Hermite-determinant construction has one
precise job: force a single nontrivial branch translate to satisfy the same
`Qbar`-relations.  The Pascal/Newton apparatus of Note 2285 can still make
an auxiliary determinant integral, but it must culminate in (1); higher
jet bookkeeping cannot substitute for this global arithmetic transport.

This is a genuine reduction of the remaining gap, not a proof of the
one-step principle.
