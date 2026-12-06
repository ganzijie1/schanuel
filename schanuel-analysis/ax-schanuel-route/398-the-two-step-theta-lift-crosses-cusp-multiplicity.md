# The two-step theta lift crosses cusp multiplicity

## The correct recurrence

Put

\[
 A_m=\operatorname{span}_{\mathbf Q}
 \{Q^{m-j}G_{6+6j}:0\leq j\leq m\},
 \qquad F=XY(X-Y).
\]

For a homogeneous subspace (V), define its saturated cusp quotient by

\[
 D(V)=\frac{V\cap(F)}{F}.
\]

The one-step quotients (D(A_m)) do not all arise from one fixed linear
substitution: the even levels are conjugate under the degree-three theta
isogeny, but the odd levels contain additional lower Eisenstein terms.  The
stable object is instead the **two-step** return

\[
 \boxed{D^2(A_m)=A_{m-2}.}
\]

Equivalently,

\[
 A_m\cap(F^2)=F^2A_{m-2}.
\]

This is stronger than the terminal-line calculation of Note 397: it says
that the whole intermediate quotient, not only its deepest line, returns
after two theta levels.

## Why the return has period two

The integral substitution

\[
 T(X,Y)=(X+Y,2X-Y),\qquad T^2=3I,
\]

satisfies the exact identities

\[
 T(E_4)=3E_4,\qquad T(Q)=27F,\qquad T(F)=Q.
\]

Moreover,

\[
 \boxed{4E_4^3-Q^2=27F^2.}
\]

Thus a single level exchanges the ramification cubic (Q) and the cusp
cubic (F), while two levels return to the original character and raise the
cusp order by two.  This explains both the parity alternation in Note 397
and why the natural induction advances by two rather than one.

## The invariant-theoretic proof

The deck group of (X(2)\to X(1)) is (S_3).  Its action on
(R=\mathbf Q[X,Y]) is the two-dimensional reflection representation of
type (A_2), and

\[
 R^{S_3}=\mathbf Q[E_4,Q].
\]

The odd Eisenstein projection used to define every (G_{6+6j}) lies in the
standard, rather than the trivial or sign, deck constituent.  This follows
directly by applying the three cusp permutations to its odd Fourier
projection; the two boundary vectors in Note 381 are the two lines of that
standard representation.

For an (A_2) reflection representation, the standard covariant module is
free over the invariant ring, with basic covariants in polynomial degrees
one and two.  Explicitly, for the reflection

\[
 h(X,Y)=(X-Y,-Y),
\]

one may take its anti-invariant standard covariants to be

\[
 u_1=Y,\qquad u_2=-Y(2X-Y).
\]

Project to this odd line and retain only total degrees divisible by three.
Since the invariant
degrees are two and three, the degree-one covariant must acquire one
factor (E_4), while the degree-two covariant must acquire (E_4^2).  Hence
the resulting Veronese covariant module is free over

\[
 \mathbf Q[Q,E_4^3]
   =\mathbf Q[Q,F^2]
\]

with generators in degrees three and six.  Direct polynomial comparison
gives the exact certificates

\[
 G_6=E_4u_1,
 \qquad
 G_{12}=230QG_6-231E_4^2u_2.
\]

Because (-231\ne0), (G_{12}) is independent of (QG_6) and replaces
(E_4^2u_2) as the second free generator over (\mathbf Q).
Consequently

\[
 \boxed{
 \bigoplus_{m\geq0}A_m
 =\mathbf Q[Q,F^2]G_6\ \oplus\
  \mathbf Q[Q,F^2]G_{12}.}
\]

This also proves that the displayed Eisenstein columns span the whole
covariant piece: its degree-(m) dimension is

\[
 (\lfloor m/2\rfloor+1)+(\lfloor(m-1)/2\rfloor+1)=m+1,
\]

with the second summand omitted for (m=0), exactly the all-level rank in
Note 393.

Finally, the standard-isotypic projector and the odd-line reflection
projector are Reynolds idempotents over (\mathbf Q).  Their images are
direct summands of (R), and multiplication by the invariant (F^2)
commutes with both projectors.  Therefore the covariant module is
(F^2)-saturated in (R): if (P=F^2H) lies in it, applying the projector to
(H) gives (P=F^2e(H)).  Taking homogeneous pieces proves

\[
 \boxed{A_m\cap(F^2)=F^2A_{m-2}\quad(m\geq2).}
\]

Thus the two-step return is an all-level theorem, not an extrapolation
from the finite computation.  Exact rational linear algebra independently
checks both the free-module decomposition and the saturated return through
(m=10) in `check-two-step-theta-multiplicity.py`.

## Complete multiplicity flag

Together with the rank-one boundary transition of Note 381, the theorem
implies recursively

\[
 \dim(A_m\cap(F^s))=m+1-s\qquad(0\leq s\leq m+1).
\]

Indeed, even powers of (F) are removed by repeated two-step saturation;
for odd powers one first uses the rank-one boundary quotient and then the
same two-step return.  Hence the proposed statement is exactly the
all-multiplicity version of the ``multilevel theta lift past repeated
zeros'' principle, specialized to the present level-four Eisenstein
tower.

**THEOREM.** The common-weight three-cycle has the complete
(F)-multiplicity flag at every level.  The deepest-line alternation of
Note 397 is its final one-dimensional quotient.

## Relevant uniform tools

Cohen's level-four factorization formulas confirm that the conjugate
theta factors and their genus-zero Hauptmodul description are intrinsic
to the level, rather than artifacts of the polynomial coordinates used
here.  They do not state the two-step saturation theorem.

Williams proves that Rankin--Cohen brackets and higher Serre derivatives
commute with Poincare averaging under the stated convergence hypotheses.
This supplies an alternative analytic realization of the two-level
operator.  The algebraic invariant-theory proof above is stronger for the
present purpose because its Reynolds splitting proves saturation, whereas
the general Poincare commutation theorem alone does not.

## Metric warning

This recurrence settles the algebraic multiplicity mechanism if proved at
all levels, but it does not by itself prove irrationality.  Notes 394--396
show that the presently normalized target determinant still expands after
the finite Smith gain is removed.  The multiplicity theorem and the
archimedean contraction problem therefore remain logically separate.
