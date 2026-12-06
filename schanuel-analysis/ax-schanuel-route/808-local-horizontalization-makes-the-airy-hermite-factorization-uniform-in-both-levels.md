# Local horizontalization makes the Airy--Hermite factorization uniform in both levels

## Status

- **THEOREM:** after shrinking the good Teichmueller residue disk once, the
  relative Airy connection admits a bounded integral horizontal frame and
  its Frobenius matrix is constant in that frame.
- **THEOREM:** the two-level return block factors as
  `K_N(a)=K_0(a)F_0^N`, where `K_0(a)` and its inverse have a fixed bounded
  integral model independent of `N`.
- **THEOREM:** multiplication by `K_0(a)` is unimodular on every truncated
  Hasse--Hermite jet module, uniformly in the jet order `T`.  Hence the
  actual local jet matrix has exactly the same Smith layers as the constant
  carrier of Note 807, up to one fixed comparison ideal.
- **OPEN:** prove that this local relative-Dwork jet map is the localization
  of the selected row/minor in the global algebraic Hermite complex.

## 1. Horizontalizing on a sufficiently small disk

Let `a_0` be the cyclic Teichmueller point of Note 806 and write

\[
 a=a_0+\varpi^m u,
 \qquad |u|\le1.                                            \tag{1.1}
\]

The relative rank-three connection matrix is overconvergent near `a_0`.
Choose `m` large enough that the usual coefficient recursion for

\[
 dG=-\Omega G,
 \qquad G(a_0)=I                                            \tag{1.2}
\]

converges on the disk and gives

\[
 G,G^{-1}\in GL_3(O\langle u\rangle),
 \qquad G\equiv I\pmod\varpi.                              \tag{1.3}
\]

This is elementary local `p`-adic ODE theory: after the rescaling (1.1),
the connection matrix acquires the factor `varpi^m`; choose `m` larger than
the fixed denominator growth in the recursion.  Only one fixed shrink is
used.

Let `A(a)` be the linearized residue-degree Frobenius.  Horizontality gives

\[
 d\bigl(G(a)^{-1}A(a)\sigma(G)(a)\bigr)=0.                  \tag{1.4}
\]

Therefore in the horizontal frame

\[
 A_0:=G^{-1}A\sigma(G)                                     \tag{1.5}
\]

is constant.  Its boundary block is a unit and its quotient block, denoted
`F_0`, has the two Airy slopes.

## 2. The framing carries all remaining variation

The declared return functional `ell` is not horizontal; that is the point
of Notes 799 and 803.  Transport it through `G` and form the consecutive
framed commutators in the horizontal frame.  Their descended quotient rows
have the form

\[
 R_N(a)=r(a)F_0^N,                                         \tag{2.1}
\]

up to the harmless boundary unit norm.  Here `r(a)` is analytic and
independent of `N`.  Stack two consecutive rows:

\[
 K_N(a)=
 \begin{pmatrix}R_N(a)\\R_{N+1}(a)\end{pmatrix}
 =K_0(a)F_0^N,
 \qquad
 K_0(a)=\begin{pmatrix}r(a)\\r(a)F_0\end{pmatrix}.          \tag{2.2}
\]

By the choice of `a_0`, `det K_0(a_0)!=0`.  Apply one constant left/right
change of basis over the local field to normalize `K_0(a_0)=I`; its
denominator is the fixed Krylov comparison ideal already charged in Note
806.  Shrinking (1.1) once more gives

\[
 \boxed{
 K_0(u),K_0(u)^{-1}\in GL_2(O\langle u\rangle),
 \qquad K_0(u)\equiv I\pmod\varpi.
 }                                                           \tag{2.3}
\]

All dependence on the growing Frobenius level is now confined to the
constant matrix `F_0^N`.

## 3. Multiplication on arbitrary Hasse jets is unimodular

For one centre, let

\[
 J^{<T}=O[u]/(u^T)
\]

in its divided/Hasse basis.  Multiplication by `K_0(u)` has block lower
triangular matrix

\[
 \mathcal T_T(K_0)=
 \begin{pmatrix}
 K_{0,0}&0&\cdots&0\\
 K_{0,1}&K_{0,0}&\ddots&\vdots\\
 \vdots&\ddots&\ddots&0\\
 K_{0,T-1}&\cdots&K_{0,1}&K_{0,0}
 \end{pmatrix},                                             \tag{3.1}
\]

where `K_0(u)=sum K_(0,j)u^j`.  Equation (2.3) implies

\[
 \mathcal T_T(K_0)\in GL_{2T}(O),
 \qquad
 \mathcal T_T(K_0)^{-1}=\mathcal T_T(K_0^{-1}).             \tag{3.2}
\]

There is no factorial denominator because the coordinate and jets are both
Hasse-normalized.  For several nodes with arbitrary multiplicities, take
the direct sum of (3.1) in the local Chinese-remainder coordinates of Note
807.  It remains unimodular for every Ferrers shape and every `T`.

Combining (2.2) with the Hermite evaluation map gives an exact factorization

\[
 \mathrm{Jet}_{\Gamma}(K_N)
 =\mathcal T_{\Gamma}(K_0)
   \bigl(H_\Gamma\otimes F_0^N\bigr),                       \tag{3.3}
\]

up to the fixed basis permutations and the fixed Krylov normalization.
Thus (5.1) of Note 807 is not merely an associated-graded identity locally:
it lifts through every finite Hasse order by an integral automorphism.

## 4. Uniform Smith consequence

At a pinned grid where the node differences are local units, both
`H_Gamma` and `T_Gamma(K_0)` are unimodular.  Hence the Smith multiset of
the local comparison is exactly the Smith multiset of `F_0^N`, repeated
`|Gamma|` times, modulo the one fixed initial comparison ideal:

\[
 \{N/3+O(1),2N/3+O(1)\}^{\times|\Gamma|}.                  \tag{4.1}
\]

Crucially, the `O(1)` is independent of both `N` and the Hermite order or
Ferrers size.  Derivatives of the varying Frobenius matrix cannot create a
hidden growing denominator: horizontalization moved all such variation
into the unimodular multiplier (3.1).

## 5. What remains global

The local analytic gauge in (1.3) need not be algebraic, but that is not an
obstruction to measuring the localization of an algebraic determinant: it
is an integral change of basis at the chosen place.  What is still missing
is the existence of the algebraic determinant to which it applies.

Concretely, construct a chain map from the global scale-dependent Hermite
complex to the marked relative exponential complex such that:

1. its boundary component is the selected residual line `y exp(-x)-1`;
2. after localization at `v` it becomes (3.3);
3. its kernel and cokernel are killed by a fixed ideal; and
4. the second Fitting quotient maps injectively to the selected circuit
   conormal quotient.

Once this map exists, Notes 806--808 already supply nonvanishing, sign,
Ferrers allocation, and the two local Smith layers.

## 6. Verdict

`PROVED`: local Airy variation and arbitrary Hermite order are uniformly
separable by a bounded integral gauge.

`PROVED`: the second `2N/3` Smith layer survives all local Hasse--Hermite
confluence without an `N`- or `T`-dependent comparison loss.

`OPEN`: global algebraic chain map to the actual same-circuit Hermite/Fitting
complex.
