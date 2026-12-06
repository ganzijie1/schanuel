# Every counterexample yields a kernel-anchored defect-one circuit

Put `T=2 pi i`, so `e^T=1`. Starting from any Schanuel counterexample `a`,
adjoin `T` if it is not already in the rational span. If `a` has length `n`
and transcendence degree at most `n-1`, then `(a,T)` has length `n+1` and
transcendence degree at most `n`; hence it is again a counterexample. If `T`
was already in the span, make a `GL_n(Q)` basis change so that `T` is one of
the coordinates. After clearing denominators the exponential coordinates
are related by a torus isogeny; passing to the required roots is a finite
algebraic extension, so the transcendence degree is unchanged.

Therefore there exists a rationally independent counterexample of the form
\[
 (b_1,\ldots,b_{m-1},T).
\]
Choose one with minimal `m` among all counterexamples whose span contains
`T`. Delete any non-kernel coordinate `b_i`. The remaining `(m-1)`-tuple
still contains `T`, so restricted minimality gives transcendence degree at
least `m-1`. It is a subfield of the full counterexample field, whose
transcendence degree is less than `m`. Consequently
\[
 \operatorname {trdeg}_{\mathbb Q}
 \mathbb Q(b,T,e^b)=m-1,
\]
and every deletion of a `b_i` also has transcendence degree exactly `m-1`.
The omitted pair `(b_i,e^{b_i})` is algebraic over that deletion field.

Thus a kernel-anchored minimal counterexample is again a defect-one
predimension circuit in every direction needed for the deck argument. The
deletion of `T` itself need not satisfy Schanuel and is not used.

Introduce an algebraic coordinate `Z` for `T`. The deck action becomes
\[
 \tau_k:(Z,X,Y)\longmapsto(Z,X+kZ,Y),
\]
which is a unipotent algebraic action defined over `Q`. At the comparison
point `Z=T`, it is exactly logarithmic branch translation. This removes the
coefficient-field ambiguity that affected translations written directly
with the numerical constant `2 pi i`.

The FDDP closure theorem can now be stated with `v` supported only on the
`b`-coordinates. A `GL_{m-1}(Z)` change among those coordinates preserves
the distinguished kernel coordinate. If FDDP produces a line in one
`b`-direction, projection away from that coordinate gives an
`(m-1)`-tuple still containing `T` with transcendence degree at most `m-2`,
contradicting kernel-anchored minimality.

This does not prove deck invariance of the relation locus. It does put the
missing statement into a rational algebraic group action with a fixed Tate
coordinate, which is the correct setting for a theta cocycle, Rees module,
or finite tensor-period comparison.
