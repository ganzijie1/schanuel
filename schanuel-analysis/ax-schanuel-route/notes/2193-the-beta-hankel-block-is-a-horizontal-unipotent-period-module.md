# Note 2193. The beta--Hankel block is a horizontal unipotent period module

## 1. Parametric lift

The isolated value \(\log2\) in Note 2192 is unsuitable for a direct
conditional-rationality proof for \(e+\pi\), but it has a canonical
one-parameter lift.  Put

\[
 I_n(z)=\int_0^1\frac{t^n(1-t)^n}{(1+zt)^{n+1}}\,dt,
 \qquad x=1+\frac2z.
\]

Then

\[
 \boxed{I_n(z)=2z^{-n-1}Q_n(x)},\qquad
 \boxed{A_n(z)=z^{-n-1}P_n(x)},                         \tag{1.1}
\]

and

\[
 I_n(z)=A_n(z)L+B_n(z),qquad
 L=\log(1+z),\quad B_n(z)\in\mathbf Q(z).              \tag{1.2}
\]

At \(z=1\), these specialize to Note 2192's \(I_n\) and \(A_n\).

## 2. Exact recurrence and Wronskian

Both channels satisfy

\[
 (n+1)z^2u_{n+1}=(2n+1)(z+2)u_n-nu_{n-1},              \tag{2.1}
\]

starting from

\[
 A_0=z^{-1},\quad A_1=(z+2)z^{-3},
\]

\[
 I_0=Lz^{-1},\quad I_1=(z+2)Lz^{-3}-2z^{-2}.
\]

The full parametric Wronskian is

\[
 \boxed{
 A_nI_{n-1}-A_{n-1}I_n=\frac{2}{n z^{2n+1}}.}          \tag{2.2}
\]

Thus period elimination is an identity over \(\mathbf Q(z)\), not an
accident at \(z=1\).

## 3. Horizontal closure

The rank-two unipotent period vector \((1,L)\) obeys

\[
 \frac d{dz}\binom{1}{L}
 =\begin{pmatrix}0&0\\(1+z)^{-1}&0\end{pmatrix}
 \binom{1}{L}.                                           \tag{3.1}
\]

More generally

\[
 \mathcal U_m=\operatorname{span}_{\mathbf Q(z)}
 \{1,L,\ldots,L^m\}
\]

is horizontal, since

\[
 \frac d{dz}L^k=\frac{k}{1+z}L^{k-1}.                  \tag{3.2}
\]

For the actual product-moment block of Note 2168, every entry
\(I_n(z)^\ell\) lies in \(\mathcal U_\ell\).  Hence its order-\(m\)
Hankel determinant lies in \(\mathcal U_{\ell m}\), and its derivative
remains in the same module.  Thus the already-cleared strict margin
\(\ell(2\log(1+\sqrt2)-3/2)m^2\) of Note 2168 can be inserted into the
horizontal-kernel framework of Note 2180 without treating \(\log2\) as
an unexplained scalar.  The auxiliary \(A_nI_n\) primitive scan of Note
2192 is not the source of this strict margin.

## 4. What this changes

For a direct proof assuming only \(e+\pi\in\mathbf Q\), the extra period
is still fatal unless it is eliminated.  For an exceptional-intersection
argument, however, \(L\) is an ordinary logarithmic period coordinate.
The determinant relation can be propagated inside the finite unipotent
connection (3.1)--(3.2).  The previous objection "the Hankel block is not
horizontal" is therefore removed.

This does **not** yet close the argument.  Three compatibility statements
remain:

1. the beta--Hankel rows must be realized in the image lattice of the
   fixed-relation theta kernel with image index \(\exp(o(m^2))\);
2. the Cayley quadratic derivative rows of Note 2190 and the connection
   (3.2) must share one labelled column completion;
3. after propagation, the resulting horizontal relation must be shown
   proper and non-tautological in the relevant period torsor.

The first item is the arithmetic divisor quotient of Note 2187; the
second is now a finite block-matrix identity rather than a missing
analytic construction.

## 5. Verification

Run

```text
python tools/check-note2193-parametric-legendre-module.py
```

It verifies (1.1)--(2.2) exactly through order ten, the logarithmic
coefficient identity, and horizontal closure for representative
\(I_n^\ell\) Hankel determinants.  No numerical approximation is used.
