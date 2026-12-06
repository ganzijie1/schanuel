# Minimal Schanuel defect reduces to one relative extension

## Predimension

For an exponential field extension `F subset L` and a finite tuple `u`, write

    delta(u/F)
      = trdeg_F F(u,exp(u))
        - ldim_Q(u / (F + ker(exp))).

Schanuel is the assertion that `delta(u/Qbar) >= 0` for every finite tuple.
The predimension is submodular under adjoining tuples.

## Minimal-defect reduction

Assume a counterexample exists and choose one of minimal Q-linear arity.  After
removing a maximal tuple of zero/positive defect, it can be written as
`(b,c)` with the following properties:

    delta(b/Qbar) >= 0,
    delta((b,c)/Qbar) < 0,

and every proper subtuple has nonnegative defect.  Submodularity then gives a
relative one-dimensional failure

    trdeg_{F_b} F_b(c,exp(c))
      < ldim_Q(c / (F_b+ker(exp))),

where `F_b=Qbar(b,exp(b))`.  Since the quotient linear dimension of one new
coordinate is at most one, this is equivalently

    c is Q-linearly new modulo the kernel,
    but trdeg_{F_b} F_b(c,exp(c)) = 0.

Thus every minimal counterexample contains a one-dimensional relative
extension whose *whole exponential pair* is algebraic over the previously
generated field:

    c in F_b^alg,   exp(c) in F_b^alg,

while `c` remains Q-linearly new modulo `F_b+ker(exp)`.

Equivalently, after replacing `F_b` by its algebraic closure inside `C`, the
terminal element is an algebraic logarithm

    c = log(gamma),   c,gamma in F_b^alg,

whose logarithm is nevertheless Q-linearly new modulo the lower field and the
exponential kernel.  This is the exact negative relative-Schanuel pattern,
and is strictly stronger than the usual one-variable Lindemann theorem because
the base field already contains other exponential coordinates.

## Geometric meaning

The pair `(c,exp(c))` lies on a zero-dimensional fibre over the lower-arity
exponential field, while its logarithmic direction is independent modulo the
kernel.  In the Ax--Schanuel geometry this is exactly the terminal character
layer left after all higher-dimensional exceptional translates have been
peeled off.

The pointed period-torsor target can therefore be weakened to:

    no one-dimensional kernel-relative extension with
    trdeg_{F_b} F_b(c,exp(c))=0.

Proving this terminal statement for every finitely generated exponential base
would imply the full Schanuel conjecture by induction on arity.

## Caveat

This reduction does not prove the terminal statement.  It only shows that a
putative proof need not establish a simultaneous `n`-dimensional period
inequality.  The remaining arithmetic problem is the fixed-fibre exclusion of
this one-dimensional algebraic exponential extension.

## Status

`PROVED REDUCTION`: minimal negative predimension yields a one-dimensional
relative negative extension.

`TARGET`: exclude that terminal extension using the pointed period torsor or
the Ax--Schanuel exceptional-intersection geometry.
