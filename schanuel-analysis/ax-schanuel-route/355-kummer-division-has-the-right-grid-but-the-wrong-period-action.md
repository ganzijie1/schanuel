# Kummer division has the right grid but the wrong period action

## The exact finite Galois grid

Let \(\ell\geq5\) be prime and put

\[
K=\mathbb Q(\zeta_\ell),
\qquad
L=K(2^{1/\ell},3^{1/\ell}).
\]

**THEOREM.**

\[
\operatorname{Gal}(L/K)
\simeq(\mathbb Z/\ell\mathbb Z)^2.
\]

### Proof

Kummer theory reduces the assertion to independence of the classes of
\(2\) and \(3\) in

\[
K^\times/(K^\times)^\ell.
\]

Suppose

\[
2^a3^b=u^\ell,
\qquad 0\leq a,b<\ell.
\]

Since \(\ell\ne2,3\), both rational primes are unramified in
\(K/\mathbb Q\).  Taking a valuation at a prime of \(K\) above \(2\) gives
\(a\equiv0\pmod\ell\); taking one above \(3\) gives
\(b\equiv0\pmod\ell\).  Thus the two Kummer classes are independent, and
the extension has degree \(\ell^2\).  QED.

Explicitly, for every \((r,s)\in(\mathbb Z/\ell)^2\) there is an
automorphism

\[
\sigma_{r,s}:
2^{1/\ell}\mapsto\zeta_\ell^r2^{1/\ell},
\qquad
3^{1/\ell}\mapsto\zeta_\ell^s3^{1/\ell}.
\]

This is exactly the finite two-dimensional grid required by Note 350 at
level \(\ell\).

## The complex logarithm sees the grid analytically

Choose the positive real roots.  Analytic continuation gives logarithmic
branches

\[
\frac{\log2+2\pi i r}{\ell},
\qquad
\frac{\log3+2\pi i s}{\ell}.
\]

Thus the Kummer Galois labels and the desired Betti period translations
have the same combinatorics.

However, an abstract field automorphism of \(\overline{\mathbb Q}\) does
not act continuously on \(\mathbb C\) and does not preserve the analytic
exponential map.  From

\[
\exp(\log2/\ell)=2^{1/\ell}
\]

one cannot apply \(\sigma_{r,s}\) to conclude that it sends the complex
number \(\log2/\ell\) to
\((\log2+2\pi i r)/\ell\).  There is no canonical absolute-Galois action on
complex period values.

Consequently the numerical relation

\[
\log2\log3=q
\]

does not automatically acquire \(\ell^2\) Galois conjugates.  Claiming
that it does is precisely a period-genericity assertion.

## The ordinary p-adic logarithm has the opposite defect

At a nonarchimedean place, the standard \(p\)-adic logarithm is compatible
with algebraic field automorphisms on its domain.  But it kills torsion:

\[
\log_p(\zeta_\ell)=0.
\]

Hence

\[
\log_p(\zeta_\ell^r2^{1/\ell})
=\log_p(2^{1/\ell}),
\]

and similarly for \(3\).  The actual finite Galois orbit becomes a single
point in ordinary \(p\)-adic logarithmic coordinates.  The place where
Galois conjugacy is canonical is exactly the place where branch translation
disappears.

## The period-ring opening

In Fontaine's period rings, the Tate period \(t_p\) is not zero and the
Galois action on Kummer comparison matrices records cyclotomic and Kummer
cocycles.  This is the correct nonarchimedean analogue of the triangular
matrix in Note 353.

It suggests a narrower target:

**CROSS-REALIZATION TARGET.**  Show that a rational polynomial relation at
the complex double-Kummer comparison point induces a relation in the
\(B_{\mathrm{dR}}\) comparison torsor which is stable under a nontrivial
finite Kummer cocycle.

If this were available, the explicit group above would supply the finite
period grid and Note 350 would finish the logarithmic case.  Existing
comparison isomorphisms transport motivic tensors; Note 353 shows that
\(xy=q\) is not known to be such a tensor.  Thus this cross-realization
target is not presently a theorem, but it is strictly more concrete than
invoking the full period conjecture without a finite level.

## Consequence

**THEOREM.**  Kummer division of \(2,3\) supplies arbitrarily large finite
Galois grids with exactly the correct labels, but neither the complex nor
the ordinary \(p\)-adic logarithm simultaneously provides Galois
equivariance and nonzero branch translations.

**BARRIER.**  Algebraic Kummer theory alone cannot propagate the complex
quadratic relation.  The missing map is between a noninvariant complex
period equation and the finite Kummer cocycle in a comparison period ring.

**TARGET.**  Investigate depth-two \(p\)-adic period conjectures for
1-motives specifically for this finite cross-realization statement, rather
than for a general algebraic-independence conclusion.
