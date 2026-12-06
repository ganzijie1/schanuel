# Absolute Cauchy--Binet removes signed noncancellation from the upper bound

## 1. The infinite signed moment determinant

Let

\[
 a_j=\sum_{\nu\ge1}c_\nu\alpha_\nu^{K+6j},
 \qquad j\ge0,                                        \tag{1.1}
\]

where the series are absolutely convergent, the labels are ordered so that
\(|\alpha_1|\ge|\alpha_2|\ge\cdots\), and repeated sixth powers are allowed.
For a finite truncation, ordinary Cauchy--Binet gives

\[
 \det(a_{i+j})_{0\le i,j<n}
 =\sum_{|I|=n}
   \left(\prod_{\nu\in I}c_\nu\alpha_\nu^K\right)
   \prod_{\mu<\nu\atop \mu,\nu\in I}
   (\alpha_\nu^6-\alpha_\mu^6)^2.                    \tag{1.2}
\]

The square in (1.2) is an algebraic square, not an absolute-value square.
Consequently (1.2) is valid for complex and signed spectra.  If
\(\sum |c_\nu\alpha_\nu^K|<\infty\) and the sixth powers are bounded, the
right side is absolutely convergent.  Passing from finite truncations to the
limit proves (1.2) for the infinite spectrum.  Equal sixth powers cause no
difficulty: their individual terms have zero Vandermonde, and they may also
be combined before applying the formula.

## 2. Crossing spectral multiplicity

Suppose the outer spectral circle contains exactly \(r\) *distinct effective
nodes* \(\alpha_\nu^6\), and the next circle has strictly smaller radius.
Every nonzero determinant of order \(r+1\) in (1.2) must select a node from
the next circle.  A moving start \(K\) therefore inserts an exponential
penalty equal to the corresponding radius ratio to the power \(K\).

This is the precise determinant meaning of a multilevel lift crossing a
multiplicity.  Repeating the same scalar node does not create multiplicity:
the repeated labels combine to one moment atom and contribute rank one.
Genuine confluent multiplicity would require derivative moments of the form
\(j^s\lambda^j\).  Thus the theta construction must supply distinct effective
spectral nodes, or an actual confluent/Jordan packet, rather than merely
repeat one theta value.

## 3. Checkerboard node counting

For the Euler-restored, Bernoulli-normalized odd Eisenstein sequence of Notes
403--427, the Moebius and checkerboard expansions give labels of the form

\[
 \alpha=\frac{C}{q(am+2\pi i\ell)},\qquad
 \alpha=\frac{C}{q(am+\pi i(2\ell+1))},               \tag{3.1}
\]

with bounded signed coefficients, \(q,m\ge1\), \(m\) odd, and
\(\ell\in\mathbb Z\).  The harmless nonzero constant \(C\) includes the
theta-period and Euler-restoration scale.  Lattice-point counting gives

\[
 \#\{\nu:|\alpha_\nu|\ge t\}
 \ll \sum_{q\ll t^{-1}}
       \left(1+\frac{t^{-2}}{q^2}\right)
 \ll t^{-2}.                                          \tag{3.2}
\]

After decreasing rearrangement,

\[
 |\alpha_j|\le C_0j^{-1/2}.                            \tag{3.3}
\]

This strict counting estimate is enough for the determinant upper bound; no
selection of a signed leading minor is needed.

## 4. An unconditional shifted upper bound

### THEOREM 4.1

Let \(|c_\nu|\le C_1\), assume (3.3), and put

\[
 H_{n,K}=\det(a_{i+j})_{0\le i,j<n}.
\]

If \(K=\kappa n+O(1)\) with \(\kappa>0\), then

\[
 \boxed{
 \log|H_{n,K}|
 \le-\left(3+\frac\kappa2\right)n^2\log n+O(n^2).}   \tag{4.1}
\]

The constant in \(O(n^2)\) is uniform when \(K-\kappa n\) is bounded.

### Proof

For a subset \(I=\{j_1<\cdots<j_n\}\), (3.3) and
\(|x-y|\le2\max(|x|,|y|)\) give

\[
 \left|\prod_{a<b}
 (\alpha_{j_b}^6-\alpha_{j_a}^6)^2\right|
 \le \exp(O(n^2))
      \prod_{a=1}^n j_a^{-6(n-a)}.                    \tag{4.2}
\]

The moving weight contributes

\[
 \prod_{a=1}^n|\alpha_{j_a}|^K
 \le\exp(O(nK))\prod_{a=1}^n j_a^{-K/2}.              \tag{4.3}
\]

Set \(p_a=K/2+6(n-a)\).  Taking absolute values in (1.2), enlarging the
ordered subset sum to independent tails, and using

\[
 \sum_{j\ge a}j^{-p_a}
 \le a^{-p_a}\left(1+\frac{a}{p_a-1}\right)           \tag{4.4}
\]

gives

