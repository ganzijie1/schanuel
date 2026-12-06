# The terminal anchor residual is confined to the top amplitude face

## 1. Exact finite pattern

Order the full global source box lexicographically in
\((i,j,u,v)\), reduce the complete terminal radial row space, and then
reduce the rational anchor

\[
                         A_o(i,j,u,v)=\mathbf1_{i=j=0}.             \tag{1.1}
\]

At \(T=Q_L\), every nonzero entry of the residual lies on

\[
                         \boxed{(i,j)=(L,L).}       \tag{1.2}
\]

The exact finite reports are

\[
\begin{array}{c|c|c|c}
L&\dim\ker J_{L,Q_L}&
|\operatorname {supp}\operatorname {res}(A_o)|&
\text{amplitude faces}\\ \hline
1&9&6&\{(1,1)\}\\
2&17&16&\{(2,2)\}\\
3&23&23&\{(3,3)\}.
\end{array}                                      \tag{1.3}
\]

This persists at the sampled nonzero \(\alpha\)-specializations and at
two primes.  The checker now asserts the face confinement, not only rank
gain.

## 2. Why the top face is canonical

For one source monomial, radial differentiation has the raising form

\[
 (i,j)\longmapsto(i,j),\quad(i+1,j),\quad(i,j+1), \tag{2.1}
\]

with coefficients \(i+j,u,v\), respectively.  Thus the transpose
elimination is triangular in the product order on amplitude faces.
Every face with \(i<L\) or \(j<L\) has a successor inside the box; the
only face with neither raising successor is \((L,L)\).

The coupled Newton filtration is essential: a fixed shell alone need not
eliminate every lower face, but the old-boundary terms in subsequent
pages supply exactly the missing raising pivots.  The all-height RGL
blocks describe these boundary corrections.  Therefore (1.2) is the
natural terminal cokernel support predicted by the complete page
filtration.

This motivates the pointed global sublemma, conditional on first proving
the unpointed separated-transition page ranks:

> **TOP-FACE CONFINEMENT (TFC).**  For every \(L\), the image of the
> anchor in the terminal row cokernel belongs to the coordinate subspace
> spanned by
> \[
>               X_1^LX_2^LY_1^uY_2^v,
>               \qquad -L\le u,v\le L.           \tag{2.2}
> \]

TFC is a support theorem, not yet nonvanishing.

It is strictly weaker than saying that the whole terminal kernel is
coordinatized by the top face.  The latter strengthening already fails in
the first two widths: the non-top restricted matrix has defects \(2,1\)
at \(L=1,2\), although the particular anchor residual is still confined
to \((L,L)\).  At \(L=3,4\) the non-top restricted matrix has full column
rank, so the top-face restriction is injective on the kernel.  This
suggests an all-\(L\ge3\) strengthening with \(L=1,2\) treated separately,
but the pointed proof target still only requires the distinguished anchor
class.

## 3. Pointed symbol on the top face

After \(\alpha=\beta^2\) and the global dilation of Note 1329,

\[
                         X_1^LX_2^L=(\beta+w')^{2L}.               \tag{3.1}
\]

The terminal jets are coefficient functionals at \(w'=0\), while the
anchor is evaluation at \(w'=-\beta\).  Once lower amplitude faces have
been eliminated, replacing the last missing coefficient functional by
the anchor contributes the pointed factor

\[
                         (-\beta)^{m},\qquad1\le m\le2L.           \tag{3.2}
\]

The remaining torus-frequency factor is independent of \(\alpha\).
Consequently GPF from Note 1329 splits into two concrete statements:

1. TFC: all lower amplitude faces are killed by predecessor-compatible
   global page elimination;
2. **TOP-FACE PRIMITIVITY (TFP):** at least one terminal standard
   torus-frequency cell has a nonzero pointed coefficient after the
   \((\beta+w')^{2L}\) translation.

TFC plus TFP makes an augmented maximal minor a unit times a power of
\(\beta\), proving the all-\(\alpha\) terminal anchor.

## 4. Dimension compression

The whole source has \(C_L=4L^4+O(L^3)\) columns, but the top face (2.2)
has only

\[
                         (2L+1)^2=4L^2+O(L)       \tag{4.1}
\]

coordinates.  The terminal kernel surplus is also \(O(L^2)\).
Therefore TFC compresses the pointed part of the global problem by two
powers of \(L\): the \(L^4\)-scale elimination is unpointed, while all
anchor information lives in an \(L^2\)-scale boundary symbol.

This is also the correct place to seek the quantitative pointed height
bound.  One should estimate the top-face transfer operator itself, rather
than a generic cofactor of the full \(L^4\)-dimensional matrix.

For \(L\ge3\), the finite data support the sharper target

> **NON-TOP FULL COLUMN RANK (NTFCR).**  The terminal matrix restricted to
> all columns except \((i,j)=(L,L)\) has rank
> \[
>                 C_L-(2L+1)^2.                  \tag{4.2}
> \]

NTFCR identifies the complete terminal kernel with a subspace of the
top-face coordinate space.  In the filtered page splitting of Note 1332,
it should follow by choosing every non-top amplitude predecessor as a
pivot before the final period-four surplus.  The remaining determinant is
a relative Ferrers minor, not the full \(C_L\)-square central determinant.

## 5. Verification

Run

    python tools/check-logproduct-center-krylov-law.py
    python tools/check-global-terminal-anchor-alpha.py

The anchor residual reports now include amplitude-depth and amplitude-face
histograms.  The second command asserts that every sampled residual is
supported only on \((L,L)\).

The faster C-backed terminal check

    python -c "import importlib.util,pathlib; p=pathlib.Path('tools/check-logproduct-radial-anchor.py'); s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(m.check_top_face_case(4))"

verifies NTFCR and anchor gain at \(L=4\).
