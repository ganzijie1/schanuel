# The Padé-lift cokernel is the algebraic framed boundary line

## Status

- **THEOREM:** the three marked Padé lifts define a saturated rank-three
  algebraic submodule of the marked Airy module plus a trivial line; its
  rank-one cokernel has an explicit cofactor framing.
- **THEOREM:** the cofactor framing differs from the actual complex boundary
  period row by exactly the Padé remainder row, multiplied only by the
  inverse of the primitive three-channel frame.
- **THEOREM:** at the chosen finite residue fibre the same cofactor framing
  is the declared return row of the full algebraic companion model of Note
  844. Its consecutive Frobenius differences therefore stack to `C^T`.
- **CONSEQUENCE:** the local finite-jet version of `FIL-COMP_(L,T)` is now an
  explicit algebraic cokernel complex, rather than an abstract pushout.
- **OPEN:** place this cokernel complex over the full cofactor-etale grid
  while preserving the intrinsic determinant/Fitting quotient metric.
  Note 847 excludes the standard Katz coefficient comparison, while Note
  848 bypasses that comparison by metrizing the high quotient directly from
  this same return matrix.

## 1. The algebraic lift matrix

For the three channels `(P_i,Q_i)` of Note 841, put

\[
 S_L=
 \begin{pmatrix}
 P_0&P_1&P_2\\
 -(P_0''+P_0')&-(P_1''+P_1')&-(P_2''+P_2')\\
 -P_0'&-P_1'&-P_2'
 \end{pmatrix},
 \qquad Q=(Q_0,Q_1,Q_2).                           \tag{1.1}
\]

The columns of `S_L` are the marked circuit-tangent lifts. Add the trivial
boundary-cancellation coordinate and define

\[
 \boxed{
 \Sigma_L=
 \begin{pmatrix}S_L\\-yQ\end{pmatrix}:A^3\to A^4.}           \tag{1.2}
\]

At the Padé base and the chosen finite residue fibre,

\[
 S_L(0)=
 \begin{pmatrix}1&0&0\\0&-1&-1\\0&-1&0\end{pmatrix},
 \qquad\det S_L(0)=-1.                              \tag{1.3}
\]

Thus `Sigma_L` is a saturated rank-three inclusion on one fixed
neighbourhood, and its cokernel is a line.

## 2. Exact algebraic cofactor framing

Define the row

\[
 \boxed{
 \beta_L=\bigl(yQ\operatorname{adj}(S_L),\det S_L\bigr).}     \tag{2.1}
\]

The adjugate identity gives

\[
 \beta_L\Sigma_L
 =yQ\operatorname{adj}(S_L)S_L-(\det S_L)yQ=0.      \tag{2.2}
\]

Hence the exact complex

\[
 A^3\xrightarrow{\Sigma_L}A^4
 \xrightarrow{\beta_L}A                              \tag{2.3}
\]

realizes the algebraic cokernel boundary line wherever `det S_L` is a unit.
No exponential coefficient occurs in either map.

## 3. Exact comparison with the complex period row

The marked complex boundary period functional on `A^4` is

\[
 \lambda=(ye^{-x},0,0,1).                            \tag{3.1}
\]

By construction,

\[
 \lambda\Sigma_L
 =\bigl(y(e^{-x}P_i-Q_i)\bigr)_{i=0}^2=:\mathcal R_L.          \tag{3.2}
\]

Using `adj(S_L)S_L=(det S_L)I`, one obtains the stronger row identity

\[
 \boxed{
 \bigl((\det S_L)\lambda-\beta_L\bigr)_{1:3},S_L
 =(det S_L)\mathcal R_L.}                         \tag{3.3}
\]

Equivalently, wherever `S_L` is invertible,

\[
 (\det S_L)\lambda-\beta_L
 =\bigl((\det S_L)\mathcal R_LS_L^{-1},0\bigr).     \tag{3.4}
\]

Thus the algebraic cokernel framing is Padé-close, together with every
controlled jet, to the actual period framing. The Plücker packet of Note 842
is precisely the denominator-free minor form of (3.3).

## 4. Finite realization is the framed companion

At `(x,y)=(0,1)`, equations (1.3) and the boundary coefficient equations
give

\[
 (\det S_L)^{-1}\beta_L=(1,0,0,1).                 \tag{4.1}
\]

On the first three coordinates this is exactly the declared boundary return
`ell=(1,0,0)` of the full framed companion in Note 844; the fourth trivial
coordinate is Frobenius-fixed. Extend the companion by that trivial line:

\[
 \widehat\Phi_4=\widehat\Phi\oplus(1).              \tag{4.2}
\]

The trivial component cancels from every normalized return difference.
Consequently two consecutive differences of the cokernel framing, restricted
to the Airy quotient, stack to

\[
 C^T                                                   \tag{4.3}
\]

exactly, up to the fixed integral gauges of Notes 808 and 844. Hence the
same algebraic cokernel line has finite Smith layers `T/3,2T/3` and complex
Padé-small framing error.

## 5. What remains global

The local algebraic chain complex (2.3) now contains all three ingredients
that were formerly separate:

1. a primitive marked Yoneda return;
2. an algebraic companion block of weight `1/2`; and
3. an algebraic cokernel row Padé-close to the selected complex period.

The remaining task is descent over the complete cofactor-etale grid together
with the intrinsic quotient metric of Note 848. One must tensor (2.3) with
the Ferrers/Hermite carrier and use Note 773 to evaluate at bounded-conjugate
algebraic centres without replacing the Fitting quotient by a scalar
generator.  No Katz-to-companion comparison is now required: the return
matrix itself is the weight-matched source.  The unresolved estimate is that
this grid descent costs only `O_m(L log L)+o(T)`.
