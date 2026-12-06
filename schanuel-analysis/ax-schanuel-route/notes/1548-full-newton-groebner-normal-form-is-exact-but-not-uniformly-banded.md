# Note 1548. The full Newton--Groebner normal form is exact but not uniformly banded

The raw mod-\(p\) initial map of Notes 1541 and 1545 does not close on the
high Ferrers window.  This note records the exact replacement: compute the
whole horizontal difference first, reduce by the monic triangular Newton
relations, and only then project to the high window.  The construction is
over \(\mathbf Q\), but all denominators introduced by the Newton transport
are \(D\)-smooth.

## 1. Triangular Newton presentation

Put the fibres in central order \(s_0,s_1,\ldots,s_D\), and let

\[
 N_v(S)=\prod_{u<v}(S-s_u),\qquad
 Q_s(K)=\prod_{k=0}^{s}(K-k)^{D-s+1}.
\]

The interpolation ideal has triangular relations

\[
 G_v=\sum_{w\ge v}c_{v,w}(K)N_w(S),
 \qquad c_{v,v}=Q_{s_v},
\]

with \(\deg_Kc_{v,w}<\deg Q_{s_w}\) for \(w>v\).  Successive monic division
therefore gives a canonical normal form without constructing the dense
inverse evaluation matrix.

For a source monomial \(K^qS^v\), the exact transported column is obtained by

1. replacing \(K^q\) by \(\Delta_K^rK^q\);
2. expanding \(S^v\) in the target Newton basis at the shifted nodes
   \(s_0+r,\ldots,s_{D-r}+r\);
3. reducing the resulting layers successively by \(G_0,ldots,G_{D-r}\);
4. retaining the target cells in the chosen high Ferrers window.

This is precisely

\[
 T_{D,r}=E_{D-r}^{-1}d_K^rE_D,
\]

but computed by triangular polynomial arithmetic rather than a dense inverse.

## 2. Integral and arithmetic content

The only divisions in the vertical Newton conversion are by products of
differences among integers in \([0,D]\).  Consequently every prime in a
column denominator is at most \(D\).  After a separate primitive scaling of
each column, the high-window matrix is integral over
\(A_D=\mathbf Z[1/D!]\).  Thus the full normal form retains exactly the
arithmetic structure needed for Smith forms, Fitting ideals, and Bezout or
subresultant certificates at primes \(p>D\).

The checker compares this triangular construction with the literal dense
evaluation/interpolation transport in all default cases through \(D=5\), and
also audits the denominator support and high-window ranks through \(D=10\).

## 3. What the profiles rule out

Changing from ordinary powers to the central Newton basis decreases the
number of nonzero entries, but it does not produce a matrix of uniformly
bounded column support.  For example, at \((D,r)=(5,1)\), the target high
window has size 20 and a Newton column can already meet all 20 rows.  Hence
there is no fixed-bandwidth recurrence visible at this level.

This does not make computational algebra ineffective.  It changes the
all-degree target from a scalar or constant-band recurrence to one of the
following genuinely block objects:

\[
 \text{a parameterized Popov basis, a block subresultant identity, or a
 uniform Bezout certificate for the maximal Fitting ideal.}
\]

No such all-\(D\) certificate is proved here.  The result is an exact and
arithmetically faithful matrix model on which such a certificate can be
formulated; fixed-degree ranks remain evidence rather than the missing
uniform theorem.

`tools/check-full-newton-difference-normal-form.py` implements the triangular
normal form, dense comparison, denominator audit, and ordinary/Newton support
profiles.
