# Note 2073. The fixed-rank derivative module does not force a flat normal line

## 1. The canonical finite-dimensional connection

Let (F\in\overline{\mathbf Q}[X_1,\ldots,X_n]), and put

\[
 V_F=\operatorname{span}_{\overline{\mathbf Q}}
 \{D^\alpha F:\alpha\in\mathbf N^n\}.                 \tag{1.1}
\]

This space is finite-dimensional because differentiation lowers degree.  For
the labels (k_j) of Note 2072, let (A_j=D_{k_j}|_{V_F}).  The (A_j) are
commuting nilpotent endomorphisms, so

\[
 \nabla=d-\sum_j A_j\,d\log f_j                         \tag{1.2}
\]

is a flat regular-singular connection on the trivial bundle
(E=\mathcal O\otimes V_F).  A multivalued horizontal section is

\[
 s(t)=\exp\!\left(\sum_j\log(f_j(t))A_j\right)F.        \tag{1.3}
\]

At the designated cusp (\lambda_j), untwisting by
(\exp(-\log(f_j)A_j)) leaves the normalized limit (F), since
(f_\ell(\lambda_j)=1) for (\ell\ne j).  Thus the finite derivative module
really does put every repeated normalized boundary vector into one fixed-rank
flat bundle.

## 2. Its second fundamental form is exactly the missing derivative

Let (L=\mathcal O F\subset E).  Its second fundamental form is

\[
 \beta_L(F)=-\sum_j\overline{D_{k_j}F}\,d\log f_j
 \quad\in (E/L)\otimes\Omega^1(\log S),                \tag{2.1}
\]

and therefore

\[
 \operatorname {Res}_{\lambda_j}\beta_L(F)
       =-\overline{D_{k_j}F}.                           \tag{2.2}
\]

Consequently (L) is horizontal exactly when every
(D_{k_j}F\in\overline{\mathbf Q}F).  Degree drop then says this is equivalent
to (D_{k_j}F=0) for every (j).  Hence flatness of the repeated-limit line
is not a consequence of the construction: it is precisely the desired
directional-invariance conclusion.

## 3. An arbitrary-cusp countermodel

Take (F=X), (V_F=\langle X,1\rangle), and let every label be (k_j=1).
Then (D(X)=1,D(1)=0), and the Note 2072 interpolation works for arbitrarily
many cusps.  All Deligne-normalized cusp limits are the same vector (X), but

\[
 \beta_L(X)=-\bar 1\sum_jd\log f_j,
 \qquad
 \operatorname {Res}_{\lambda_j}\beta_L(X)=-\bar1\ne0. \tag{3.1}
\]

Thus repeated boundary values, fixed rank, commuting nilpotent monodromy, and
regular singularity do not force the line they span to be flat.

## 4. Parabolic degree does not repair the implication

Here (E\simeq\mathcal O_{\mathbf P^1}^{\dim V_F}) and
(L\simeq\mathcal O_{\mathbf P^1}).  Nilpotent residues give zero Deligne
parabolic weights, so both ordinary and parabolic degree of (L) remain zero
as the number of cusps grows.  But

\[
 \beta_L\in\operatorname {Hom}(L,E/L)\otimes
 \Omega^1_{\mathbf P^1}(\log S),
 \qquad \deg\Omega^1(\log S)=|S|-2.                  \tag{4.1}
\]

Adding cusps enlarges, rather than shrinks, the space in which the second
fundamental form may live.  The global residue relation is paid for by the
additional zeros of the interpolation polynomials and by infinity.  Simpson
stability cannot be invoked on (L): stability tests flat or Higgs-invariant
subbundles, while invariance of (L) is exactly what is missing.  Passing to
the semisimplification also erases the nilpotent extension data containing
the derivatives.

## 5. Consequence for the route

The multicusp construction remains useful, but the proposed intermediate
principle

\[
 \text{same normalized vector at many cusps}
 \Longrightarrow \text{horizontal normal line}        \tag{5.1}
\]

is false.  A successful refinement must add a genuinely first-order marked
condition that identifies or annihilates the residues in (2.2).  This is the
same normal-residue datum isolated by Notes 2069--2071, now exhibited inside
the most economical fixed-rank connection.

