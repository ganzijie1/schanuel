# The standard `A_2` braid relation restores unit pivots

## Status

- **THEOREM:** twisting one Picard--Lefschetz generator by `zeta_p` produces
  a cyclic block of Smith type `diag(1,(zeta_p-1)^2)`.
- **THEOREM / NO-GO:** the complete `B_3` Fox complex for the two generators
  is already exact modulo `zeta_p-1` at every odd prime.  Hence it is
  contractible over the complete cyclotomic DVR and retains no torsion.
- **CONSEQUENCE:** an isolated monodromy block cannot be counted without its
  braid relation.  The primitive Picard--Lefschetz pairing restores unit
  pivots exactly as the Airy second fundamental form did in Note 857.

## 1. Twisted Picard--Lefschetz representation

Use the standard integral braid matrices

\[
 T_1=\begin{pmatrix}1&1\\0&1\end{pmatrix},
 \qquad
 T_2=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.              \tag{1.1}
\]

They satisfy

\[
 T_1T_2T_1=T_2T_1T_2.                                    \tag{1.2}
\]

Let `zeta=zeta_p`, `delta=zeta-1`, and put `X=zeta T_1`,
`Y=zeta T_2`.  The scalar twist preserves (1.2).  For one generator,

\[
 X-I=\begin{pmatrix}\delta&\zeta\\0&\delta\end{pmatrix}. \tag{1.3}
\]

Thus

\[
 I_1(X-I)=O,
 \qquad \det(X-I)=\delta^2,                               \tag{1.4}
\]

and its cokernel is cyclic of length two.  This is the tempting primitive
Yoneda block.

## 2. Fox complex of the full braid relation

Present

\[
 B_3=\langle x,y\mid xyx=yxy\rangle
\]

with relator `r=xyx y^(-1)x^(-1)y^(-1)`.  Its Fox derivatives simplify to

\[
 r_x=1+xy-y,
 \qquad r_y=x-yx-1.                                      \tag{2.1}
\]

The twisted cochain complex is

\[
 0\to O^2\xrightarrow{D_0}O^4\xrightarrow{D_1}O^2\to0, \tag{2.2}
\]

where

\[
 D_0=\binom{X-I}{Y-I},
 \qquad
 D_1=(I+XY-Y\ \mid\ X-YX-I).                             \tag{2.3}
\]

The Fox identity gives `D_1D_0=0`.

## 3. Exact reduction modulo the cyclotomic uniformizer

Modulo `delta`, so that `zeta=1`,

\[
 \overline D_0=
 \begin{pmatrix}
 0&1\\0&0\\0&0\\-1&0
 \end{pmatrix},                                          \tag{3.1}
\]

and

\[
 \overline D_1=
 \begin{pmatrix}
 0&1&-1&0\\0&1&1&0
 \end{pmatrix}.                                          \tag{3.2}
\]

The minor of `D_0` on rows `1,4` has determinant `1`.  The minor of `D_1`
on columns `2,3` has determinant `2`.  For odd `p`, both are units.

Moreover

\[
 \operatorname {im}\overline D_0
 =\langle e_1,e_4\rangle
 =\ker\overline D_1,                                     \tag{3.3}
\]

because (3.2) forces the second and third coordinates to vanish when `2`
is invertible.  Therefore (2.2) is exact modulo `delta`.

Since (2.2) is a bounded complex of finite free modules over the complete
local DVR `O`, Nakayama/minimal-complex cancellation lifts the mod-`delta`
contraction.  Hence (2.2) is contractible over `O`.

## 4. Verdict and next carrier

The cyclic length-two block in (1.4) is killed by the unit pivots of the
second braid generator and the relation.  It cannot enter a product formula
as an isolated local divisor.

To retain odd-prime torsion, the primitive vanishing-cycle pairing itself
must have nonunit discriminant after all relations are included.  The
natural next object is the full `A_(p-1)` vanishing lattice, whose Cartan
matrix has determinant `p` and Smith form

\[
 \operatorname {diag}(1,\ldots,1,p).                      \tag{4.1}
\]

Unlike a single twisted `A_2` generator, (4.1) is a global lattice
discriminant.  It must still be coupled strictly to the exponential residual
and audited against its dual/archimedean lattice before it can count as
gain.

