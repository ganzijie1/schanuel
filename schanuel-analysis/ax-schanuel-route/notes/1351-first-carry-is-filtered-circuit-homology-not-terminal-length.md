# The first carry is filtered circuit homology, not terminal length

## 1. The exact Euler characteristic

Let `A_L^nt` be the terminal central matrix restricted to all amplitude
faces except `(L,L)`.  Put

\[
N_L=((L+1)^2-1)B^2,
\qquad G_L=C_L-\Delta_L,
\qquad K_L=B^2-\Delta_L.
\]

Then

\[
G_L=N_L+K_L.                                      \tag{1}
\]

If

\[
d_L=\dim\ker A_L^{nt},
\]

rank-nullity gives the exact identities

\[
\dim\operatorname{coker}A_L^{nt}=K_L+d_L,
\qquad
\dim H_0-\dim H_1=K_L,                            \tag{2}
\]

for the two-term complex `A_L^nt:C_nt -> R_L`.  Thus `K_L` is the Euler
characteristic, not the first carry.

Using the proved period-four surplus,

\[
K_{4m+r}=
\begin{cases}
53m^2+14m+1,&r=0,\\
5m^2,&r=1,\\
21m^2+26m+8,&r=2,\\
37m^2+62m+26,&r=3.
\end{cases}                                      \tag{3}
\]

For `L=5`, the modular profile `(K_5,d_5)=(5,3)` gives a specialized
non-top cokernel of dimension eight, exactly the repaired top prefix of
Note 1340; the repaired full minor is characteristic-zero nonzero, while
the equality `d_5=3` remains to be lifted.  For `L=6`,
`(K_6,d_6)=(55,0)`; all 8112 non-top columns are independent, and no carry
is needed despite the terminal-wall candidate space.

## 2. A concrete filtered circuit boundary

Let

\[
P_B=\mathbf Q[U,V]_{0\le a,b<B},
\quad X=\log(1+U),\quad Y=\log(1+V),
\]

and let `tau_B` project back to the `B x B` Newton box.  Define the exit
operators

\[
\partial_X(P)=(1-\tau_B)(XP),\qquad
\partial_Y(P)=(1-\tau_B)(YP),                    \tag{4}
\]

and similarly `partial_(X^2),partial_(Y^2)`.

The exact amplitude circuit relation

\[
F_{i,j+2}-2YF_{i,j+1}+Y^2F_{i,j}-F_{i-1,j+1}=0
\]

gives, after truncating source packets but not output rows,

\[
\begin{aligned}
&PF_{i,j+2}-2\tau_B(YP)F_{i,j+1}
 +\tau_B(Y^2P)F_{i,j}-PF_{i-1,j+1}\\
&\hspace{12mm}=2\partial_Y(P)F_{i,j+1}
              -\partial_{Y^2}(P)F_{i,j}.          \tag{5}
\end{aligned}
\]

There is a reflected `X` equation, and the prime bilinear circuit gives

\[
\tau_B(YP)F_{i+1,j}-\tau_B(XP)F_{i,j+1}
=-\partial_Y(P)F_{i+1,j}+\partial_X(P)F_{i,j+1}. \tag{6}
\]

Equations (5)--(6) are an explicit combinatorial presentation of the
boundary classes.  They show why the earlier-face image `U_L` is not fixed
by the terminal wall: it is the span, on the two central Ferrers boards, of
coupled `X`, `Y`, `X^2`, and `Y^2` exit tails from all legal earlier circuit
cells.

## 3. The proposed small homology model

Let `C_1(L)` be the direct sum of one copy of `P_B` for every legal circuit
relation (the bilinear relation and the two reflected second-order
relations) among non-top faces.  Let `E_L` be the selected endpoint-jet
space on the two parity Ferrers walls.  Define

\[
\partial_L:C_1(L)\longrightarrow E_L              \tag{7}
\]

by the right sides of (5)--(6), followed by restriction to the actual
central row window.  Then

\[
U_L=\operatorname{im}\partial_L,qquad
E_L/U_L=\operatorname{coker}\partial_L.           \tag{8}
\]

The structurally correct all-order target is that the mapping cone of the
truncated circuit presentation is quasi-isomorphic to the actual non-top
matrix.  Under this FILTERED CIRCUIT EXACTNESS statement,

\[
d_L=\dim H_1(A_L^{nt})
   =\dim\operatorname{coker}\partial_L,            \tag{9}
\]

with (2) fixing the accompanying `H_0` dimension.

Equation (9) is still conjectural as an all-`L` identification.  Equations
(1)--(6) are proved identities.  In particular, (5)--(6), not
`B-rho_L`, are the correct data from which a combinatorial matching must be
constructed.

## 4. Consequence of `L=6`

The exact modular full-column-rank certificate proves

\[
\operatorname{coker}\partial_6=0
\]

if filtered circuit exactness is used to identify (8)--(9).  Geometrically,
the two endpoint candidates of the old formula are both hit by coupled
earlier-face tails.  Any replacement formula must therefore compute the
rank of (7); no function only of `rho_L`, the wall heights, or the residue
class can be justified from current results.

## 5. Minimal checker

`tools/check-filtered-circuit-euler-ledger.py` verifies the period-four
formula (3), the exact dimension identity (1), and the known `(K_L,d_L)`
ledger through `L=6`.  It does not pretend to compute the boundary rank in
(7).
