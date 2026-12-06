# Separated Padé and Frobenius scales give a strict conditional ledger

## Status

- **THEOREM (numerical ledger):** if the fixed-defect boundary package has
  total non-Airy cost at most `A_m L log L+O_m(L)` and the filtered companion
  comparison has `o(T)` distortion, then choosing `T` larger than a fixed
  multiple of `L log L` makes the product-formula inequality strict.
- **THEOREM:** no proportional relation between defect depth and Frobenius
  depth is needed. A fixed Hasse/Ferrers order uses fixed `m`, while the
  second Airy layer grows with the independent parameter `T`.
- **REDUCTION:** after Notes 837--838, the quantitative inequality is no
  longer the obstruction. The remaining obstruction is the existence of one
  adelic filtered comparison realizing the first-layer identification with
  sublinear distortion in `T`.
- **NOT A PROOF OF SCHANUEL:** the required comparison is still unproved.

## 1. The two independent estimates

Fix the defect/Hermite depth `m`. Note 837 gives a cleared boundary package
of degree `L` with coefficient and all nonselected-place cost bounded by

\[
 \Gamma_{\rm bd}(L)\le A_m L\log L+O_m(L),         \tag{1.1}
\]

for some fixed constant `A_m`; at the selected branch its Padé remainder has
the additional negative term `-L log L+O_m(L)`.

Independently, Note 838 gives, after first-layer saturation,

\[
 \alpha_{\rm Airy}(T)=\frac23T\log q+O(1)          \tag{1.2}
\]

at the chosen finite place and

\[
 \gamma_{\rm Airy}(T)=\frac12T\log q+O(\log T)    \tag{1.3}
\]

at the archimedean places. Their difference is

\[
 \alpha_{\rm Airy}(T)-\gamma_{\rm Airy}(T)
 =\frac16T\log q+O(\log T).                       \tag{1.4}
\]

## 2. A separated-scale lemma

Assume that the common filtered comparison contributes an additional error
`epsilon(T)T`, where `epsilon(T)->0`, plus `O_m(L log L)`. Combining all
terms, the normalized product-formula upper bound has the form

\[
 \Sigma(L,T)
 \le
 -\frac16T\log q
 +A_mL\log L
 +\epsilon(T)T
 +O_m(L+\log T).                                  \tag{2.1}
\]

Choose any constant

\[
 C>\frac{6A_m}{\log q}                            \tag{2.2}
\]

and take

\[
 T=\lceil C L\log L\rceil.                        \tag{2.3}
\]

Then the coefficient of `L log L` in (2.1) is strictly negative; the
`epsilon(T)T`, `O(L)`, and `O(log T)` terms are smaller after increasing `L`.
Thus

\[
 \Sigma(L,T)<0                                    \tag{2.4}
\]

for all sufficiently large `L`, contradicting the product formula for a
nonzero global Fitting section.

The selected Padé smallness was not needed to manufacture the `T/6` slope
gap; it supplies the required complex residual contact while its entire
height can be dominated by the independent Frobenius scale.

## 3. Why fixed defect depth is sufficient

The marked lift is compared on a fixed truncated Hasse/Ferrers carrier. If
that carrier uses jets of order below `m`, the defect `B(P)=O(x^m)` is
invisible in the comparison. Increasing `T` only powers the Frobenius on the
fixed fibre; it does not increase the jet order. Hence one may first fix `m`
and then let

\[
 L\longrightarrow\infty,
 \qquad T\asymp L\log L.                          \tag{3.1}
\]

This separation is what turns the local `1/6` slope--weight difference into
a global reservoir large enough to absorb every Padé denominator and
capacity cost of order `L log L`.

## 4. Exact remaining hypothesis

The argument above is conditional on one statement:

> There is a common integral adelic bordered complex whose first Fitting
> layer is simultaneously the Katz tower layer and the first companion
> Smith ideal, whose complex quotient is the marked residual coefficient,
> and whose comparison gauges have `o(T)` Arakelov distortion.

The next note constructs the canonical ideal-theoretic middle module once
these objects live in one ring. What remains after that construction is the
realization of the marked period coefficient in that same integral adelic
ring, not another asymptotic inequality.

