# The common function field is the exact horizontal transfer

## Status

`EXACT TRANSFER CRITERION / VERTICAL-TORSION NO-GO`.  A comparison between
one complex formal neighbourhood and one `p`-adic formal neighbourhood does
not require a finite-flat integral family.  It is enough, and essentially
necessary, that both ideals descend to the **same circuit function field**.
For such an ideal every truncated Hilbert function is unchanged by extension
to a nonarchimedean completion or to the selected complex embedding.

This isolates the precise defect of the present Katz certificate.  Its Smith
length is vertical torsion over `O_v`; after passing to the fraction field it
need not define any ideal at all.  Vertical length therefore cannot be used
as a complex jet length.  The required input is a horizontal Fitting ideal
over the circuit function field whose nonarchimedean realization is the
generic-fibre saturation of the Katz construction.

## 1. The circuit function field

Let `k` be a number field over which a hypothetical minimal locus `W` is
defined, and put

\[
 K=k(W),\qquad R_K=K[[t_1,\ldots,t_d]],\qquad d=n-1.       \tag{1.1}
\]

The selected generic complex point gives an embedding

\[
 \iota_\infty:K\hookrightarrow\mathbf C.                  \tag{1.2}
\]

For a nonarchimedean place `v` of a finite model of `K`, write `K_v` for a
complete extension receiving `K`.  Set

\[
 R_\infty=R_K\widehat\otimes_{K,\iota_\infty}\mathbf C,
 \qquad R_v=R_K\widehat\otimes_KK_v.                       \tag{1.3}
\]

At each finite jet order the completed tensor products in (1.3) are just
ordinary scalar extensions, since `R_K/m^(N+1)` is finite-dimensional.

The exponential residual ideal also has a common function-field form.  On
the formal diagonal based at the generic point, use increments
`X_i=x_i(t)-x_i(0)` and ratios `Y_i=y_i(t)/y_i(0)`.  Then

\[
 F_i=Y_i\exp(-X_i)-1\in K[[t_1,\ldots,t_d]],               \tag{1.4}
\]

and put `I_K=(F_1,...,F_n)`.  Under (1.2), (1.4) is the normalized form of
`y_i(t)-exp(x_i(t))`; multiplication by the nonzero constant `y_i(0)` does
not change the ideal.  Thus `I_K R_infty=I_exp`.

## 2. Exact invariance of truncated intersection lengths

### Theorem 2.1 (common-field transfer)

Let `I,J` be finitely generated ideals of `R_K`, and let `L/K` be any field
extension.  For every `N`,

\[
 \dim_L\frac{L[[t]]}{(I+J)L[[t]]+m^{N+1}}
 =
 \dim_K\frac{R_K}{I+J+m^{N+1}}.                            \tag{2.1}
\]

Consequently the following are equivalent:

1. the dimensions in (2.1) are unbounded as `N` grows;
2. `dim R_K/(I+J)>=1`;
3. after extension to `K_v`, the ideal `(I+J)R_v` has a nonconstant formal
   arc over an algebraic extension of `K_v`;
4. after extension by (1.2), `(I+J)R_infty` has a nonconstant complex formal
   arc.

### Proof

The quotient on the right of (2.1) is finite-dimensional over `K`.  Tensoring
its finite presentation with the flat field extension `L/K` gives exactly
the quotient on the left, so dimensions are equal.  The Hilbert--Samuel
function of a zero-dimensional quotient is eventually constant, while that
of a positive-dimensional quotient is unbounded.  This proves the
equivalence of 1 and 2.  Dimension is preserved by faithfully flat field
extension, and the complete-local arc criterion of Note 527 proves the
equivalence with 3 and 4.  \(\square\)

This theorem is stronger than a comparison of determinants: it compares the
whole fixed horizontal ideal at every jet order.

The finite-flat arithmetic criterion of Note 530 is a sufficient way to
produce this situation: its generic fibre gives `I,J` over a common function
field and constancy of rank compares the integral fibres as well.  Theorem
2.1 is weaker in a useful sense.  It discards the vertical fibre entirely and
asks only that the horizontally saturated generic-fibre ideal descend to
`K`.  It therefore does not claim that a `p`-primary Smith length survives;
the next sections explain why that length normally disappears before
Theorem 2.1 can be applied.

## 3. Application to a minimal circuit

The logarithmic Jacobian calculation of Note 430 is algebraic over `K`.
Its rank is `d`, hence the linear terms of the `F_i` in (1.4) span
`m/m^2`.  Nakayama gives

\[
 I_K=m.                                                     \tag{3.1}
\]

It follows for every ideal `J` and every `N>=0` that

