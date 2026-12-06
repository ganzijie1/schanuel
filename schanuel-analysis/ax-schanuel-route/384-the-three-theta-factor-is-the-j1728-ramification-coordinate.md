# The three-theta factor is the j=1728 ramification coordinate

## The cubic has a modular meaning

The three-stage factor of Note 381 is

\[
Q(X,Y)=(2X-Y)(X+Y)(2Y-X)
=-2X^3+3X^2Y+3XY^2-2Y^3.
\]

Set (\lambda=Y/X) and (q(\lambda)=Q(1,\lambda)).  Then

\[
q(\lambda)=-(\lambda-2)(\lambda+1)(2\lambda-1).
\]

The classical identities

\[
q(\lambda)^2
=4(\lambda^2-\lambda+1)^3
-27\lambda^2(1-\lambda)^2
\]

and

\[
j(\lambda)-1728
=\frac{64q(\lambda)^2}{\lambda^2(1-\lambda)^2}
\]

show that (Q) is the anti-invariant local coordinate above the
(j=1728) branch fibre of (X(2)\to X(1)).  Its three simple zeros are

\[
\lambda=-1,\quad2,\quad\frac12,
\]

exactly the (S_3)-orbit of the left endpoint of the target path.  The
factor two found by the three-theta lift is therefore geometrically the
order-two elliptic ramification, distributed over its three conjugate
directions.

## It does not create a double zero at the target endpoint

The right endpoint (b=-1/2) has the free six-element orbit

\[
-\frac12,\ \frac32,\ -2,\ \frac23,\ 3,\ \frac13.
\]

On these points the cubic takes the values

\[
-\frac52,\quad\frac52,\quad20,\quad\frac{20}{27},
\quad-20,\quad-\frac{20}{27}.
\]

In particular (Q(b)=-5/2\ne0).  Multiplication by (Q) is an
isomorphism in the rational local ring at (b), so it preserves the
order of every analytic zero there:

\[
\operatorname{ord}_b(QH)=\operatorname{ord}_b(H).
\]

Thus the theta factor cannot by itself turn the simple zero of Note 383
into a double zero.  Its nonunit Smith factor is supported globally at
the elliptic branch fibre, not locally at the non-CM target endpoint.

## Relative-boundary consequence

Let (\gamma) be the path from (a=-1) to (b=-1/2).  The six deck
translates (g\gamma) have only three distinct left endpoints, where
(Q) vanishes, but six distinct right endpoints, where (Q) is nonzero.
For a coefficient combination

\[
\Gamma=\sum_{g\in S_3}c_g Q\,[g\gamma]
\]

in the relative chain group on (X(2)), the right-boundary coefficient
at (g b) is (c_gQ(gb)).  Since the six (gb) are distinct and every
(Q(gb)\ne0),

\[
\partial\Gamma=0\quad\Longrightarrow\quad c_g=0
\quad\text{for every }g.
\]

The vanishing at the CM end kills half of the boundary data but cannot
close a nonzero deck-orbit chain.  This is the relative-homology version
of the CM/non-CM orbit separation in Notes 370--371.

The polynomial identity, all endpoint values, and simplicity of the three
zeros are checked in `check-three-theta-ramification.py`.

**THEOREM.** The scalar factor two in the three-conjugate theta cycle is
the integral shadow of the (j=1728) double ramification.  It does not
increase vanishing order at the target endpoint (j=21952/9).

**BARRIER.** The equality between the Smith factor (2) of Note 381 and
the polarization cokernel (2) of Note 383 is necessary for an integral
lift, but it is not yet a coupling: the two factors live respectively at
the CM branch fibre and in the moving-endpoint contraction.

**REFINED TARGET.** A successful multilevel theta proof must include a
non-scalar relative correspondence which transports the anti-invariant
ramification class from the (j=1728) fibre to the ordered Kummer class
at (j=21952/9), while returning the endpoint to the same algebraic
fibre.  Scalar multiplication by (Q), deck averaging, and ordinary
Hecke transport cannot do this by Notes 370--372.
