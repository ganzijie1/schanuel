# The second Hurwitz packet is one horizontal-domino parity away

## 1. Exact degree-two compression

Retain the notation of Note 1877 and put

\[
 a=k(D-1),\qquad
 \det K_{D,k}(x)=\sum_{m\geq0}P_{D,k,m}x^m.
\]

Write the degree-two part of the reduced three-node alternant in the
two difference variables

\[
 u=\lambda _0-\lambda _2,\qquad
 v=\lambda _1-\lambda _2
\]

as

\[
 \tau_{D,k}^{(2)}(u,v)
 =c_{20}(D,k)s_{(2)}(u,v)+c_{11}(D,k)s_{(1,1)}(u,v),                 \tag{1.1}
\]

where \(s_{(2)}=u^2+uv+v^2\) and \(s_{(1,1)}=uv\).  The equality of
the first two block sizes makes this homogeneous component symmetric
in \(u,v\), so (1.1) is an identity over the integers.  At the mixed
specialization \((\lambda _0,\lambda _1,\lambda _2)=(0,x,2x)\),

\[
 s_{(2)}(-2x,-x)=7x^2,qquad s_{(1,1)}(-2x,-x)=2x^2.
\]

Consequently

\[
 \boxed{P_{D,k,2}=7c_{20}(D,k)+2c_{11}(D,k)}.                       \tag{1.2}
\]

This is the useful reason to retain the two Schur shapes rather than
estimate the monomials separately.

There is also an exact collision formula for the horizontal
coefficient.  Let \(b_{r,j}\) denote the jet column used in Note 1877
and set

\[
 C_j(t)=\sum_{r\geq0}t^r b_{r,j}.
\]

Then

\[
 \boxed{
 c_{20}(D,k)=[t^{D+k+2}]
 \det\bigl(C_j(0)_{j<D},C_j(t)_{j<D},C'_j(t)_{j<k}\bigr).}          \tag{1.3}
\]

Indeed, collide the last two nodes.  Subtract their first \(k\)
matched columns and divide by \((\lambda _2-\lambda _1)^k\); the limit
is the derivative block in (1.3).  The two remaining collision factors
contribute \(t^{D+k}\).  On the line \(u=-t,v=0\), the degree-two Schur
part is exactly \(c_{20}t^2\), proving (1.3).  Thus (1.3) is an
all-order coefficient formula, not a numerical definition.

## 2. Jacobi's formula gives the same packet

Put

\[
 A_i=K_{D,k}(0)^{-1}K_{D,k}^{(i)}(0),\qquad i=1,2.
\]

The second derivative form of Jacobi's identity and
(\det K_{D,k}(0)=2^a) give

\[
 \boxed{
 H_{D,k,2}={2P_{D,k,2}\over2^a}
 =\operatorname {tr}(A_2)+\operatorname {tr}(A_1)^2
  -\operatorname {tr}(A_1^2)
 =\operatorname {tr}(A_2)+2\operatorname {tr}(\wedge^2A_1).}       \tag{2.1}
\]

Combining (1.2) and (2.1), second-packet integrality is exactly

\[
 2^a\mid14c_{20}+4c_{11}.                                          \tag{2.2}
\]

No separate integrality of the entries of \(A_1,A_2\) is asserted;
Note 1877 already shows why that stronger lattice statement fails.

## 3. What the degenerate Ferrers theorem supplies

The fixed-excess Cauchy--Binet expansion sorts the degree-two packet by
the two Ferrers shapes.  For a shape \(\lambda\), its shifted column set
has total displacement \(|\lambda|\).  Applying Note 1886, (3.2), to
each such minor gives the uniform shape estimate

\[
 v_2(c_\lambda)\geq a-|\lambda|.                                  \tag{3.1}
\]

This statement includes imbalanced \(k<D\): truncating the third block
only flags the allowed column sets and does not change their total
displacement.  At degree two it proves

\[
 v_2(c_{11})\geq a-2,\qquad v_2(c_{20})\geq a-2.                  \tag{3.2}
\]

The first inequality is already exactly sufficient, because the node
weight \(s_{(1,1)}(2,1)=2\), followed by the Hurwitz factor \(2!\),
supplies the two missing powers of two:

\[
 v_2(4c_{11})\geq a.                                               \tag{3.3}
\]

For the horizontal shape the odd weight \(s_{(2)}(2,1)=7\) supplies
none, and \(2!\) supplies only one.  Therefore one additional parity
statement is necessary:

\[
 \boxed{
 \textbf{HD}(D,k):\qquad v_2(c_{20}(D,k))\geq k(D-1)-1.}            \tag{3.4}
\]

Equivalently, after the universal Riordan/Ferrers factor
\(2^{a-2}\) is removed, the horizontal-domino orbit sum is even.

## 4. Conditional all-order theorem and the exact boundary

**Proposition.**  If \(\mathbf {HD}(D,k)\) holds, then
\(H_{D,k,2}\in\mathbf Z\).

Indeed, (3.4) gives \(v_2(14c_{20})\geq a\), while (3.3) gives
\(v_2(4c_{11})\geq a\); now use (2.2).

This is the smallest remaining lemma in this route.  The generic
Ferrers estimate cannot replace it: for \((D,k)=(3,1)\),

\[
 a=2,\qquad c_{20}=-2,\qquad v_2(c_{20})=a-1,
\]

so (3.4) itself can be sharp.  For \(a=0\) it is vacuous, and for
\(a=1\) it follows merely from \(c_{20}\in\mathbf Z\).  Hence the first
genuinely nonautomatic boundary is \(a\geq2\), including the flagged
and imbalanced case \((3,1)\); no extra balanced hypothesis may be
inserted.

The exact computations give

\[
\begin{array}{c|ccc}
(D,k)&(2,1)&(2,2)&(3,1)\\ \hline
c_{20}&-1&8&-2\\
c_{11}&4&-16&44
\end{array}
\]

and continue to satisfy (3.4) in the checker range.  These values are
evidence only.  A proof still has to exhibit the missing mod-two
cancellation in the horizontal orbit sum, for example by pairing the
two orders of the labeled excesses after the Riordan factorization.
That involution, or an equivalent exterior-square lattice argument, is
not supplied here.

## 5. Status

Equations (1.2), (1.3), and (2.1) are proved identities.  The vertical
shape is closed by the all-order Ferrers bound of Note 1886.  The
all-\((D,k)\) assertion \(H_{D,k,2}\in\mathbf Z\) remains **conditional**
on the single horizontal-domino parity lemma (3.4).  Thus this note is
a sharp reduction, not a proof of the second Hurwitz packet.

Run

    python tools/check-note1900-second-hurwitz-horizontal-domino.py

for exact small-order checks of the collision formula, Schur weights,
Jacobi identity, the sharp boundary, and (3.4).
