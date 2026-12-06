# Audit of the conditional Ax--Schanuel closure

The previous conditional closure statement required two corrections.

First, a Schanuel counterexample of arity `m` satisfies
\[
 \operatorname {trdeg}_{\mathbb Q}\mathbb Q(a,e^a)<m,
\]
not `<2m`. For a counterexample of minimal arity, every proper subtuple
satisfies Schanuel, so the full locus has dimension at least `m-1`; failure
gives dimension at most `m-1`. Thus `dim W=m-1`.

Second, (AJR) as defined in Note 616 already assumes number-field vanishing
certificates for all Tate derivatives in the generator degree boxes. Those
are exactly the hypotheses of the finite-coideal lemma. Therefore
\[
 \mathrm{AJR}\Longrightarrow\text{finite Tate grid}
 \Longrightarrow\dim W\ge m,
\]
and AJR alone contradicts the minimal counterexample. The Casimir--Ferrers
symbol statement (SYM) is not used in this implication.

This exposes the real missing arrow:
\[
 \boxed{\text{Ax--Schanuel/exceptional geometry + symbol data}
 \;\not\Rightarrow\;\text{arithmetic Tate-jet vanishing}}
\]
in the current work. Ax--Schanuel concerns tangent directions of the
exponential graph, whereas the Tate translation `(2 pi i e_i,0)` is
transverse to that graph. A nonzero Ferrers symbol can certify an
interpolation map is injective; it cannot by itself certify that the images
of the actual relation jets are zero.

The main route now has a sharper division:

1. A geometric theorem must reduce a minimal counterexample to a precisely
   defined pointed exceptional object without assuming period propagation.
2. An arithmetic theorem must construct a branch-labelled period object
   whose comparison law forces finite Tate-jet vanishing.
3. A compatibility theorem must identify those arithmetic jets with the
   geometric relation generators. The Ferrers determinant proves
   faithfulness only after this identification.

The log-product determinant work supplies a concrete warning for item 2:
an artificial diagonal splice can preserve complex values and finite-rank
geometry while losing all useful common p-adic divisibility. The arithmetic
object must produce the target boundary and relation jets in one integral
comparison structure.
