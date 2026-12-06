# The logarithmic circuit is an A1 matrix factorization with a nonexact window functor

## 1. The parity cover is exactly the quadratic cone

For the amplitude coordinates

\[
 X=xy,\qquad Y=x/y,
\]

put `z=x`.  Then

\[
 z^2=XY.                                                   \tag{1}
\]

Thus the even/odd channel split used in Notes 1024 and 1341 is the standard
rank-two presentation over the quadratic-cone ring

\[
 S=\mathbf Q[X,Y,z]/(z^2-XY).                              \tag{2}
\]

The odd rank-one maximal Cohen--Macaulay module has the matrix
factorization

\[
 \Phi=\begin{pmatrix}z&X\\Y&z\end{pmatrix},\qquad
 \Psi=\begin{pmatrix}z&-X\\-Y&z\end{pmatrix},\qquad
 \Phi\Psi=\Psi\Phi=(z^2-XY)I_2.                           \tag{3}
\]

This is precisely the A1/Veronese factorization proved in root Note 63,
now identified with the current amplitude circuit rather than introduced as
an analogy.

Indeed

\[
 A=y(1+z),\qquad C=y^{-1}(1+z),
\]

so every face

\[
 F_{i,j}=A^iC^j=y^{i-j}(1+z)^{i+j}                         \tag{4}
\]

splits into the two parity channels of `(1+z)^(i+j)` over (2).  The sparse
cross and second-order circuit relations of Note 1343 are finite face-grid
forms of the two-periodic resolution (3).

## 2. The logarithmic pullback is formally flat

The Newton coordinates satisfy

\[
 X=\log(1+U),\qquad Y=\log(1+V).                           \tag{5}
\]

Because both logarithms have invertible linear term, (5) is an isomorphism
of complete local power-series rings

\[
 \mathbf Q[[X,Y]]\simeq\mathbf Q[[U,V]].                  \tag{6}
\]

Consequently the completed pullback of (3) remains exact.  There is no new
homology in the infinite formal circuit.  This independently confirms the
smooth-amplitude warning of Note 1345: the defect cannot be attributed to a
failure of the untruncated circuit resolution.

## 3. The finite Newton window is not an exact module functor

Let `tau_B` retain only monomials `U^aV^b` with `0<=a,b<B`.  The source
packets use `tau_B`, whereas the central observation retains selected
coefficients far beyond that box.  Crucially,

\[
 \tau_B(XP)\ne X\tau_B(P),\qquad
 \tau_B(YP)\ne Y\tau_B(P).                                \tag{7}
\]

The commutators are exactly the exit maps

\[
 [X,\tau_B]P=(1-\tau_B)(XP)=\partial_X(P),
 \quad
 [Y,\tau_B]P=\partial_Y(P).                               \tag{8}

Applying the finite window to the exact matrix factorization therefore does
not give a complex unless the commutator terms are adjoined.  Equations
(5)--(6) of Note 1351 are precisely those correction terms.

This also explains the failure in Note 1352.  Replacing the window by the
Artinian quotient `Q[U,V]/(U^B,V^B)` forces every exit in (8) to zero.  It
preserves the in-box matrix factorization but deletes the derived boundary
data, producing the wrong homology already at `L=1` and again at `L=5`.

## 4. Correct singularity-theoretic object

The appropriate object is not the coherent MCM module (3) alone.  It is the
filtered mapping cone

\[
 \operatorname {Cone}\bigl(
   \text{windowed A1 resolution}
   \longrightarrow
   \text{log-exit states on the two Ferrers boards}
 \bigr).                                                   \tag{9}
\]

Its finite-length homology is supported at the truncation boundary.  The
first amplitude carry is the relevant `H_1`, while Note 1351 fixes
`dim H_0-dim H_1` by the Euler number `K_L`.

This identifies the present missing theorem with the older
VERTEX-SATURATION target of Note 63 and the filtered/perverse warning of
Note 866, but with one important new ingredient: the correction maps (8)
are now explicit Cauchy logarithmic tails, and `L=6` supplies a strict
zero-homology test case.

## 5. Exactness target

The next uniform theorem can be stated without invoking undefined
singularity invariants:

> **WINDOWED A1 STRICTNESS.**  After adjoining the commutator maps (8), the
> filtered mapping cone (9) is quasi-isomorphic to the actual non-top central
> coefficient matrix, and its boundary differential admits a sign-controlled
> Ferrers matching.

The first clause would turn the proposed circuit model into a proof of the
kernel dimension.  The second would connect the surviving classes to the
Bernstein/Ferrers noncancellation mechanism of Note 1353.  Neither clause
is proved merely by the ordinary matrix factorization (3).

