# The Cartier bottleneck is one cross-symbol pairing

## Status

`THEOREM` over a discrete valuation ring.  `REDUCTION` of the truncated
Cartier-balanced block to one intrinsic pairing.  No positivity or size
estimate for that pairing is asserted.

## 1. The bordered-matrix lemma

Let \(A\in M_{m-1,m}(\mathcal O)\), where \(\mathcal O\) is a DVR with
uniformizer \(\pi\).  Assume that \(A\bmod\pi\) has rank \(m-1\).  Its
right kernel is a line; choose a primitive lift \(v\in\mathcal O^m\) of
a nonzero kernel vector.  For a row \(b\in\mathcal O^{1\times m}\), put

\[
 M_b=\begin{pmatrix}A\\ b\end{pmatrix}.
\]

`THEOREM.` There is a unit \(u\in\mathcal O^\times\), depending only on
the primitive orientation of the maximal minors of \(A\), such that

\[
 \det M_b\equiv u\,b(v)\pmod\pi.
\]

Indeed, the signed vector of maximal minors of \(A\) spans its right
kernel.  At least one minor is a unit by the rank hypothesis, so this
cofactor vector is primitive and differs from \(v\) by a unit.  Laplace
expansion along the last row proves the formula.

Consequently

\[
 \pi\mid\det M_b
 \quad\Longleftrightarrow\quad
 b(v)\equiv0\pmod\pi.
\]

After elementary source and target transformations one may put
\(A=(I_{m-1}\;a)\).  With the exact lift
\(v=(-a,1)^T\), the stronger identity is

\[
 \det M_b=\pm b(v).
\]

Thus every higher valuation of the completed determinant is exactly the
valuation of the cross-symbol pairing, not a hidden contribution from
the already saturated truncated block.

## 2. Application to truncated Hasse rows

For the columns \(1,t,\ldots,t^p\), the Hasse rows of orders below \(p\)
have, modulo \(p\), a one-dimensional missing direction represented by
the Frobenius column.  The order-\(p\) Hasse row pairs with that direction
by a unit; this is precisely the Cartier cancellation of Note 443.

Replace the order-\(p\) row by a transverse row \(b_{II}\) constructed
from the second fundamental form.  The bordered-matrix lemma gives the
exact dichotomy:

\[
 b_{II}(v_F)\in\mathcal O^\times
 \quad\Longrightarrow\quad
 \text{full rank but no Smith gain},
\]

whereas

\[
 b_{II}(v_F)\in p\mathcal O
 \quad\Longrightarrow\quad
 p\mid\det M_{b_{II}}.
\]

The latter divisibility can coexist with a primitive source because the
top truncated block is already source-saturated.  It is therefore the
minimal local shape in which Frobenius torsion and the circuit carrier
can genuinely interact.

## 3. What must now be proved

For each useful prime \(p\), define the intrinsic cross-symbol

\[
 \beta_p=b_{II}(v_{F,p}).
\]

`REDUCTION.` A Cartier-balanced arithmetic amplifier requires all of:

1. \(\beta_p\ne0\) in characteristic zero, to retain complex rank;
2. \(v_p(\beta_p)>0\), preferably with a controlled aggregate lower
   bound, to obtain a finite Smith gain;
3. the source Pluecker line before applying \(b_{II}\) is primitive;
4. the normalized archimedean sum of \(\log|\beta_p|\) is smaller than
   the finite gain; and
5. the same bordered columns carry the selected-sheet multiplicity, so
   the construction does not factor as an external tensor product.

The lemma also gives a sharp no-go test: any proposed transverse
completion for which \(\beta_p\) is a unit merely replaces the omitted
Cartier pivot and cannot improve the adelic determinant.

