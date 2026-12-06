# Note 1836. Odd-prime digit lifting does not control the last kernel minimum

## 1. Question and verdict

Let \(C_{D,T}\) be the factorially normalized endpoint matrix

\[
 C_{n,(i,j)}={1\over i!j!}
 D^n\left((e^{2t}-1)^i(-\log(1-t))^j\right)_{t=0},
 \qquad 0\le i,j<D,\quad 0\le n<T.                 \tag{1.1}
\]

Note 1835 identifies its odd-prime divided-power algebra with truncated
base-\(p\) digit factors.  This note asks whether the resulting
carry-free triangular blocks can prove

\[
 \log\lambda_{D^2-T}
 \left(\ker_{\mathbf Z}C_{D,T}\right)=o(T),         \tag{1.2}
\]

or at least a constant smaller than
\(2\log(1+\sqrt2)T\).

The answer is negative for digit information alone.

* The first carry-free triangular layer has at most \(2D-1\) pivots.  It
  is therefore asymptotically negligible when \(D\ll T\).
* Even complete local saturation at **every odd prime and every
  Bockstein depth** does not control Archimedean coefficient height.
  For the exact normalized matrix \((D,T)=(5,24)\), the cokernel is
  purely \(2\)-primary, but the rank-one kernel has

  \[
  {\log\lambda_1\over T}=10.08985\ldots
  >2\log(1+\sqrt2)=1.76274\ldots.                  \tag{1.3}
  \]

The example lies in the near-square range and hence does not disprove
(1.2) in a genuinely mesoscopic window.  It does prove that a successful
mesoscopic argument must control the integer norms of the digit-lifting
transformations; local unit pivots and Smith saturation are insufficient.

## 2. The exact first carry-free block

The Stirling formulas give

\[
 C_{n,(i,j)}=0\quad(n<i+j),
 \qquad
 C_{i+j,(i,j)}=2^i{i+j\choose i}.                  \tag{2.1}
\]

For an odd prime \(p\), Kummer's theorem says

\[
 v_p\left(2^i{i+j\choose i}\right)
 =\#\{\text{carries in the base-}p\text{ addition of }i+j\}.          \tag{2.2}
\]

Thus the initial entry is a \(p\)-adic unit exactly for a carry-free
pair, agreeing with the divided-power digit decomposition.

Choose columns \((i_s,j_s)\), one for each distinct total order
\(s=i_s+j_s\).  On rows \(s\), ordered increasingly, the resulting
matrix is lower triangular and

\[
 \det C_{\{s\},\{(i_s,j_s)\}}
 =\prod_s2^{i_s}{s\choose i_s}.                    \tag{2.3}
\]

This is a rigorous carry-free unit block whenever every selected
addition is carry-free.  But a \(D\times D\) rectangle has only the
orders

\[
 0,1,\ldots,2D-2.                                  \tag{2.4}
\]

Consequently every block obtained solely from distinct first nonzero
jets has size at most \(2D-1\).  Even when \(p>2D-2\), so every such
addition is carry-free, this proves only \(2D-1\) pivots.  In the target
range

\[
 D\ll T\ll D^2,
 \qquad {2D-1\over T}\longrightarrow0.             \tag{2.5}
\]

The remaining rows must be reached after eliminating repeated-order
columns and passing to higher digit layers.  Formula (2.2) describes
where unit pivots may occur, but says nothing about the Archimedean norm
of those elimination matrices.

## 3. Complete odd-prime success with a huge exact kernel

Take \(D=5,T=24\).  There are \(25\) columns and the kernel has rank
one.  The exact Smith diagonal of the normalized matrix is

\[
\begin{split}
(&1,1,1,1,1,
2,2,2,2,2,
4,8,16,32,64,64,256,512,\\
&1024,1024,1024,16384,16384,1048576).
\end{split}                                        \tag{3.1}
\]

Its product is \(2^{126}\).  Therefore

\[
 \operatorname{rank}_{\mathbf F_p}C_{5,24}=24
 \quad\text{for every odd prime }p,                \tag{3.2}
\]

and the localized cokernel over \(\mathbf Z_p\) is zero.  This is
stronger than success of one carry-free matching: every odd-primary
Smith and Bockstein obstruction vanishes at every depth.

Nevertheless, because the kernel rank is one, its primitive generator
is the unique saturated basis up to sign and its height is the exact
last successive minimum.  Exact column-Hermite computation gives

\[
\begin{split}
\lambda_1={}&146971431688215424497971499766565609346159387890968063936020\\
&2180027710305602081759069724821984042038473600.
\end{split}                                        \tag{3.3}
\]

Hence (1.3).  There is no LLL estimate or bounded search in this
calculation.

For a \(T\times(T+1)\) matrix, the primitive kernel coordinates are its
signed maximal minors divided by their common determinantal divisor.
The Smith data determine the common divisor prime by prime.  They do
not bound the absolute sizes of the individual minors.  Example (3.1)--
(3.3) is exactly this separation inside the endpoint Stirling family.

## 4. Why CRT does not repair the height gap

Suppose digit lifting constructs compatible kernel bases modulo
\(p^k\).  Chinese remaindering produces representatives modulo a chosen
modulus \(M\), with coefficients at most \(M/2\), but it only proves

\[
 Cx\equiv0\pmod M,                                 \tag{4.1}
\]

not \(Cx=0\) over \(\mathbf Z\).  To deduce equality, one needs an
independent bound \(\|Cx\|<M\).  That bound depends on the coefficient
height being sought.  Choosing \(M\) after assuming it is circular.

Equivalently, a sequence of unit pivots in \(\mathbf Z_p\) controls
denominators at \(p\), but the integer elimination matrices can have
large real norm.  Field-valued shifted Popov degree balance has the same
limitation: it organizes supports and degrees without bounding those
integer norms.

Thus an effective digit theorem for (1.2) would need the strengthened
form

\[
 \prod_r \|E_{p,r}\|_\infty=\exp(o(T)),             \tag{4.2}
\]

for explicit integral lower-digit elimination/lift matrices
\(E_{p,r}\), uniformly across enough primes, together with a primitive
global gluing certificate.  Hall matchings or local Smith units alone
do not imply (4.2).

## 5. Consequence for the proof route

The carry-free decomposition remains useful for the affine saturation
problem of Notes 1833--1835: it identifies the local obstruction and
can prove that a target class vanishes in a cokernel.  It does not solve
the different balanced-kernel problem.

For the latter, the precise remaining target is an
**Archimedean-compatible digit lift**: construct all higher-order pivot
blocks with an integral transformation whose real logarithmic norm is
\(o(T)\), and then prove that the resulting global kernel family is
primitive.  The example above shows why both adjectives are essential.

## 6. Reproducibility

Run

```text
python tools/check-digit-lifting-vs-kernel-height.py
```

The checker verifies the leading coefficient and Kummer carry count,
the exact triangular determinants, the \(2D-1\) first-layer ceiling,
the complete Smith diagonal (3.1), full rank for sample odd primes, and
the exact primitive rank-one height (3.3).  The pure \(2\)-primary Smith
diagonal proves (3.2) for every odd prime, not only the sampled ones.
