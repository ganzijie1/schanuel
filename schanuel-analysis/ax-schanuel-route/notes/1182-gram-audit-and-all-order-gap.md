# Gram audit and the exact all-order gap

The exact audit `tools/check-boundary-gram-and-tp-obstruction.py` now records
two complementary facts.

1. Naive total positivity cannot be the all-order argument.  At degree three,
   the sign-invariant product of five small minors is `-12`; independent row
   and column sign changes cannot remove this obstruction.
2. The coordinate-free replacement is valid: for a full-row-rank old prefix
   `P` and new block `C`,

   `det(C Pi C^T) = det((P stacked with C)(P stacked with C)^T)/det(P P^T)`,

   and the numerator is the Cauchy--Binet sum of squares of all maximal
   Plücker coordinates.  The sample exact Gram determinant is `225/41`.

This means that changing the actual quotient pivots (as happens on pages 4
and 5) is harmless for the rank question.  The finite-field audits already
give nonzero coupled minors through page 6 at the tested primes, but they do
not prove positivity or prevent cancellation in the associated graded ring.

The remaining local theorem is therefore sharply isolated:

> In the Rees filtration of every old-prefix/current-block pair, at least one
> maximal-weight Plücker coordinate has nonzero confluent-Vandermonde leading
> coefficient after the corrected triangular-jet and old-boundary reductions.

The failed page-4-to-6 run at a 120-second wall is only a computation-time
issue; it is not evidence against the statement.  The next useful proof
target is a direct construction of this one maximal-weight coordinate (or a
positive Gram specialization), rather than another fixed Ferrers minor.

Consequently the Schanuel route remains conditional: the local all-order
Plücker lemma and the independent adelic height gap are still unproved.