\[
 \dim_K R_K/(I_K+J+m^{N+1})=1.                             \tag{3.2}
\]

Therefore a construction of one `J subset R_K` whose `K_v` realization has
unbounded intersection Hilbert function would immediately contradict the
existence of the minimal counterexample.  In fact Note 531 gives the sharper
finite-level statement: after a strict horizontal comparison into the actual
circuit truncation, cross-colength at least two already contradicts (3.1).
The unbounded criterion below is sufficient but deliberately stronger; it is
the version relevant when the comparison is first obtained only on a common
generic fibre or when one treats a nonsimple circuit.  No second use of
Ax--Schanuel is needed in the minimal simple case.

This gives a concise sufficient theorem for Schanuel.

### Corollary 3.1 (horizontal theta criterion)

Schanuel's conjecture follows if, for every hypothetical minimal circuit,
there exist a place `v`, an ideal `J subset R_K`, and a Katz/theta perfect
complex `C_v` such that:

1. after inverting the uniformizer, the relevant Fitting ideal of `C_v`
   equals `J R_v`;
2. the residual comparison identifies its framed coefficient ideal with
   `I_K R_v`; and
3. the dimensions
   \[
   \dim_{K_v}R_v/(J R_v+I_KR_v+m^{N+1})
   \]
   are unbounded.

Indeed Theorem 2.1 transfers clause 3 to the selected complex embedding,
contradicting (3.2).

If the comparison is strict already at one finite order, replace clause 3 by
the single inequality

\[
 \dim_{K_v}R_{v,N}/(J_v+I_{K,v})\ge2.                     \tag{3.3}
\]

Equation (2.1) transfers (3.3) exactly, while (3.2) says its dimension is
one.  This common-field form of Note 531 is the weakest endpoint for the
minimal circuit.

## 4. Why Smith length is not clause 3

Let `O_v` be a DVR with uniformizer `pi` and let
`A=O_v[[t]]`.  The modules

\[
 A/(\pi^N,t),\qquad A/(\pi^Nt)                            \tag{4.1}
\]

have arbitrarily large vertical lengths or elementary divisors.  After
tensoring with `K_v`, however, the first module is zero and the second is
`K_v[[t]]/(t)`, independent of `N`.  Thus neither family gives an unbounded
horizontal Hilbert function.

For an integral Fitting ideal `Q subset A`, the only candidate horizontal
ideal is

\[
 Q^{hor}=(Q:\pi^\infty),
 \qquad Q_{K_v}=Q^{hor}A[1/\pi].                           \tag{4.2}
\]

The raw `p^2` and `p^3` blocks in the current packet measure the discarded
vertical factor in examples of the form (4.1).  To satisfy Corollary 3.1 one
must prove growth after (4.2) and after imposing the same residual ideal.
The Mahler determinant certificate of Note 524 controls a horizontal weight
zero, but it has not identified that weight parameter with a coordinate of
`R_K`, nor constructed `J` over `K`.

## 5. What the required comparison morphism must contain

The common-field formulation separates four checks which were previously
bundled under “comparison”.  A valid morphism must provide:

1. **descent:** a perfect complex or coherent module over `R_K`, not merely
   over one `O_v`;
2. **horizontal saturation:** compatibility of its Fitting ideals with
   (4.2), retaining a nonzero generic-fibre ideal;
3. **coefficient identification:** the framed residual is exactly (1.4),
   not an independent formal variable or a scalar having the same value at
   one point;
4. **adic compatibility:** one fixed ideal `J` supplies all truncations,
   rather than unrelated ideals `J_N` chosen at successive precisions.

Derived GAGA, syntomic--de Rham comparison, or base change of Fitting ideals
can verify parts of this list only after the common `R_K` object has been
constructed.  They cannot manufacture its descent or the coefficient
identification.  Note 530 gives exact vertical counterexamples and the
stronger finite-flat conservation theorem.

## 6. Consequence for the current program

The Ax--Schanuel end of the route is now exact.  It is not necessary to
transfer an integral `p`-adic length directly to `C`.  The sufficient and
testable target is instead:

\[
 \boxed{\text{construct one horizontally saturated Katz/circuit ideal }
 J\subset K[[t]]\text{ whose strict cross-colength is at least two}.}
\]

For nonsimple circuits the corresponding target is the compatible unbounded
jet system of Theorem 2.1.  The present theta calculations supply a primitive
vertical extension and a candidate cofactor direction, but not the
common-field ideal or the strict cross-length.  In particular, a positive
valuation of a determinant, a `p^3` Smith block, or a Hensel lift is not
evidence for Corollary 3.1 until it survives (4.2), is identified with the
generic circuit coordinates, and is measured after imposing `I_K`.
