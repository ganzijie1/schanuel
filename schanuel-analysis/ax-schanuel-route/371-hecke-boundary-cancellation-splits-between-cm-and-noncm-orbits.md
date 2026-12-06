# Hecke boundary cancellation splits between CM and non-CM orbits

## The relative path

Let

\[
a=-1,qquad b=-\frac12
\]

on $X(2)$, and let $\gamma$ be the target path from $a$ to $b$.  Its
boundary is

\[
\partial\gamma=[b]-[a].
\]

By Note 370, $a$ parametrizes a CM elliptic curve and $b$ a non-CM
elliptic curve.

For a Hecke correspondence $T_n$, functoriality of the boundary map gives

\[
\partial(T_n\gamma)=T_n[b]-T_n[a].
\]

## The invariant support decomposition

Isogeny preserves the rational endomorphism algebra of an elliptic curve.
Hence every point in the Hecke orbit of $a$ is CM, and every point in the
Hecke orbit of $b$ is non-CM.  These two support sets are disjoint and
Hecke-invariant.

For any finite Hecke combination

\[
C=\sum_n c_nT_n\gamma,
\]

the condition $\partial C=0$ therefore splits into two independent
conditions:

\[
\sum_n c_nT_n[a]=0,
\qquad
\sum_n c_nT_n[b]=0.
\]

No CM endpoint term can cancel a non-CM endpoint term.  Thus a closed
multi-edge cycle built from Hecke images of the target path requires an
annihilating relation at each endpoint separately; the desired boundary
does not close by joining the two Hecke orbits.

## What happens to the scalar logarithmic letters

The target one-forms are

\[
\alpha=d\log\lambda,
\qquad
\beta=d\log(1-\lambda).
\]

Their integrals along $\gamma$ give the two exact logarithmic combinations
used in Note 348.  On an absolute closed cycle avoiding their divisors,
their periods lie in $2\pi i\mathbb Z$.  Consequently, once a Hecke
combination is closed by endpointwise relations, its depth-one scalar
periods retain only Tate winding data.

At depth two, ordered iterated integrals can remain nontrivial.  However
their symmetric shuffle component is determined by the products of the
depth-one periods.  On the closed Hecke cycle this component is again pure
Tate.  The non-Tate part is the antisymmetric/commutator component, while
the target $(\log2)(\log3)$ is symmetric.  This is the relative-homology
version of Notes 328 and 347.

## The only endpoint-preserving isogeny operation

Multiplication by $n$ on the universal elliptic curve is an isogeny over
the identity map of the modular base.  It therefore fixes both endpoints,
unlike a nontrivial Hecke correspondence.  But it acts only in the
elliptic fibre and leaves the scalar base letters $\alpha,\beta$ unchanged.
Tensoring the target path with its action merely adds a separate
symmetric-power eigenvalue unless an extension class genuinely mixes the
base Kummer system with the elliptic Gauss--Manin system.

This identifies the final elliptic-polylogarithm test: determine whether
the polylog extension supplies such a mixing map at the exact path, rather
than merely adjoining an endpoint-preserving fibre representation.

**THEOREM.**  Boundary cancellation for finite Hecke combinations of the
exact target path decomposes into independent CM and non-CM endpoint
relations.  It cannot directly close the path by cancellation between its
two endpoint orbits.

**BARRIER.**  Closing the chain endpointwise converts the symmetric
depth-one shuffle component into pure Tate winding.  The remaining
nontrivial closed-cycle information has the wrong antisymmetric symmetry
for the logarithm product.

**REFINED TARGET.**  The only still-live elliptic mechanism is a non-split
extension coupling the scalar Kummer letters to the elliptic Gauss--Manin
system over the identity base, with multiplication-by-$n$ acting
non-diagonally on that extension.  A direct sum or tensor spectator cannot
work.
