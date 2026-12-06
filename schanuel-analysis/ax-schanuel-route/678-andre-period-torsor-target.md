# André period-torsor target for the arithmetic module

## Observation from the period framework

The generalized André--Grothendieck period conjecture strengthens the
classical period conjecture by allowing the base field itself to contain
period functions.  In the period-torsor formulation this is the natural
framework for logarithms and exponential comparisons: the transcendence
degree lower bound is measured over the field of coefficients, while the
motivic Galois group controls the comparison torsor.

Bakker--Tsimerman's functional-period paper explicitly notes that the
André strengthening is the period-theoretic form whose numerical inequality
is Schanuel's conjecture.  Thus the arithmetic part of our route can be
reformulated as a special case of an André period-torsor inequality.

## Conditional period-torsor implication

Assume the following finite-dimensional statement for every Q-linearly
independent tuple `a`:

    (AGP_exp)  the comparison torsor carrying
               (a_1,...,a_n, exp(a_1),...,exp(a_n))
               has motivic Galois dimension at least n
               over Qbar.

Then

    trdeg_Q Q(a,exp(a)) >= n,

which is exactly Schanuel.  In the minimal-counterexample setup, a stronger
comparison theorem identifying the torsor's horizontal basis with the actual
generators of `I(W)` would additionally supply the finite pointed AJR
certificates required in Note 676 after truncation at the Noetherian
stabilization depth.  The dimension inequality alone does not imply those
pointwise jet identities.

## Relation to the Ax--Schanuel route

The differential Ax--Schanuel theorem controls the functional period map and
the dimension of its exceptional intersections.  The missing arithmetic step
is to identify the selected comparison fibre with a period-torsor point whose
motivic Galois orbit has the predicted dimension.  If that identification and
a horizontal jet comparison are available, the finite jet certificates follow
from the connection, and Notes 674--676 produce the pointed stable closure
contradiction.

This gives a clean division of labour:

    Ax--Schanuel  -> functional exceptional-intersection bound;
    AGP_exp       -> arithmetic comparison-torsor dimension;
    finite jets   -> pointed stabilization at the selected fibre.

## Limitation

`AGP_exp` is not currently proved for arbitrary exponential tuples.  The
period results for algebraic families, CM motives, or ordinary one-motives
only cover special classes and do not automatically realize an arbitrary
`(a,exp(a))`.  Therefore this note supplies a principled arithmetic target,
not an unconditional proof of Schanuel.

## Status

`REDUCTION`: the generalized André period inequality is a natural arithmetic
form of the missing Schanuel bound.

`OPEN`: construct the exponential comparison torsor and prove its predicted
Galois-dimension bound for arbitrary Q-independent tuples.
