# The defect circuit alone does not create a deck tangent

The target in Note 2288 cannot follow from the grouped algebraic-matroid
circuit alone.  Here is a smooth model over `Q` with all the relevant rank
counts and no vertical additive tangent.

Use parameters `t,u` and coordinates
\[
 T=t,\qquad X_1=u,\qquad Y_1=t+u,
 \qquad X_2=tu,\qquad Y_2=t-u.                         \tag{1}
\]
Its irreducible locus `W` in `A^5` has dimension `2`, the defect-one value
for the three grouped logarithmic coordinates `(T,X_1,X_2)`.  It is cut out
by
\[
 f_1=Y_1-T-X_1,qquad
 f_2=Y_2-T+X_1,qquad
 f_3=X_2-TX_1.                                        \tag{2}
\]

Deleting the pair `(X_1,Y_1)` leaves `(T,X_2,Y_2)`, from which
`u=T-Y_2` is recovered and `X_2=T(T-Y_2)`.  The remaining field still has
transcendence degree `2`.  Deleting `(X_2,Y_2)` leaves `(T,X_1,Y_1)`, which
also has transcendence degree `2`.  Thus each omitted pair is algebraic
over the deletion field, exactly as in the circuit conclusion of Notes
2268 and 2280.  The three additive coordinates `T,u,tu` are linearly
independent over `Q` in `Q(t,u)`.

However, the additive Jacobian block is
\[
 J_X=
 \begin{pmatrix}
 -1&0\\
  1&0\\
 -T&1
 \end{pmatrix}.                                       \tag{3}
\]
It has rank `2` everywhere, because its first and third rows have
determinant `-1`.  Hence it has no complex kernel, much less a rational
one.  Equivalently,
\[
 \operatorname {Der}_{\overline{\mathbb Q}(T,Y_1,Y_2)}
 \overline{\mathbb Q}(W)=0,
\]
since `T,Y_1,Y_2` already recover `u`.

This example is not a point on the exponential graph: deliberately,
`Y_i` are algebraic functions rather than `e^{X_i}`.  Its purpose is to
separate the inputs.  Smoothness, defect one, grouped deletion minimality,
and ordinary Kahler-differential algebra do not imply a deck tangent.
Any proof of the rational-kernel assertion must use a genuinely global
property of the complex exponential map (period transport, a theta
comparison, or an arithmetic zero estimate), not just the algebraic locus
and its local singularity package.

The checker `tools/check-note2289-circuit-without-deck-tangent.py` verifies
the recovery identities, linear independence, and the unit Jacobian minor.
