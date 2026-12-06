# Note 2137. The saturated kernel lattice pays exactly one Pluecker height

## 1. Integral kernel lattice

Let

\[
 B\in M_{k,m}(\mathbf Z),\qquad\operatorname{rank}B=k<m,     \tag{1.1}
\]

and let

\[
 \Lambda=\ker(B:\mathbf Z^m\to\mathbf Z^k)                 \tag{1.2}
\]

be the saturated integer kernel.  Write

\[
 \Delta(B)=\gcd\{\det B_I: I\subset\{1,\ldots,m\}, |I|=k\} \tag{1.3}
\]

for the determinantal divisor.

The exact covolume formula is

\[
 \boxed{
 \operatorname{covol}(\Lambda)
 ={\sqrt{\det(BB^T)}\over\Delta(B)}.}                        \tag{1.4}
\]

## 2. Exterior-algebra proof

Let (b_1,\ldots,b_k\in\mathbf Z^m) be the rows of (B).  Their wedge

\[
 \omega=b_1\wedge\cdots\wedge b_k\in\bigwedge^k\mathbf Z^m \tag{2.1}
\]

has coordinates equal to the signed maximal minors of (B).  Therefore

\[
 \omega_0={\omega\over\Delta(B)}                             \tag{2.2}
\]

is the primitive Pluecker vector of the saturated row space.

The Hodge dual (\star\omega_0) is the primitive decomposable
((m-k))-vector spanning the orthogonal rational complement.  If
(n_1,\ldots,n_{m-k}) is any oriented basis of the saturated kernel,
then

\[
 n_1\wedge\cdots\wedge n_{m-k}=\pm\star\omega_0.             \tag{2.3}
\]

Taking Euclidean norms and using that the Hodge star is an isometry gives

\[
 \operatorname{covol}(\Lambda)
 =\|\omega_0\|
 ={\|\omega\|\over\Delta(B)}
 ={\sqrt{\det(BB^T)}\over\Delta(B)}.                        \tag{2.4}
\]

This is also the Smith-normal-form formula: (\Delta(B)) is the index of
the image lattice (B\mathbf Z^m\) in (\mathbf Z^k).

## 3. Height bound

If every entry of (B) has absolute value at most (H\ge1), Hadamard's
inequality gives

\[
 \sqrt{\det(BB^T)}\le(\sqrt m,H)^k.                         \tag{3.1}
\]

Since (\Delta(B)\ge1),

\[
 \boxed{
 \log\operatorname{covol}(\Lambda)
 \le k\log H+{k\over2}\log m.}                             \tag{3.2}
\]

The cost depends on the (k)-dimensional row Pluecker height once.  There
is no factor (m-k).  This is precisely the KLH estimate requested in
Note 2136.

## 4. Factor-preserving square completion over (\mathbf Q)

Start with a surjective rational interpolation matrix (A) having (m)
rows and more than (m) available columns.  Note 2134's prescribed
Ferrers columns are independent, so the matroid basis-extension theorem
adds raw interpolation columns to form an invertible (m\times m) minor
(A_0).  Clear its row/column denominators once, making (A_0) integral.

Let (B) be the first (k) rows of (A_0), and let
(N=(n_1,\ldots,n_{m-k})) be a saturated kernel basis.  With (C) the
prescribed (k) columns, the change-of-column matrix

\[
 T=(C,N)                                                     \tag{4.1}
\]

gives

\[
 A_0T=
 \begin{pmatrix}B_C&0\\ *&D\end{pmatrix}.                  \tag{4.2}
\]

The whole arithmetic size of (N) is controlled by (3.2), while
\(\det(A_0T)=\det(A_0)\det T\) remains an algebraic integer after the
same explicit clearing.  Thus the kernel adaptation does not introduce a
new extensive denominator layer.

## 5. Scope and next gate

For positive rational bases such as (2,3), the interpolation matrices of
arXiv:2611.30820 have rational entries before the analytic logarithmic
rewrite.  Formula (1.4) therefore closes KLH for the proposed
((\log2,\log3)) base case.

For general algebraic bases, one needs the number-field/Arakelov analogue:
determinantal ideals replace (\Delta(B)), and the product of covolumes over
all embeddings replaces (1.4).  That extension is standard in form but is
not claimed here.

After KLH, the active two-logarithm gate is no longer nonvanishing or kernel
height.  It is the analytic comparison: prove that the adapted algebraic
minor, when rewritten at the exact logarithmic center, contains the full
Ferrers factor of Note 2134 with errors smaller than its continued-fraction
surplus.

Run: `python tools/check-note2137-kernel-covolume.py`

