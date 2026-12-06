# Full companion determinants factor and cannot realize the Padé boundary attachment

## Status

- **THEOREM:** transporting every row of a three-channel algebraic Padé frame
  by the full framed companion power multiplies every maximal determinant by
  the complete determinant factor `det(C)^T`.
- **THEOREM:** transporting only the rank-two Airy quotient multiplies every
  quotient determinant by `det(C)^T` and leaves no boundary residual row.
- **NO-GO:** an exterior-product or scalar tensor attachment necessarily
  recombines the two Airy slopes.  The Padé packet can enter the receiver
  only through a filtered Fitting/colon map that retains the marked boundary
  quotient.
- **CONSEQUENCE:** the remaining global theorem is a genuine filtered chain
  map, not a missing determinant identity.

## 1. Full framed transport

Let `V` be the rank-three framed module and let

\[
 \widehat C=
 \begin{pmatrix}
 1&1&0\\
 0&0&1\\
 0&-\delta&\tau
 \end{pmatrix},
 \qquad
 \det\widehat C=\det C=\delta.                          \tag{1.1}
\]

For any algebraic three-row frame `M` (in particular the three-channel
Padé/Plücker frame), transporting every row by `\widehat C^T` gives

\[
 M_T=M\widehat C^T,
 \qquad
 \det M_T=\det M\,\delta^T.                             \tag{1.2}
\]

This is the exterior-power identity
`det(M g)=det(M)det(g)`; no choice of basis or analytic approximation is
involved.

At the selected ordinary place, `v_p(delta)=1` in `q`-normalized units, so
(1.2) charges

\[
 T\,v_p(\delta)=T\left(\frac13+\frac23\right)        \tag{1.3}
\]

and recombines the two Airy slopes.  The complex purity bound has exactly
the same total weight `T/2` only after the first layer is separately
identified; the full determinant itself carries no filtered surplus.

## 2. Quotient-only transport

Let `\overline M` be a two-row Airy quotient frame and transport it by the
rank-two companion `C^T`.  Then

\[
 \det(\overline M C^T)=\det(\overline M)\det(C)^T.        \tag{2.1}
\]

This preserves the high quotient numerically, but the marked boundary row
and its Yoneda extension have disappeared.  Appending the boundary row
afterwards gives a block product of the form

\[
 \det(C)^T\times (\text{boundary residual}),              \tag{2.2}
\]

which is again a split/exterior tensor determinant.  Its first Fitting ideal
does not record the primitive upper-right extension entry.

## 3. Plücker packet does not evade the factor

The algebraic packet of Note 842 has entries

\[
 G_{k,\ell}=\det(A_k,B_k,B_\ell).                         \tag{3.1}
\]

Replacing the three rows by their full companion transports gives

\[
 G_{k,\ell}^{(T)}
 =G_{k,\ell}\,\delta^T.                                  \tag{3.2}
\]

Replacing only the two `B` rows gives a rank-two determinant with the same
factor `delta^T`, while the `A` row no longer has the correct transformed
period identity.  Hence neither obvious placement of `C^T` produces a
filtered `p^q mu` receiver.

## 4. Exact remaining map

The desired global attachment must be a morphism of filtered complexes

\[
\begin{array}{ccc}
\text{Padé/Hermite complex} &\longrightarrow&
 \text{marked framed companion complex}\\
\downarrow &&\downarrow\\
\text{Plücker boundary line} &\longrightarrow&
 \text{Cartan/Fitting quotient},
\end{array}                                                \tag{4.1}
\]

whose associated graded has:

1. the first quotient `J_T` identified with the marked Cartan/Dwork layer;
2. the second quotient `D_TJ_T^{-1}` retained as the high Airy layer; and
3. the boundary map landing in the Plücker packet rather than in the full
   determinant line.

The map cannot be replaced by a scalar equality of determinants because
(1.2)--(3.2) prove that every such equality forgets exactly the filtration
needed for the Schanuel contradiction.

