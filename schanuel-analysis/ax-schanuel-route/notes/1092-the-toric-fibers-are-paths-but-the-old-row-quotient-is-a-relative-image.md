# The toric fibers are paths, but the old-row quotient is a relative image

Status: this note constructs the finite-rectangle directed-path model of
the toric relation `X^2=TY`.  Every coefficient fiber is proved to be one
oriented path, and the wall vectors `Q^aP^b rho` have explicit distinct
endpoint pivots indexed by the weighted half-staircase.  It also incorporates
the old rows in the correct relative chain complex.  This exposes a remaining
point: quotienting by old rows means quotienting by their **image** in source
space, not deleting old row labels.  The path theorem proves wall injection
exactly when that image is a forest-compatible subspace.  That compatibility
is the still-unproved part of `WI(s,n)`.

## 1. The finite toric rectangle

Use the initial coefficient variables of Note 1090,

\[
 T=t,\qquad X=tw,\qquad Y=tw^2,
 \qquad X^2=TY.                                 \tag{1}
\]

Include a source node `u`, `0<=u<B`.  A monomial vertex is

\[
 (u;\alpha,\beta,\gamma)
 \quad\longleftrightarrow\quad
 T^\alpha X^\beta Y^\gamma,                   \tag{2}
\]

and has global row label

\[
 \pi(u;\alpha,\beta,\gamma)
 =(q,d)=(u+\alpha+\beta+\gamma,\ \beta+2\gamma). \tag{3}
\]

A finite coefficient rectangle is obtained by imposing

\[
 0\le u<B,\qquad q\le q_{\max},\qquad d\le d_{\max}.             \tag{4}
\]

Orient the toric relation as

\[
 X^2\longrightarrow TY.                       \tag{5}
\]

It gives an edge

\[
 (u;\alpha,\beta,\gamma)longrightarrow
 (u;\alpha+1,\beta-2,\gamma+1)                \tag{6}
\]

whenever `beta>=2`.  Both `(q,d)` in (3) are preserved.

## 2. Every component is one path

Fix `u,q,d`.  Solving (3) gives

\[
 \beta=d-2\gamma,
 \qquad
 \alpha=q-u-d+\gamma.                         \tag{7}
\]

Nonnegative exponents are therefore equivalent to

\[
 \max(0,d-q+u)\le\gamma\le\left\lfloor{d\over2}\right\rfloor.
                                                               \tag{8}
\]

Thus the vertices in one fiber are indexed by all integers in one interval.
Edge (6) sends `gamma` to `gamma+1`.  Consequently:

\[
 \boxed{\text{every nonempty toric fiber in every finite rectangle is a
 directed path.}}                              \tag{9}
\]

There is at most one incoming and one outgoing edge, no cycle, and no
branch.  Its terminal normal vertex has `beta=0` or `beta=1`, giving the
two parity normal forms

\[
 T^aY^b,\qquad XT^aY^b.                        \tag{10}
\]

The cellular boundary matrix of a path has rank `number of vertices - 1`.
Hence each fiber has zero first homology and one-dimensional zeroth
homology, represented by (10).  This proves the finite-rectangle version of
the toric normal-form theorem, not merely its unrestricted algebraic form.

## 3. Wall vectors and the half-staircase pivots

Take initial parts, ignoring nonzero scalar units:

\[
 \bar Q=X+Y,
 \qquad \bar P=X^2=TY,
 \qquad \bar\rho=X.                            \tag{11}
\]

For `a,b>=0`, expand

\[
 \bar Q^a\bar P^b\bar\rho
 =(X+Y)^a(TY)^bX
 =\sum_{r=0}^a {a\choose r}
 T^bX^{a-r+1}Y^{b+r}.                          \tag{12}
\]

Every summand has the same source order

\[
 i=1+a+2b,                                     \tag{13}
\]

while its deficit is

\[
 d=i+r.                                        \tag{14}
\]

The terminal term `r=a` has nonzero coefficient one and deficit

\[
 d_{\max}=i+a=2i-1-2b.                         \tag{15}
\]

At fixed shell `i`, the allowed values are

\[
 b=0,1,\ldots,\left\lfloor{i-1\over2}\right\rfloor,
 \qquad a=i-1-2b.                              \tag{16}
\]

Their terminal deficits (15) are distinct, decreasing by two as `b`
increases.  Ordering first by `i` and then by decreasing terminal deficit
makes the coefficient matrix triangular with diagonal entries equal to
the nonzero units suppressed in (11).  Therefore the wall vectors in shell
`i` are independent and number

