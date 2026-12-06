# Note 1975. The quartic Hurwitz minors are Schur compounds

## 1. Set-up and the exact finite evidence

Use the adjacent-kernel pencil of Note 1974 and write

\[
 P(t)=\det(M_x^{(4)}+tM_{x-1}^{(4)})
 =C_0+C_1t+C_2t^2+C_3t^3+C_4t^4.                 \tag{1.1}
\]

Here \(x=n+u\).  Exact integer arithmetic proves the following statements
for every integer \(4\le n\le100\):

\[
 C_j\in\mathbb Z_{>0}[u]\qquad(0\le j\le4),       \tag{1.2}
\]

\[
 \Delta_2:=C_3C_2-C_4C_1\in\mathbb Z_{>0}[u],    \tag{1.3}
\]

\[
 \Delta_3:=C_3C_2C_1-C_4C_1^2-C_3^2C_0
 \in\mathbb Z_{>0}[u].                           \tag{1.4}
\]

The same computation finds the coefficientwise forward recurrence

\[
 \boxed{C_j^{(n)}(u)-C_j^{(n-1)}(u)
 \in\mathbb Z_{>0}[u]}                           \tag{1.5}
\]

for every \(5\le n\le100\) and \(0\le j\le4\).  This is a useful candidate
for induction, but (1.2)--(1.5) are finite exact evidence, not an all-\(n\)
proof.  In particular, no recurrence formula with a proved positive
remainder has yet been derived.

## 2. They are literally Hurwitz minors

The two nontrivial leading Hurwitz determinants of (1.1) are

\[
 \Delta_2=det\begin{pmatrix}C_3&C_1\\C_4&C_2\end{pmatrix},    \tag{2.1}
\]

\[
 \Delta_3=det\begin{pmatrix}
 C_3&C_1&0\\
 C_4&C_2&C_0\\
 0&C_3&C_1
 \end{pmatrix}.                                                \tag{2.2}
\]

Together with \(C_j>0\), their positivity is exactly the quartic
Routh--Hurwitz criterion.  Thus (1.2)--(1.4) say more than positivity at the
target ratio \(t=33/26\): throughout the checked range, every zero of the
whole adjacent pencil lies in the open left half-plane.

## 3. Even/odd resultant identity

Split (1.1) into its even and odd parts,

\[
 E(y)=C_0+C_2y+C_4y^2,\qquad O(y)=C_1+C_3y.       \tag{3.1}
\]

The first degree-reduction step and the Sylvester determinant give the exact identities

\[
 C_3E(y)-C_4yO(y)=C_3C_0+\Delta_2y,               \tag{3.2}
\]

\[
 \boxed{\operatorname{Res}_y(E,O)=-\Delta_3.}     \tag{3.3}
\]

Hence the two mysterious positive expressions are precisely the first
subresultant coefficient and the resultant in the Hermite--Biehler Euclidean
algorithm.  This supplies a concrete algebraic mechanism for the observed
half-plane stability.  A proof can target sign preservation in this
two-step subresultant sequence instead of expanding the original determinant.

## 4. The compound identity

Assume \(C_0=\det M_x^{(4)}\ne0\), and let
\(\lambda_1,\ldots,\lambda_4\) be the generalized eigenvalues of the pair
\((M_{x-1}^{(4)},M_x^{(4)})\), counted with algebraic multiplicity.  If
\(e_j=e_j(\lambda_1,\ldots,\lambda_4)\), then

\[
 C_j=C_0e_j.                                      \tag{4.1}
\]

The dual Jacobi--Trudi formula now yields

\[
\begin{split}
 \Delta_2
 &=C_0^2(e_3e_2-e_4e_1)\\
 &=\boxed{C_0^2s_{(2,2,1)}(\lambda_1,\ldots,\lambda_4)},       \tag{4.2}
\end{split}
\]

and

\[
\begin{split}
 \Delta_3
 &=C_0^3(e_1e_2e_3-e_1^2e_4-e_3^2)\\
 &=\boxed{C_0^3s_{(3,2,1)}(\lambda_1,\ldots,\lambda_4)}.       \tag{4.3}
\end{split}
\]

Thus the Hurwitz quantities really are higher compound invariants: they are
the characters of the Schur functors indexed by \((2,2,1)\) and
\((3,2,1)\), evaluated on the adjacent Christoffel operator
\((M_x^{(4)})^{-1}M_{x-1}^{(4)}\).  Equations (4.2)--(4.3) are the precise
replacement for a vague search for a larger determinant.

They are not, by themselves, positivity proofs.  The generalized eigenvalues
are already nonreal at \(n=x=6\), so ordinary Schur positivity on positive
variables is unavailable.  What must be proved is Schur positivity for this
special dissipative Jacobi operator, or equivalently positivity of the
subresultant chain (3.2)--(3.3).

## 5. Is there a Hankel minor or a square sum?

Equations (2.1)--(2.2) make \(\Delta_2,\Delta_3\) minors of the Hurwitz
matrix, while (3.3) makes \(\Delta_3\) a Sylvester determinant and
(4.2)--(4.3) make both Schur compounds.  No identity as a single larger
Hankel moment minor has been found.  Such an identity cannot follow merely
from a positive generalized spectrum, since that spectrum is nonreal.

Nor is a useful sum-of-squares representation currently known.  The exact
coefficient positivity in \(u\) is stronger computational information than
pointwise positivity on \(u\ge0\), but it does not identify a uniform square
decomposition in \(n\).  The most concrete next targets are therefore:

1. derive the subresultant sequence directly from the specialized Pearson
   recurrence and prove its two signs;
2. construct a positive two-by-two block Lyapunov metric for the finite
   Jacobi compression (the scalar conditions \(\beta_j<0,\alpha_j<x\) are
   false by the exact counterexamples in Note 1974); or
3. turn the observed forward differences (1.5) into an exact positive-basis
   recurrence in \(n\).

Any one of these would prove the quartic mixed cone without reviving the
false two-dimensional \((u,v)\) cone.
