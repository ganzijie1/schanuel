# Primitive pole completion has a Gram and Fitting no-go

## Status

`THEOREM` for ordinary matrix, graph-lattice, Schur-complement, and
stable-Fitting completions.  `BARRIER` for using such a completion to
combine finite-place primitivity with the full checkerboard Pluecker
contraction.

## 1. The highest pole residue fixes the auxiliary rank

Over a DVR with uniformizer `pi`, write a principal part as

\[
 T=\sum_\beta \pi^{-d_\beta}P_{s_\beta},
 \qquad d=\max_\beta d_\beta,
\]

and put

\[
 Q=(\pi^dT\bmod\pi).
\]

In every factorization, graph-lattice, or Schur completion which absorbs
the order-`d` pole through an auxiliary space of rank `r`, the image of
`Q` must lie in the reduction of that auxiliary space.  Hence

\[
 r\ge \operatorname{rank}(Q).
\]

A central antidiagonal is a reverse permutation, so `rank(Q)=n`.  More
generally the highest layer is a Hankel matrix and is generically full
rank.  Simple p-adic-zeta zeros therefore do not support an `o(n)`-rank
completion of the worst spike.

## 2. Exact Gram floor

Let `A` and `U` have the same `n`-dimensional target, let
`rank(U)=q`, and put `K=ker(U^*)`.  Cauchy--Binet, restricted to minors
which contain all `q` auxiliary directions, gives

\[
 \det(AA^*+UU^*)
 \ge
 \det(U^*U)\,
 \det\bigl((P_KA)(P_KA)^*\bigr).
\]

If `q=n` and `U` is a primitive integral full-rank completion in the
same global metric, then `det(UU^*) >= 1`.  Therefore

\[
 \|\wedge^n[A\mid U]\|_2\ge1,
\]

which contradicts the exponentially small upper bound required in
Note 454.  If `q<n`, only the `n-q` projected directions can retain the
checkerboard singular-value contraction.  But the full-rank central
pole forces `q=n`.

Thus a primitive finite-place pivot cannot simply be appended to the
same archimedean Pluecker vector.

## 3. Stable Fitting completion erases the target

Appending `U=I_n` makes

\[
 \operatorname{Fitt}_0(\operatorname{coker}[A\mid I_n])=(1),
\]

but this states only that the augmented map is surjective.  It discards
the arithmetic cokernel of `A`.  The correct relative object is the
projection of `A` to the quotient by `U`; it has rank `n-q`, and for
`q=n` its determinant line is zero-dimensional and carries no original
target information.

Stable addition therefore either leaves the original Fitting invariant
unchanged or trivializes the object whose nonunit divisor was needed.

## 4. Schur complements transfer the same length

If

\[
 A=R+UD^{-1}V,
\]

then the integral block matrix

\[
 C=\begin{pmatrix}R&U\\-V&D\end{pmatrix}
\]

satisfies

\[
 \det C=\det D\det A.
\]

Producing pole depths `d_1,...,d_q` forces `D` to have the corresponding
elementary divisors, so

\[
 v_\pi(\det D)=\sum_j d_j.
\]

The graph lattice has the same torsion length in its saturated quotient.
The irregular denominator has only moved into the auxiliary determinant;
it has not disappeared.  If `D` is unimodular, it cannot generate the
pole in the first place.

## 5. Consequence for the two candidate completions

Spectral-tail columns preserve the Cauchy/Hardy complex estimate, but
inherit the same Bernoulli--Iwasawa denominators.  A global primitive unit
minor among them would invoke the Gram floor; a merely local primitive
pivot must be paid by comparison indices at other places.

Second-fundamental-form or truncated-Hasse columns obey the bordered
alternative of Note 445: a unit cross-symbol restores a Cartier pivot
with no Smith gain, while a divisible cross-symbol is not primitive.
Covering a full-rank pole requires `n` independent pairings and returns
to the same floor.

`NO-GO.`  Ordinary rectangular completion, stable Fitting addition, and
Schur completion cannot simultaneously retain

1. the original rank-`n` arithmetic target,
2. a primitive full-rank finite-place pivot, and
3. the full rank-`n` checkerboard contraction at infinity.

The only remaining forms of escape are extra arithmetic structure making
the highest pole residue uniformly sublinear rank, or a genuinely
relative/derived determinant in which a nontrivial differential leaves
torsion after the auxiliary determinant has been cancelled.  A split
auxiliary determinant line cannot do so by the product formula.

