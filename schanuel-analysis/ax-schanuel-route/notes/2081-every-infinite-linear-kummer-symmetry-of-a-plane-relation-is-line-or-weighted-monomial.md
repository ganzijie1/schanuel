# Note 2081. Every infinite linear Kummer symmetry of a plane relation is line or weighted monomial

## 1. General linear Kummer correspondences

Let
\[
 M\in\operatorname {Mat}_{2}(\mathbf Z),\qquad\det M\ne0.
\]
The map
\[
 \Phi_M(x,y)=(Mx,y^M)                                 \tag{1.1}
\]
is an algebraic self-map of
\(\mathbf G_a^2\times\mathbf G_m^2\) and preserves the exponential graph.
Suppose an irreducible plane curve
\[
 B\subset\mathbf A^2_{\overline{\mathbf Q}}
\]
satisfies
\[
                         M(B)=B.                       \tag{1.2}
\]
If \(a\in B\) and \(e^a\) is algebraic, every \(M^ja\) is again an
algebraic-logarithm point on \(B\).

The diagonal audit of Note 2080 extends to every infinite-order \(M\).

## 2. Zariski closure of the cyclic matrix group

Let
\[
 H=\overline{\langle M\rangle}^{\,\mathrm {Zar}}
 \subset\operatorname {GL}_{2,\overline{\mathbf Q}}.  \tag{2.1}
\]
Since \(B\) is closed and invariant under \(M\) and \(M^{-1}\), it is
invariant under \(H\).  The group \(H\) is commutative.  If \(M\) has
infinite order, its identity component \(H^0\) has positive dimension.

For a generic point \(b\in B\), the orbit \(H^0b\) lies in the curve, hence
has dimension at most one.  The Jordan form of \(M\) gives the complete
dichotomy.

### Diagonalizable case

Choose independent algebraic linear forms \(L_1,L_2\) in which
\[
 M:(L_1,L_2)\longmapsto(\lambda_1L_1,\lambda_2L_2).
                                                               \tag{2.2}
\]
If the connected diagonal closure has dimension two, a point with both
\(L_i\ne0\) has a two-dimensional orbit.  Thus an invariant curve must be
one of the eigenlines \(L_i=0\).

If the closure has dimension one, there are coprime nonnegative weights
\(P,Q\), not both zero, such that its generic orbits satisfy
\[
                         L_1^P=\gamma L_2^Q.           \tag{2.3}
\]
The closure of one generic orbit is irreducible, and \(B\), having the same
dimension and containing it, equals that orbit closure.  If one weight is
zero, (2.3) is an affine line \(L_i=\mathrm {constant}\).  If both are
positive, it is a weighted monomial curve.

### Non-diagonalizable case

After an algebraic change of basis,
\[
 M=\lambda(I+N),\qquad N^2=0,\quad N\ne0.             \tag{2.4}
\]
The connected closure contains a unipotent group unless the unipotent part
is trivial.  Its one-dimensional orbits in the standard representation are
affine lines parallel to \(\operatorname {im}N\).  If the scalar part also
has positive-dimensional closure, a generic point off the invariant line
has a two-dimensional orbit; a preserved curve is again an invariant line.

Therefore:

### Theorem 2.1

If \(M\) has infinite order and preserves an irreducible plane curve, then,
after an algebraic linear change of coordinates, that curve is either

\[
 \boxed{L_1=c}                                        \tag{2.5}
\]
or
\[
 \boxed{L_1^P=\gamma L_2^Q,\qquad P,Q>0,\ \gcd(P,Q)=1.} \tag{2.6}
\]

No other irreducible curve can carry an infinite linear Kummer symmetry.

## 3. Arithmetic interpretation

At an algebraic-logarithm point \(a\), equation (2.5) is
\[
 \alpha_1a_1+\alpha_2a_2=c
\]
with algebraic coefficients.  Baker excludes it exactly as in Note 2077.

Equation (2.6) becomes
\[
 \bigl(\alpha_1a_1+\alpha_2a_2\bigr)^P
 =\gamma
 \bigl(\delta_1a_1+\delta_2a_2\bigr)^Q.               \tag{3.1}
\]
For \(P=Q=1\) it factors into algebraic linear relations and is again
excluded by Baker.  For unequal or higher weights it is a nonlinear
power relation between algebraic linear forms in logarithms.  Diagonal
coordinates recover Note 2080 and the \(e^{(\log\alpha)^m}\) boundary.

The algebraic change of eigenbasis is useful for classification but is not
an arithmetic change of logarithm coordinates: its coefficients need not
be rational, so exponentiating \(L_i(a)\) need not give algebraic numbers.
Thus Theorem 2.1 classifies the obstruction; it does not turn it into a
Baker relation.

## 4. Finite-order symmetries

If \(M\) has finite order, its orbit supplies only finitely many graph
points.  Moreover a nontrivial \(M\) cannot fix the selected point:
\[
 Ma=a\Longrightarrow(M-I)a=0,
\]
and rational independence of \(a_1,a_2\) forces \(M=I\).  Hence a finite
symmetry gives distinct points but no second conormal at the same point.

Finite subgroups of \(\operatorname {GL}_2(\mathbf Z)\) have bounded order,
so this mechanism cannot furnish an unbounded return packet.  Any use of it
would require an independent multiplicity amplification.

## 5. Orbit closure and anchor loss

For infinite order, the joint Kummer orbit has an additive closure equal to
the line or weighted monomial curve above.  Unless the toric orbit has an
extra multiplicative relation, its toric closure supplies the missing two
dimensions, and the joint closure reaches the Ax--Schanuel expected
dimension as in Note 2080.

Thus changing from diagonal to non-diagonal integer matrices does not
produce the one-unit boundary saving of Note 2078.  Every infinite linear
Kummer symmetry either:

1. is Baker-excluded because its orbit curve is a line;
2. reduces to a nonlinear weighted power-logarithm relation; or
3. loses the fixed torus anchor upon taking its orbit closure.

The remaining correspondence must therefore be nonlinear while still
preserving a fixed algebraic torus anchor, or must create a genuinely
independent excess conormal rather than an orbit of the existing one.

