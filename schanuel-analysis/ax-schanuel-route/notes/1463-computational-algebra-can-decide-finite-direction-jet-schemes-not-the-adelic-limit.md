# Computational algebra can decide finite direction-jet schemes, not the adelic limit

## 1. The most useful current interface

For a fixed algebraic variety

\[
                  V=Z(F_1,\ldots,F_m)\subset G
\]

and a point `p in V`, introduce a projective exponential direction
`[b] in P(mathfrak d)`.  Let `D_b` be the corresponding invariant
derivation and define the finite direction-contact scheme

\[
 Z_T(p)=\{[b]: (D_b^jF_i)(p)=0,
             \ 1\leq i\leq m,\ 1\leq j\leq T\}.       \tag{1.1}
\]

For fixed `T`, this is a projective algebraic scheme.  Its homogeneous
ideal is explicit, so Gröbner bases, saturation by the irrelevant ideal,
and elimination can decide whether `Z_T(p)` is empty in exact finite
examples.  Working over the coordinate ring of `V` instead of at a chosen
point gives a relative scheme `Z_T -> V`; elimination detects the locus of
points admitting a direction of contact order at least `T`.

This is the exact computational test needed by the Noetherian direction
bridge of Note 1461.  It is stronger than checking that a conormal or
interpolation determinant is nonzero: (1.1) asks for simultaneous
**vanishing** of all directional jets.

## 2. Saturation is essential

The affine equations in the direction coordinates always admit `b=0`.
Consequently one must compute

\[
 J_T^{\rm proj}=
 \bigl((D_b^jF_i)(p)\bigr): (b_1,\ldots,b_n)^\infty.   \tag{2.1}
\]

Without this saturation, a computer algebra system will report a spurious
solution even when the projective direction scheme is empty.  Further
saturation by the Jacobian/full-normal-rank ideals removes singular and
rank-drop components that do not belong to the smooth minimal locus.

For symbolic `p`, the safe order is:

1. form the incidence ideal `I(V)+J_T`;
2. saturate by the irrelevant direction ideal and the chosen smooth/rank
   open condition;
3. eliminate the direction variables to find the contact locus in `V`;
4. use primary decomposition to distinguish genuine components from
   embedded multiplicity.

## 3. Exact toy boundary: line versus parabola

For `F=y-mx`, a constant direction `b=(u,v)` satisfies

\[
 D_bF=v-mu,
 \qquad D_b^jF=0\quad(j\geq2).                         \tag{3.1}
\]

Thus every `Z_T` is the same nonempty point `[1:m]`, and it integrates to
the line ruling.

For the parabola `F=y-x^2`, at `(x,x^2)` one has

\[
 D_bF=v-2xu,qquad D_b^2F=-2u^2,qquad D_b^jF=0\ (j\geq3). \tag{3.2}
\]

The first direction scheme is the tangent point `[1:2x]`, but the second
is empty: `u^2=0` forces `u=0`, then the first equation forces `v=0`, which
is excluded projectively.  This small calculation shows why a first-order
conormal kernel, even perfectly nonzero, is not an exponential germ.

## 4. Other exact uses in the present route

Computational algebra is also effective for:

- maximal-minor/Fitting ideals of the conormal-to-distribution map;
- Rees algebras and affine charts of the Nash blow-up;
- polar multiplicities, Jacobian ideals, and saturation of cofactor packets;
- Smith normal form and determinantal divisors over `Z` for the finite-place
  denominator ledger;
- modular Gröbner/determinant calculations followed by rational
  reconstruction, provided the reconstructed identity is certified; and
- Hilbert functions of jet/contact schemes, which can suggest the correct
  all-order theorem.

These operations can certify each finite algebraic statement.  They are
especially valuable for finding a missing component, a false rank claim,
or a hidden denominator before attempting an asymptotic proof.

## 5. What computation cannot supply by itself

Three boundaries remain mathematical, not computational.

1. Nonemptiness of `Z_T` for `T<=T_0` does not prove nonemptiness for every
   `T`; one needs a uniform symbolic theorem, monotonic stabilization with
   a proved bound, or an all-order structural identity.
2. A nonzero determinant modulo many primes does not prove the required
   global valuation surplus unless one derives a uniform prime-by-prime
   formula.
3. Gröbner, Nash, or Smith data at a transcendental generic point does not
   attach an adelic height to its value.  The product-formula bridge of
   Notes 1455, 1458, and 1460 remains external.

Thus the best immediate computational target is not “search for Schanuel
up to high order.”  It is to compute the relative ideals `J_T^proj` for the
actual minimal-locus models and identify a stable symbolic pattern that
proves `Z_T` nonempty for all `T`, or proves that the theta/Hasse packet
never implied such nonemptiness.

`tools/check-direction-contact-groebner.py` gives exact affine-chart
Gröbner certificates for (3.1)--(3.2).