\[
 1+\left\lfloor{i-1\over2}\right\rfloor
 =\left\lceil{i\over2}\right\rceil.           \tag{17}
\]

Equivalently their labels are

\[
 Q^{i-1-2b}P^b\rho,qquad0\le2b<i.             \tag{18}
\]

Thus the finite toric path model has exactly the standard monomials of
`H_n`.  This proves both the path assertion and the proposed wall minor
*before* quotienting by the span of the old rows.

## 4. The correct relative complex for old rows

Let `C_1` be the vector space spanned by the coefficient rows under
consideration and `C_0` the source-column coefficient space.  The transpose
of the boundary matrix is the coefficient map

\[
 \partial:C_1\longrightarrow C_0.             \tag{19}
\]

Let `C_1^old` be spanned by the lower rectangle and all earlier boundary
layers.  The space which must be removed in source coordinates is

\[
 C_0^old:=\partial(C_1^old),                   \tag{20}
\]

not the coordinate span of vertices whose labels happen to be old rows.
The quotient map for the next layer is the relative differential

\[
 \bar\partial:
 C_1/C_1^old\longrightarrow C_0/C_0^old.       \tag{21}
\]

Its kernel is exactly the new row dependence modulo old rows.  In
particular, wall injection is the assertion that the classes (18) remain
independent in the target of (21).

This distinction matters.  Deleting all vertices carrying an old `(q,d)`
label would remove whole toric fibers, because (6) preserves `(q,d)`.  It
would make the relative path computation trivial, but it is not Gaussian
elimination by the old row span.  An old row is a vector involving many
source nodes and chart types; its image (20) can identify endpoints of
different toric fibers.  Such an identification is precisely the possible
backflow left open in Note 1089.

## 5. Relative path criterion

Let `N` be the span of the terminal normal vertices (10), after all internal
path edges (6) have been contracted.  Let

\[
 L_{old}\subset N                              \tag{22}
\]

be the image of `C_0^old` under this contraction.  Let `p_(i,b)` be the
terminal pivot (15) of the wall vector (18).  The following is immediate
from the triangular expansion (12).

> **Relative forest criterion.**  If the images of the selected vertices
> `p_(i,b)` are linearly independent in `N/L_old`, then the relative classes
> `Q^(i-1-2b)P^b rho` are independent.  Conversely, any failure of wall
> injection gives a nonzero vector in `L_old` whose largest terminal vertex
> is one of the `p_(i,b)`.

In graph language, choose a row-echelon basis of `L_old`.  A genuinely
path-compatible old basis must have binomial rows; draw the corresponding
edge from its leading terminal vertex to its other terminal vertex.  The
sufficient combinatorial form of the criterion is:

\[
 \boxed{\begin{gathered}
 \text{each selected wall pivot has no incoming old edge;}\\
 \text{every terminal vertex has at most one old predecessor and one old
 successor, and the old-edge graph is acyclic.}
 \end{gathered}}                                                  \tag{23}
\]

Under (23), adjoining the old edges to the toric paths still gives path
components, never a cycle, branch, or second incoming edge.  Relative
`H_1` vanishes, and the unmatched relative
`H_0` classes are exactly (18).  Summing (17) through shell `n` gives
`|H_n|`.

## 6. Why the lower rectangle is not yet absorbed

The toric inequality

\[
 q-u\ge\left\lceil{d\over2}\right\rceil       \tag{24}
\]

and the path parametrization (8) prove that internal toric reductions
cannot branch.  They do not determine the leading vertices of `L_old` in
(22), because those depend on the saturated chart coefficients and on
eliminating the complete lower rectangle across all source nodes
`0<=u<B`.

Equivalently, (24) controls the support of each old row, but support alone
does not prohibit a linear combination of old rows from cancelling its
earlier vertices and beginning at one of the wall pivots (15).  That is the
exact phenomenon described by condition (25) of Note 1089.

Therefore the following parts are now proved uniformly:

1. every toric component in the finite rectangle is a path;
2. all internal path and overlap homology vanishes;
3. the wall vectors have the distinct pivots (15);
4. their standard monomials are exactly `Q^aP^b rho` with weights `(1,2)`;
5. the old-row quotient is the relative complex (21), and its only possible
   obstruction is an old-image leading vertex entering (15).

What remains is to prove (23) for the actual `L_old`.  Calling the deletion
of old row labels a relative-homology proof would skip this image calculation
and would be circular: (23) is precisely `WI(s,n)` in path language.
