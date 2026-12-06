# The terminal top-label defect is two triangular Ferrers faces

Note 1237 showed that the top-degree label

\[
                         H=2\lambda+j
\]

gives strictly signed reciprocal-factorial Hankel blocks, but cannot cover
the last finite-wall columns.  The uncovered shape has a simple closed
form.

## 1. Candidate rows for a fixed top label

At the independence endpoint put

\[
 L=\left\lfloor{2s^2-s+3\over2}\right\rfloor,
 \qquad U=L-1,
 \qquad k=\left\lceil{s\over2}\right\rceil.
\]

For a top label `H`, a row from Note 1237 has

\[
 d=2q-2s-H.
\]

The high-tail and target constraints give an interval of candidate `q`
values.  The explicit interior minor of Note 1236 reserves rows

\[
 q=2s+1+u,
 \qquad H=2u-b-2s,
 \quad0\le u<s(s+1),\quad0\le b<2s-2.               \tag{1}
\]

Subtracting (1) from the candidate interval gives the available top rows.
Comparing this count with the number of transformed missing columns of
label `H` produces no deficit until

\[
 H_{\mathrm{first}}=
 \begin{cases}
 2L-2s-3,&s\text{ odd},\\
 2L-2s-1,&s\text{ even}.
 \end{cases}                                        \tag{2}
\]

## 2. Exact defect size

The positive shortages split by label parity as

\[
 \boxed{
 \Delta_{\mathrm{odd}}={ (k+1)(k+2)\over2},
 \qquad
 \Delta_{\mathrm{even}}={ (k-1)k\over2}.}          \tag{3}
\]

Hence

\[
 \boxed{
 \Delta_{\mathrm{top}}
 =\Delta_{\mathrm{odd}}+\Delta_{\mathrm{even}}
 =k(k+1)+1.}                                        \tag{4}
\]

Thus the opposite face required by Note 1237 is not an uncontrolled tail:
it consists of two triangular Ferrers diagrams, of side lengths `k+1` and
`k-1`.  Formula (4) explains the paired numerical sequence

\[
 3,7,7,13,13,21,21,31,31,\ldots
\]

for `s=2,3,...`.

More precisely, put `H_0=H_first`.  The deficient cells have the exact
coordinates

\[
 \boxed{
 \begin{array}{ll}
 H=H_0+2(i+j),&0\le i\le j\le k,\\[1mm]
 H=H_0+5+2(i+j),&0\le i\le j\le k-2.
 \end{array}}                                       \tag{4a}
\]

Thus the shortage at a fixed label is the diagonal length `i+j=constant`
in one of the two triangular diagrams.  For example, when `k=4` the odd
shortages are

\[
                         1,1,2,2,3,2,2,1,1,
\]

and the even shortages are `1,1,2,1,1`.

The cells are also actual columns, not just numerical deficits.  If each
top block uses the columns with smallest `lambda`, put

\[
 \lambda_0=L-s-k,
 \qquad p_0=s-k-1.                                  \tag{4b}
\]

Then the columns left for the bottom face are exactly

\[
 \boxed{
 (\lambda,p,\epsilon)
 =(\lambda_0+i,p_0+j,1),
 \qquad0\le i\le j\le k,}                          \tag{4c}
\]

and

\[
 \boxed{
 (\lambda,p,\epsilon)
 =(\lambda_0+1+i,p_0+2+j,0),
 \qquad0\le i\le j\le k-2.}                       \tag{4d}
\]

Here `epsilon=1` denotes the odd `CzY^p` face and `epsilon=0`
the even `CY^p` face.  The diagonal cells `i=j` are precisely the original
right-endpoint columns; the cells `i<j` are bulk columns.  Thus (4c)--(4d)
give the promised explicit bijection from the deficit to two Newton
triangles.

## 3. Bottom Newton coordinates

The low polynomial faces are exposed by differences in the arm depth.
Since

\[
                         Y=2+3z+z^2,
\]

Newton differences replace `Y^p` by `(Y-2)^p`.  The resulting columns are

\[
 C(z)z^\epsilon(Y-2)^p,
 \qquad C=z^{D-3}(1+z)^2,
\]

and have least degree

\[
                         D-3+\epsilon+p             \tag{5}
\]

with nonzero coefficient `3^p`.  Equation (5) supplies a strict bottom
degree flag on precisely the two triangular arm-depth shapes (3).  For a
fixed bottom label, varying the legal radial row again gives a translated
reciprocal-factorial Hankel matrix.

The Newton labels do not pair with the unused top rows one label at a time;
that stronger diagonal claim already fails at `s=5`.  The correct support
is an interval.  In the original positive column basis the admissible top
row labels are

\[
\begin{array}{c|c}
\text{column}&\text{row-label interval}\\ \hline
CY^p&[2\lambda-2,\ 2\lambda+2p],\\
CzY^p&[2\lambda-1,\ 2\lambda+2p+1],\\
C(1+z)Y^p&[2\lambda-2,\ 2\lambda+2p+1].
\end{array}                                         \tag{6}
\]

The last line is the right-endpoint column.  Formula (6) follows simply by
requiring the requested coefficient degree to lie between the least and
greatest polynomial degrees.  Hence the remaining local task is a convex
bipartite interval problem: match the two triangular column faces
(4c)--(4d) into the earlier row-label capacities, allowing movement across
the full intervals (6), and choose the matching noncrossingly so that the
coefficient/Hankel matrix is a planar-network minor.  A same-label matching
is unnecessarily strong and false.

All polynomials in the original basis factor into `z`, `1+z`, and `2+z`;
their coefficient networks are totally nonnegative.  This makes a
Lindstrom--Gessel--Viennot proof of the noncrossing matched minor the natural
next step.  The only unresolved data are now the interval Hall inequalities
and the explicit noncrossing matching on the two triangles.

## 4. Verification

The exact interval counter checks (2)--(4), including the parity split:

```text
python tools/check-missing-high-tail-label-counts.py 2 3 4 5 6 7 8 9 10
python tools/check-missing-high-tail-label-counts.py 11 12 20 30
```

This is presently an audited closed counting law.  The next note must turn
the bottom Newton-cell matching and cross-block zero into the all-order
proof.