\[
 \log|H_{n,K}|
 \le-\frac K2\log(n!)
     -6\sum_{a=1}^n(n-a)\log a+O(n^2).                \tag{4.5}
\]

Finally,

\[
 \log(n!)=n\log n+O(n),\qquad
 \sum_{a=1}^n(n-a)\log a
 =\frac12n^2\log n+O(n^2),                            \tag{4.6}
\]

which proves (4.1).  Geometric row-column factors and any fixed finite
splitting of the Euler-restored spectrum change only the \(O(n^2)\) term.
\(\square\)

## 5. What signed cancellation is still needed for

Theorem 4.1 is one-sided.  Cancellation between signed spectral minors can
only improve its upper bound.  Therefore the signed noncancellation target in
Notes 403, 424, and 429 was stronger than the interpolation argument needs.
Noncancellation remains relevant only for:

1. proving \(H_{n,K}\ne0\), so that a product formula can be applied; or
2. proving a reverse bound or an equality asymptotic.

For interpolation, the correct spectral target is merely nonvanishing.  It
may be proved algebraically: if the determinant is a nonzero polynomial in a
moving circuit coordinate \(t\), then the transcendence of \(t(p)\) from
Note 434 prevents its vanishing at the generic selected point, and finite
algebraic specializations can avoid its zero divisor.  This observation does
not by itself prove that the particular Euler-restored, primitive Hankel
determinant is a nonzero polynomial; that is a separate algebraic lemma.

There are also two distinct arithmetic qualifications.  First, the generic
value at \(t(p)\) is normally transcendental and is not itself an element to
which a number-field product formula applies.  Second, proving that the
determinant is a nonzero polynomial does not prove nonvanishing at the fixed
algebraic point \(t=-1/2\).  The special logarithm-product route therefore
still needs exact target nonvanishing, while the universal circuit route
needs an arithmetic-specialization descent that preserves both nonvanishing
and selected-sheet smallness.

## 6. Combined multilevel-theta/interpolation ledger

The two mechanisms now have cleanly separated roles on the special
\(\lambda=-1/2\) determinant line.  The precise candidate is

\[
 \mathscr H_{n,K}(\lambda)=
 \det\left(
 \frac{(2^{k_{i+j}}-1)\widetilde G_{k_{i+j}}(\lambda)}
 {N_{k_{i+j}}}
 \right)_{0\le i,j<n},
 \qquad k_r=K+6r,                                     \tag{6.1}
\]

and \(H_{n,K}=\mathscr H_{n,K}(-1/2)\).  Its provisional leading ledger is

\[
 \begin{array}{c|c}
 \text{archimedean interpolation side}
   &-(3+\kappa/2)n^2\log n+O(n^2)\\
 \text{raw first Kummer row-column layer}
   &4n^2\log n+O(n^2).
 \end{array}                                           \tag{6.2}
\]

The first line is now unconditional as an upper bound.  The second line is
proved for the restored q-expansion family but is still a target for the
same primitive, source-saturated evaluated determinant.  In particular,
coefficient four is presently a **pre-saturation coefficient**, not a proved
adelic net gain.  Division by \(N_{k_r}\) is an antidiagonal rescaling; its
p-adic exponent need not be affine in \(r\), so it cannot be extracted as row
and column factors.  A prime concentrated on the central antidiagonal can be
amplified \(n\) times by the reverse permutation.  Ferrero--Washington
\(\mu=0\) does not bound this isolated loss.

A valid product-formula contradiction still requires all three statements on
one object:

1. the primitive restored determinant is nonzero;
2. integral Hasse evaluation and source saturation transfer the coefficient
   four without an uncounted denominator volume; and
3. every remaining finite and conjugate place is included in the height
   ledger.

More explicitly, if \(B_n\) is the contraction at the selected complex
embedding, \(A_n\) the retained finite-place divisibility, \(U_n\) the sum of
the other archimedean bounds, and \(D_n\) the denominator and bad-place cost,
the product formula needs

\[
 B_n+A_n>U_n+D_n.                                     \tag{6.3}
\]

Neither generic nonvanishing nor the two displayed leading coefficients
controls \(U_n+D_n\) automatically.

For the moving window forced by finite-depth transfer, \(K\ge2n-1\), one may
take \(\kappa=2+o(1)\), so (4.1) has coefficient four.  This equality is not
a loss: the archimedean term and positive finite-place divisibility point in
the same product-formula contradiction.  What must not be omitted is the
opposite contribution from primitive Bernoulli denominators and other
embeddings.

Finally, (3.1)--(4.1) use the fixed numerical theta point.  By Note 434 that
point cannot be algebraically transported to an arbitrary defect-one circuit
cofactor.  Thus the result materially advances the proposed proof of the
special logarithm product, but a Schanuel proof still needs a variable-
cofactor spectral estimate or an intrinsic cofactor Gauss--Manin carrier.
