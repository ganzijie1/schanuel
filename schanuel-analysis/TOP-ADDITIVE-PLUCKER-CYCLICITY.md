# Top-additive Plucker cyclicity

The finite audit in this note has now been replaced by the all-`n` proof in
`TOP-ADDITIVE-PLUCKER-UNIFORM-THEOREM.md`.  The audit remains as an
independent exact regression test.

## 1. Exact boundary problem

Let `A_(n-1)` be the top additive matrix and let

```text
B=q^M exp(K).
```

After all lower coefficient variables are set to zero, the orbit pencil is

```text
A_(n-1)(p I+r B).                                      (1)
```

Its maximal minors are binary forms of degree `2n`.  The pure top-layer part
of the flag ideal is the complete space

```text
Sym^(2n)(span{p_(n-1),r_(n-1)}),                       (2)
```

of dimension `2n+1`.  Hence the highest boundary block is closed exactly
when the Plucker-coordinate polynomials of (1) span all binary forms in (2).

Equivalently, put `p=1,r=z`.  If `w_s` is the coefficient of `z^s` in

```text
wedge^(2n)(A_(n-1)(I+zB)),
```

then the target assertion is linear independence of
`w_0,...,w_(2n)`.  This is a cyclicity statement for one explicit
Grassmannian orbit, not the full flag induction.

## 2. Exact finite audit

For each `n` and `q`, the audit selects `2n+1` Plucker charts modulo the
prime `1000003`, using only their evaluations at `z=0,...,2n`.  It then
recomputes all selected chart determinants over the integers and takes the
integer determinant of the resulting `(2n+1) x (2n+1)` evaluation matrix.
Thus a reported nonzero result is a characteristic-zero certificate; the
modular phase only chooses a small chart family.

The result through `n=8` is

```text
q=2:  rank 2n+1 for n=1,...,8;
q=1:  rank 2n+1 for n=2,...,8.
```

The exceptional case `n=1,q=1` has rank one, as it must: all Pascal blocks
are scalar and (1) is proportional to `p+r`.

## 3. Consequence and remaining proof

For every audited inductive layer `n>=2`, the pure highest block is already
complete even at the spectral collision point `q=1`.  Therefore the known
global rank drop at `q=1` cannot come from failure of the highest symmetric
power (2).  It lies in the inherited lower-layer sector and in its gluing to
the new block.

This sharply locates the missing strictness theorem.  After applying the
known collision localization to the lower module, one needs to prove that
the coefficient filtration introduces no additional extension torsion
between it and the cyclic top Plucker curve.  A uniform
proof of top cyclicity itself should come from the jet filtration of

```text
I+z exp(K).
```

At `z=-1`, its jet-zero columns acquire an exact factor `z+1`, while every
higher jet has a leading lowering term.  Producing charts with every
valuation `0,...,2n` would give a triangular proof of the independence of
the `w_s`.  The finite audit finds such valuations in every tested layer,
but an explicit all-`n` chart formula is still required.

There is already a balanced nonzero chart compatible with the local Pascal
lemma.  For even `n`, assign each jet order alternately to nodes one and two
and take both multipliers.  For odd `n`, put the last jet at node zero and
alternate the remaining jets between nodes one and two.  The selected column
degrees are exactly `0,...,2n-1`, so their coefficient determinant is
triangular and nonzero.  No one `(node,epsilon)` Pascal block is used more
than `floor(n/2)` times.  The compound minors on every occupied block are
therefore in the unimodular range of
`SPECTRAL-COLOR-COMPOUND-SURJECTIVITY.md`.

The residual all-`n` lemma is now precise: in the Cauchy--Binet expansion
after applying `I+zB`, choose output charts for which this balanced additive
chart (or a controlled variant of it) is the unique lowest `(z+1)`-valuation
term for each valuation `0,...,2n`.  Pascal total positivity prevents local
cancellation; uniqueness across intermediate additive charts is the missing
tropical matching statement.
