# Period theorem base-field mismatch

## What the functional theorem actually assumes

In the comparison-torsor construction, the functional period theorem takes a
finitely generated extension `k/C`, where `C` is the complex constant field.
The arc point and the meromorphic germ field `k_gamma^an` describe a generic
variation over a complex function field.  The theorem then bounds the
transcendence degree of the period coordinates over `k` by the relative
motivic Galois dimension.

## Why this does not directly cover Schanuel

For Schanuel one starts with fixed complex numbers
`alpha_1,...,alpha_n` and the arithmetic base

    Q(alpha_1,...,alpha_n).

This field is not a finitely generated extension of the complex constant field
`C` in the sense used by the functional comparison-torsor theorem.  Replacing
the function-field base by this arithmetic field changes the relative
monodromy and the specialization problem; the proof of the functional theorem
does not supply that replacement.

Consequently, one cannot simply apply Theorem 4.25 of the functional-period
paper to the fixed logarithms `log(alpha_i)`.  A separate arithmetic
period-torsor theorem is required.

## Exact strengthening needed

The missing statement can be formulated as follows.  For every finitely
generated arithmetic field `K=Q(alpha_1,...,alpha_n)` and the selected
logarithm branch, construct a comparison torsor whose relative motivic group
has dimension `n+1` and whose period field contains

    2*pi*i, alpha_1,...,alpha_n, log(alpha_1),...,log(alpha_n).

Then the André period inequality gives Schanuel.  A horizontal version of the
same construction, compatible with the relation ideal `I(W)`, gives the
finite pointed AJR needed by Note 676.

## Status

`PROVED DISTINCTION`: the functional theorem and the arithmetic fixed-fibre
theorem have different base-field hypotheses.

`OPEN`: arithmetic-base comparison torsor with branch control and finite
horizontal jets.
