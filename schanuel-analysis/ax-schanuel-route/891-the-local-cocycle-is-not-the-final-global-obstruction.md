# The cofactor line descends globally; the remaining issue is the filtered section

## Status

- **THEOREM:** on the single etale open where (det(S_L)) is invertible,
  the bordered cokernel line and its cofactor dual section are global
  algebraic objects; no additional Cech choice is needed merely to define
  them on the cofactor grid.
- **REDUCTION:** after pulling this line to the finite etale circuit cover,
  the remaining global problem is the construction of one section in the
  companion/Fitting extension whose boundary is the cofactor section.
- **OPEN:** prove that this section is primitive and retains the high
  quotient valuation and the (T/2) quotient norm simultaneously.

## 1. Global line on one etale open

Let (U_L) be the affine etale open in Note 845 on which
(det(S_L)in A_L^	imes).  The maps

\[
  A_L^3\xrightarrow{\Sigma_L}A_L^4
  \xrightarrow{\beta_L}A_L,
  \qquad \beta_L\Sigma_L=0,
\]

are defined over (A_L).  Since the last coordinate of (eta_L) is the
unit (det(S_L)), the cokernel

\[
  \mathcal L_L=\operatorname{coker}(\Sigma_L)
\]

is an invertible (A_L)-module and (eta_L) is a nowhere-vanishing
section of (mathcal L_L^\vee).  Pullback along the finite etale map
(	au:W^\circ\to U_L) therefore gives a globally defined line and section
on (W^\circ).  The bounded algebraic grid is a collection of points of
this same open; it does not require choosing a different Smith basis at each
point.

If another normalized cofactor chart is used, its frame change is covered by
the formula of Note 890.  Thus the only transition scalar is a unit whose
height is already part of the Padé frame budget.

## 2. The actual remaining extension

Let (E_{L,T}=A_L/(D_T I_L)) be the ideal-valued receiver and let

\[
  \bar\beta_{L,T}:A_L^4\longrightarrow E_{L,T}
\]

be the reduction of (eta_L).  The local maps of Note 884 give a filtered
complex, but (ar\beta_{L,T}) is still a map into a torsion module, not a
canonical nonzero scalar.  The required global object is a section

\[
  s_{L,T}\in\det(\mathcal F_{L,T})
\]

of a determinant line of a perfect filtered resolution (mathcal F_{L,T})
of this complex, satisfying

1. its boundary image is the cofactor section (eta_L);
2. its image in the high quotient is primitive with order (2T/3+O(L\log L));
3. its complex representative is the quotient-valued Padé row of Note 849.

The point is that (1)--(3) must be imposed before taking a generator of
(D_T/J_T).  Principalizing after the construction can add the full source
kernel height and destroy the margin.

## 3. Consequence for the distance estimate

The Cech/grid part of G1 is therefore no longer the main unknown: it is
resolved by the global presentation on (U_L), subject only to the filtered
unit check of Note 890.  The decisive theorem still has to build the global
filtered resolution (mathcal F_{L,T}) and its section (s_{L,T}).  Once
that exists, Note 888's product-formula inequality applies without an extra
overlap cost.

