# Note 2191. Kummer-root splitting cannot improve the global Cayley radius

## 1. Exact Kummer norm identities

Let (b\ne0) be algebraic, let (u^M=b), and let
(zeta) run through the (M)-th roots of unity.  The conjugates of (u)
over a field containing (b) and the roots of unity are (u\zeta).  From

\[
 T^M-b=\prod_{\zeta^M=1}(T-u\zeta)                   \tag{1.1}
\]

we obtain

\[
 \boxed{
 \prod_{\zeta^M=1}(u\zeta-1)=(-1)^M(1-b),}           \tag{1.2}
\]

and

\[
 \boxed{
 \prod_{\zeta^M=1}(u\zeta+1)=1-(-1)^Mb.}            \tag{1.3}
\]

Consequently the Cayley ratios

\[
 x_\zeta={u\zeta-1\over u\zeta+1}                   \tag{1.4}
\]

satisfy

\[
 \boxed{
 \prod_{\zeta^M=1}x_\zeta
 ={(-1)^M(1-b)\over1-(-1)^Mb}.}                      \tag{1.5}
\]

For odd (M), the denominator is (1+b), so the product is, up to sign,
the original Cayley ratio ((b-1)/(b+1)).  There is no (M)-dependent
improvement in the global norm.

## 2. Why the selected small radius is compensated

At a chosen positive-real embedding, (u=b^{1/M}\to1), and therefore

\[
 {u-1\over u+1}\sim{\log b\over2M}.                  \tag{2.1}
\]

This selected Cayley radius becomes small.  But (1.2) says that the product
of all conjugate numerators (u\zeta-1) remains (1-b), independent of
(M).  Hence the remaining conjugate embeddings compensate exactly.

For a tail of order (N), raising (1.5) to the power (2N) shows that the
apparent selected gain (M^{-2N}) is paid back in the field norm.  The same
conclusion follows place by place after denominator ideals are included.

Thus Kummer splitting is useful for separating phases or arranging local
analytic signs, but it cannot improve an all-place product-formula exponent.

## 3. Consequence for the determinant route

The small-radius criterion formerly proposed in Note 2190 was a selected-
embedding inequality.  Equations (1.2)--(1.5) prove that it cannot close
the arithmetic determinant after norms over the Kummer field.

The remaining legitimate strictness sources are therefore:

1. collective determinant content, such as a Cauchy/beta cokernel divisor;
2. a kernel whose selected analytic efficiency remains positive after its
   complete endpoint-prime and conjugate ledger, as in Notes 2166--2168;
3. an exceptional-intersection propagation theorem that avoids introducing
   a growing algebraic denominator packet.

This theorem also explains why passing to arbitrarily fine algebraic
subdivisions of a logarithm does not by itself improve transcendence
estimates: local radius is not an adelic invariant, whereas the Cayley norm
in (1.5) is.

Run

    python tools/check-note2191-kummer-cayley-norm.py

