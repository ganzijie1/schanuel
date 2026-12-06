# Terminal `S` paths give a conditional RCI upper bound

> **Superseded route.**  Note 1126's complete endpoint-cone calculation
> shows that the `R/H` kernel used below is killed by the next Koszul
> differential.  Hence it is not a second homology arm, and the path count
> below is not presently a valid model of the actual common-row complex.
> The numerical identity with `c_s` remains correct, but it does not prove
> the RCI upper bound.  The live reduction is the single normalized root
> followed by its actual evaluation and pointed old-row Schur reduction.

## 1. Conditional result

The normalized candidate terminal-source complex obtained from Note 1124
decomposes into directed `S` paths.  Its proposed unmatched endpoints have
the rim-cascade count.  To transfer this count to the actual common-row
space one still needs a strict filtered identification, stated below as
the endpoint-symbol injectivity hypothesis.  Under that hypothesis,

\[
 \boxed{
 \dim\bigl(\operatorname{row}(E_s)cap
            \operatorname{row}(L_s^0)\bigr)\le c_s.}            \tag{1}
\]

Adjoining the current strip only extends existing paths and creates no new
component, so also

\[
 \boxed{
 \dim\bigl(\operatorname{row}(E_s)cap
            \operatorname{row}(L_s)\bigr)\le c_s.}              \tag{2}
\]

Thus this is a reduction of the all-page RCI upper bound, not yet an
unconditional proof.  It does not by itself repair the
terminal-source gap in the separate containment proof: equality still needs
the `c_s` independent cascade rows to be shown to lie in `row(E_s)` on the
finite source fan.

## 2. The `S` action on the two local homology modules

The exact local calculation of Note 1124 gives

\[
 \operatorname{coker}d_{RH}
 =\langle e_{a,0,0}\rangle_a                 \tag{3}
\]

and

\[
 \ker d_{RH}
 =\bigoplus_{r,v\ge1}\langle\kappa_{a,r,v}\rangle_a.           \tag{4}
\]

The third cap arrow is

\[
 S:(u,a,r,v)\longmapsto(u+1,a+1,r,v).         \tag{5}
\]

All coefficients multiplying (5) are units after removing the common `x`
shift.  Since the three formal multipliers commute, `S` descends to (3) and
lifts to (4):

\[
 e_{u,a,0,0}\longmapsto
       \text{unit}\cdot e_{u+1,a+1,0,0},       \tag{6}
\]

\[
 \kappa_{u,a,r,v}\longmapsto
       \text{unit}\cdot\kappa_{u+1,a+1,r,v}.  \tag{7}
\]

Thus every arrow preserves

\[
 a-u,qquad r,qquad v.                       \tag{8}
\]

For fixed values of (8), there is at most one predecessor and at most one
successor.  Every connected component is therefore a directed path; a cycle
is impossible because `u` strictly increases.

## 3. Truncation cannot split a path internally

Along a path write

\[
 (u,a)=(u_0+k,a_0+k).                         \tag{9}
\]

The honest-fan inequalities become upper and lower interval conditions on
the single integer `k`:

\[
 0\le u_0+k<B,qquad
 0\le a_0+k,qquad
 a_0+k+r+2v\le D.                             \tag{10}
\]

The row-label conditions are likewise intervals because the common `x`
shift raises `(q,d)` to `(q+1,d+1)`.  Note 1120 proves the only nonrectangular
case: at fixed weight the ordinary cells form a complete depth prefix and
the optional odd boundary cell is exactly its next successor.  Note 1122
proves that the suffix remains inside `q<J,d<d_0` until the `q` wall.

Hence intersecting a path with the honest source fan and the actual Ferrers
mask leaves an interval of vertices.  It cannot leave two separated pieces.
The incidence matrix of such an interval is unit-equivalent to

\[
 \begin{pmatrix}
 1&-1&0&\cdots&0\\
 0&1&-1&\ddots&\vdots\\
 \vdots&\ddots&\ddots&\ddots&0
 \end{pmatrix}.                               \tag{11}
\]

It has no positive homology and exactly one unmatched endpoint class.
Because all actual coefficients are units, the same conclusion holds before
passing to the monomial initial matrix.

## 4. Counting the unmatched paths

The pure-`a` paths (3) give one full arm; the Koszul paths (4) give the
staggered half arm.  At odd-corner index `b>=1`, their endpoint counts are

\[
 s+3-3b,qquad s+1-3b,                        \tag{12}
\]

when positive.  At `b=0` each arm has `s` endpoints.  Therefore the total
number of components is

\[
 2s+sum_{b\ge1}(s+3-3b)_+
     +\sum_{b\ge1}(s+1-3b)_+.                \tag{13}
\]

Reindexing the two sums gives exactly the Note 1111 cascade count

\[
 (13)=c_s.                                    \tag{14}
\]

Equivalently this is the `(1,3)` Hilbert count of Note 1123,

\[
 c_s=2\sum_{n=2}^{s+1}
       \left(\left\lfloor{n\over3}\right\rfloor+1\right).     \tag{15}
\]

The missing transfer statement is precisely:

> **Endpoint-symbol injectivity.**  Every nonzero actual common-row class
> has a nonzero first endpoint symbol, and old-row reduction preserves the
> successor-closed pure-`a` filtration.

If this holds, reducing by the first endpoint strictly lowers the finite
path filtration.  The endpoint-symbol map is then injective, and (14)
proves (1).  Path combinatorics alone does not prove this hypothesis:
higher Toeplitz terms can mix filtered pieces, and ruling out cancellation
is the pointed JNB/relative-Schur problem.

## 5. Why the current strip does not enlarge the intersection

The current rows are

\[
 H_{J,d},\qquad2\le d\le D.                   \tag{16}
\]

For each such label, the preceding low row

\[
 H_{J-1,d-1}                                  \tag{17}
\]

belongs to `L_s^0`, since `0<=d-1<=D` and `J-1<J`.  In the associated
graded of the common-shift filtration, (16) is exactly the next `x`
successor of (17).  Restoring Newton coordinates only multiplies this edge
by a lower-unitriangular Toeplitz unit.

If the strict filtered identification also sends (16) and (17) to the same
endpoint component, adjoining (16) extends an existing path by one vertex.
The predecessor's membership in `L_s^0` alone does not prove this
compatibility with `E_s`.  Under the companion current-strip compatibility
hypothesis, the number of unmatched components is unchanged and (2)
follows.  In row-space language, the conditional conclusion is

\[
 \dim(E_s\cap L_s)\le c_s
 \quad\text{and}\quad
 \dim(E_s\cap L_s^0)\le c_s.                 \tag{18}

Once finite-fan containment of the `c_s` independent cascade rows is proved,
both inequalities become equalities and give

\[
 E_s\cap L_s=E_s\cap L_s^0=C_s.
\]

## 6. Nature of the proof

The candidate endpoint calculation is characteristic zero and uses only
unit pivots and path incidence matrices.  No modular rank extrapolation is
involved.  Its proved inputs are:

1. the exact `R/H` cokernel and kernel decomposition of Note 1124;
2. the split unit symbols of Note 1121;
3. the all-page Ferrers-prefix and row-label cutoff inequalities of Notes
   1120--1122.

The checker of Note 1123 verifies the closed endpoint count.  What remains
is not another path count: it is the strict filtered comparison between the
actual common-row complex and this normalized endpoint complex, plus the
current-strip compatibility.  Equivalently, this is the pointed
JNB/relative-Schur leakage statement isolated in Note 1123 on the pure-`a`
axis.
