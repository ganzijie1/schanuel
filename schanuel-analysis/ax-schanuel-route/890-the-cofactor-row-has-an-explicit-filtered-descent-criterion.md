# The cofactor row has an explicit filtered descent criterion

## Status

- **THEOREM:** the cofactor row of a rank-three bordered presentation has a
  functorial change-of-frame formula.
- **REDUCTION:** global descent of the boundary determinant section reduces to
  checking that the local frame changes are filtered-unimodular and that
  their determinant cocycle has bounded height.
- **TARGET:** verify these hypotheses for the cofactor-étale transition maps
  of the actual Dwork/Katz carrier.

## 1. Change of presentation

On a chart (U_i), write the bordered map as

\[
  \Sigma_i:A_i^3\longrightarrow A_i^4,
  \qquad \beta_i:A_i^4\longrightarrow A_i,
  \qquad \beta_i\Sigma_i=0.
\]

Assume the overlap change of frames is

\[
  \Sigma_j=H_{ij}\Sigma_iG_{ij},
  \qquad H_{ij}\in GL_4(A_{ij}),\quad
  G_{ij}\in GL_3(A_{ij}).                         \tag{1.1}
\]

The canonical cofactor row is the signed vector of the four maximal minors
of (Sigma).  Cauchy--Binet gives

\[
  \boxed{\beta_j
    =\det(H_{ij})\det(G_{ij})\,\beta_iH_{ij}^{-1}.}
                                                               \tag{1.2}
\]

Consequently the cokernel dual lines glue with transition scalar

\[
  u_{ij}=\det(H_{ij})\det(G_{ij}).                \tag{1.3}
\]

The cocycle identity for (H_{ij}) and (G_{ij}) implies
(u_{ij}u_{jk}=u_{ik}).  Thus no scalar generator of a Fitting ideal is
being chosen: the determinant section is the image of the canonical
cofactor section under the line-bundle descent data.

## 2. Filtered condition

Let the target (A_i^4) carry the boundary/Airy flag whose quotient is the
high companion line.  Suppose each (H_{ij}) is block upper triangular for
this flag and each (G_{ij}) is upper triangular for the ordered return
flag.  If their diagonal entries are units, then (1.2) preserves:

1. the unit Yoneda endpoint entry;
2. the first quotient (A/J_T); and
3. the high quotient (D_T/J_T) with its quotient norm.

The induced high-quotient transition is multiplication by a unit, so it
cannot add a term proportional to (T\log q).  A bounded-height estimate

\[
  \sum_{v\mid\infty}\log^+\|H_{ij}^{\pm1}\|_v
  +\sum_{v\mid\infty}\log^+\|G_{ij}^{\pm1}\|_v
  +h(u_{ij})=O_m(L\log L)                         \tag{2.1}
\]

is therefore sufficient for G1 and for the transition part of G3.

## 3. What is already global

The explicit formulas in Note 845 are rational-polynomial on the etale
open (det(S_L)\ne0).  Hence the only remaining overlap checks are:

- the cofactor carrier's frame changes are of the form (1.1);
- their matrices preserve the selected (B)-flag and ordered return flag;
- the determinants and inverses satisfy (2.1).

These are finite algebraic identities on the chosen bounded grid.  If they
hold, the local sections glue to a global section of the determinant line;
nonvanishing at the marked residue point then proves generic nonvanishing.

## 4. Limitation

Equation (1.2) alone does not prove the hypotheses for the Dwork carrier.
In particular, an arbitrary chart change can mix the high quotient into the
first quotient and destroy the (T/2) metric.  The filtered-upper-triangular
property is the precise remaining global check, not a cosmetic choice of
coordinates.

