# A three-channel Padé frame gives a primitive boundary--Airy input minor

## Status

- **THEOREM:** with one less boundary order than Note 837, there is an
  explicit three-channel family whose base-point boundary/Airy matrix has
  determinant `-1`.
- **THEOREM:** the first channel is a unit algebraic residual parameter and
  the other two channels are a primitive Airy basis; all three have defect
  order `m` and boundary order `2L-m-1`.
- **THEOREM:** the algebraic residual and the actual marked period satisfy an
  exact identity. At the selected exponential point this gives small values,
  but not an equality of algebraic and period ideals or small algebraic jets.
- **THEOREM:** for fixed `m`, the frame has clearing height
  `L log L+O_m(L)`. Tensoring it with the Ferrers carrier and the companion
  power preserves nonvanishing and the two Smith layers.
- **BARRIER:** the Padé base `x=0` is not the generic selected complex circuit
  point. Derivatives of the algebraic residual contain unsuppressed
  derivatives of `y-e^x`, exactly as in Note 774.
- **OPEN:** use the cofactor/Hermite complex to cancel those residual-jet
  terms and promote the analytic small-period packet to a global algebraic
  Arakelov/Fitting section.

## 1. The `m+3` adjacent Padé basis

Fix `m` and `L>=m+2`, and put

\[
 N=2L-m-2.
\]

For `j=0,...,m+2`, set

\[
 u_j=L-j,\qquad v_j=N-u_j=L-m-2+j.                \tag{1.1}
\]

Use the adjacent Padé pairs `(P_(u_j),Q_(v_j))` of Note 837. Every pair has
degree at most `L` and

\[
 P_{u_j}-e^xQ_{v_j}=O(x^{N+1})
                    =O(x^{2L-m-1}).               \tag{1.2}
\]

For a divided-power polynomial with coefficients `A_k(u)`, form the row
functions

\[
 F_0(u)=1,\quad F_1(u)=A_1(u),\quad F_2(u)=A_2(u),            \tag{1.3}
\]

followed by the `m` Airy-defect rows

\[
 F_{r+3}(u)
 =-A_{r+3}(u)-2A_{r+2}(u)-A_{r+1}(u)+rA_r(u).      \tag{1.4}
\]

These have respective degrees `0,1,...,m+2` and nonzero leading
coefficients. Hence their evaluation matrix

\[
 M=(F_d(u_j))_{0\le d,j\le m+2}                  \tag{1.5}
\]

has the exact generalized-Vandermonde determinant

\[
 \det M=left(\prod_{d=0}^{m+2}c_d\right)
          \prod_{i<j}(u_j-u_i)\ne0.               \tag{1.6}
\]

## 2. Boundary channel plus two Airy channels

Solve three systems

\[
 Mc^{(0)}=e_0,\qquad Mc^{(1)}=e_1,
 \qquad Mc^{(2)}=e_2,                              \tag{2.1}
\]

and let `(P_i,Q_i)` be the corresponding Padé combinations. Their initial
data are exactly

\[
 (a_0,a_1,a_2)(P_0)=(1,0,0),
\quad(0,1,0),\quad(0,0,1),                         \tag{2.2}
\]

and every defect row below order `m` vanishes. For the circuit-tangent lift,
the base boundary/Airy coordinate matrix is therefore

\[
 \begin{pmatrix}
 1&0&0\\
 0&-1&-1\\
 0&-1&0
 \end{pmatrix},
 \qquad \det=-1.                                  \tag{2.3}
\]

Thus at the Padé expansion base, and at every finite residue disk reducing
to it, the first column is a saturated boundary channel and the last two are
a saturated Airy quotient basis. The local allocation required by Notes
807--811 is nonzero before any Frobenius iteration, with no column-order
ambiguity. This statement does not identify `x=0` with the selected generic
complex point.

## 3. Exact residual identity and its generic-point limitation

For the boundary channel define the algebraic function

\[
 \nu_L=P_0(x)-yQ_0(x).                             \tag{3.1}
\]

At the Padé base point `(x,y)=(0,1)`, equation (2.2) and the first two Padé
coefficient equations give

\[
 \nu_L(0,1)=0,
 \qquad d\nu_L=dx-dy.                              \tag{3.2}
\]

Hence `nu_L` is a genuine local algebraic parameter transverse to the
formal exponential graph at that normalization point. Put

\[
 \mu=ye^{-x}-1.
\]

The boundary period of the same marked section satisfies the exact identity

\[
 \boxed{
 y(e^{-x}P_0-Q_0)=\nu_L+P_0\mu.}                  \tag{3.3}
\]

The left side is a genuine marked *period* row and has Padé-small derivatives
as a function of `x` on every fixed bounded complex set. At the selected
minimal-circuit point one has `mu=0`, so (3.3) gives the useful value identity

\[
 \nu_L(p)=y(p)(e^{-x(p)}P_0(x(p))-Q_0(x(p))).       \tag{3.4}
\]

It does **not** give equality of ideals or small algebraic jets there. Indeed

\[
 d\nu_L=d\bigl(y(e^{-x}P_0-Q_0)\bigr)-P_0\,d\mu
 \quad\text{at }\mu=0,                             \tag{3.5}
\]

and `d mu` has full circuit rank at the generic selected point. The first
term is Padé-small; the second is not. Genericity forbids a nonzero fixed
algebraic function from vanishing, or being exactly flat, at that point
(Note 774). Therefore the cofactor/Hermite determinant must cancel the
`d mu` terms before a product formula can be applied.

## 4. Height and tensor allocation

The determinant argument of Note 837 applies with `m+3` fixed basis
vectors. Multiplication by

\[
 (N)_{\underline L}\,|\det((N)_{\underline{m+2}}M)|          \tag{4.1}
\]

clears all divided-power coefficients, and for fixed `m` its logarithm is

\[
 L\log L+O_m(L).                                  \tag{4.2}
\]

At the chosen finite residue disk, tensor (2.3) with any Ferrers/Hermite
carrier of Note 807 and with the companion power of Note 838. The first
factor has determinant `-1`, the Ferrers factor has its explicit nonzero
confluent Vandermonde, and the local analytic comparison is unimodular by
Note 808. Consequently the localized input minor is nonzero and its two
Airy Fitting layers are unchanged up to the already listed fixed ideals.
This is local Fitting evidence, not yet a global algebraic small-jet minor.

## 5. Remaining global issue

Equation (2.3) closes the finite-place same-coefficient input problem, and
(3.3) supplies the correct complex period row. What remains is stronger than
merely evaluating the displayed algebraic function: one must form a global
cofactor/Hermite minor in which the full-rank residual jets in (3.5) cancel,
leaving the Padé-small period jets as an algebraic section in the sense of
Note 774. Once that globalization has comparison distortion
`O_m(L log L)+o(T)`, Note 839 makes the inequality strict.
