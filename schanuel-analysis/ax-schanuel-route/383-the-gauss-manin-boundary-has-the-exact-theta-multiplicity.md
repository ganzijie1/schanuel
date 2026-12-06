# The Gauss--Manin boundary has the exact theta multiplicity

## A genuine length-lowering operation

Use the algebraic endpoint family from Note 348,

\[
A(t)=\log(1-t/2),\qquad B(t)=\log(1-t/4),
\]

and put

\[
F(t)=2A(t)^2-A(t)B(t).
\]

At the target point (t=1),

\[
A=-\log2,\qquad B=\log3-2\log2,
\qquad A'=-1,\qquad B'=-\frac13,
\]

so

\[
F(1)=\log2\log3
\]

and the Gauss--Manin boundary is

\[
F'(1)=A'(4A-B)-AB'
=\frac53\log2+\log3
=\frac13\log864.
\]

This is a genuine length-two to length-one map.  Since (864\ne1) is
algebraic, Lindemann's theorem implies that (\log864\ne0) (and is in
fact transcendental).

Consequently, if (q=\log2\log3) were algebraic, the period function

\[
H_q(t)=F(t)-q
\]

would have a simple, not double, zero at the algebraic point (t=1).

**REDUCTION.** Any arithmetic theta or correspondence construction which,
under the hypothesis (H_q(1)=0), forces (H_q'(1)=0) proves the
irrationality of (\log2\log3).

## The six deck-conjugate boundaries

Apply the six (S_3) matrices from Note 382 to ((A,B)), form
(2(A')^2-A'B'), and differentiate along the same endpoint family.  In
the basis (x=\log2,y=\log3), the six derivatives are

\[
\frac13(5x+3y),\quad
\frac13(x-y),\quad
\frac13(13x-3y),\quad
\frac13(11x-5y),\quad
\frac13(-7x+5y),\quad
\frac13(-5x+7y).
\]

They span the complete two-dimensional length-one sector over
(\mathbf Q).  More precisely, the order-three deck orbit

\[
\lambda,\qquad \frac1{1-\lambda},\qquad
\frac{\lambda-1}{\lambda}
\]

has, after clearing the harmless endpoint-speed denominator (3), the
boundary matrix

\[
C=\begin{pmatrix}
5&3\\
11&-5\\
-7&5
\end{pmatrix}.
\]

Its Smith factors are

\[
\operatorname{SNF}(C)=(1,2).
\]

Equivalently, its row lattice is exactly

\[
\{(r,s)\in\mathbf Z^2:r\equiv s\pmod2\}.
\]

This index two is not an accidental numerical feature.  Contraction of an
integral symmetric quadratic form with a primitive tangent vector always
contains the polarization factors

\[
d(A^2)=2A\,dA,\qquad d(B^2)=2B\,dB.
\]

For the present primitive tangent (3\partial_t=(-3,-1)), the contraction

\[
\operatorname{Sym}^2\mathbf Z^2\longrightarrow\mathbf Z^2
\]

also has Smith factors ((1,2)).  Thus the remaining multiplicity is the
universal quadratic-polarization multiplicity.

All six formulas and the Smith calculation are checked in
`check-x2-gauss-manin-boundary.py`.

## Exact match with the three-theta cycle

Note 381 proves that the three conjugate theta factors satisfy

\[
D_Q=2\operatorname{diag}(-1,1,-1)
\]

on the cusp lattice and, on the normalized Eisenstein target lines,

\[
N_{k+6}Q\widetilde G_k
\equiv2N_k\widetilde G_{k+6}\pmod F.
\]

Therefore the multilevel theta cycle supplies exactly the factor (2)
which occurs as the cokernel of the Gauss--Manin polarization boundary.
In particular, the divided operation (Q/2) is integral on the special
Eisenstein quotient even though it is not integral on the ambient
polynomial ring.  This is the precise form in which a multilevel theta
lift can pass the quadratic multiplicity.

This match was invisible in the static word calculation of Note 382:
deck transformations preserve word length, whereas the Gauss--Manin
boundary lowers it, and only then exposes the index-two obstruction which
the divided theta cycle can saturate.

## What is still missing

The matching Smith factors do not by themselves imply

\[
H_q(1)=0\Longrightarrow H_q'(1)=0.
\]

An algebraic value of one period at a regular point does not propagate to
its derivative, and the other five deck-conjugate quadratic values are not
known to be algebraic.  Using the divisibility (Q/2) as though it acted
on the numerical relation ideal would simply assume the first-order
coideal stability isolated in Note 357.

**BARRIER.** The theta cycle currently acts on the cusp/Eisenstein lattice,
while the length-lowering boundary acts on the moving endpoint.  A proof
requires one relative correspondence on the ordered period object whose
boundary returns to the same algebraic fibre and whose induced integral
map is the divided operator (Q/2).

**LIVE TARGET.** Construct a fixed-fibre relative-homology or syntomic
square

\[
\begin{array}{ccc}
\text{ordered weight-two period} & \xrightarrow{\ Q/2\ } &
\text{ordered raised-weight period}\\
\downarrow\partial_{GM} && \downarrow\partial_{GM}\\
\text{Kummer logarithm lattice} & \xrightarrow{\ \text{integral}\ } &
\text{Kummer logarithm lattice}
\end{array}
\]

whose horizontal return cancels endpoint motion.  Commutativity would
turn the theta divisibility into the required first-order relation
transport; without that square, the factor-two coincidence is a rigorous
design constraint but not yet a proof.
