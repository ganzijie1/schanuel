# Note 2190. The quadratic Cayley commutator is an exact derivative-Hankel row

## 1. A common-lcm Cayley packet

Fix a terminal odd cutoff and let (L) be its odd lcm.  For every
(N) below that terminal cutoff define

\[
 U_{i,N}(X_i)=2\sum_{r=0}^{N-1}{L\over2r+1}X_i^{2r+1}
 \in\mathbf Z[X_i].                                   \tag{1.1}
\]

Work in the Weyl--Cayley algebra with commuting (X_i) and multiplication
operators (H_i), normalized by

\[
 \delta_iX_i:=[X_i,H_i]={1-X_i^2\over2},qquad
 [X_j,H_i]=0\ (j\ne i).                              \tag{1.2}
\]

The ordinary chain rule gives the exact endpoint identity

\[
 \boxed{
 \delta_iU_{i,N}
 =U_{i,N}'(X_i){1-X_i^2\over2}
 =L(1-X_i^{2N}).}                                    \tag{1.3}
\]

There is no remainder and no denominator beyond the already declared
common lcm (L).

## 2. Homogenized quadratic relation

Let (P\in\mathbf Q[Y_1,\ldots,Y_n]) have degree at most two, and clear
its fixed coefficient denominators once.  Its degree-two homogenization is

\[
 P^h(U,L)=L^2P(U_1/L,\ldots,U_n/L).                   \tag{2.1}
\]

For (v\in\mathbf Z^n), put

\[
 \delta_v=\sum_iv_i\delta_i,qquad
 R_N=(U_{1,N}/L,\ldots,U_{n,N}/L).                   \tag{2.2}
\]

Since

\[
 {\partial P^h\over\partial U_i}=L P_i(R_N),          \tag{2.3}
\]

equation (1.3) gives

\[
 \boxed{
 \delta_vP^h(U_N,L)
 =L^2G_N,qquad
 G_N=\sum_iv_i(1-X_i^{2N})P_i(R_N).}                 \tag{2.4}
\]

The displayed factor (L^2) is an identity in the analytically normalized
coordinates (R_N=U_N/L).  It is **not** an (L^2) coefficient-content
statement: (P_i(R_N)) has one denominator (L).  After expansion in the
integral polynomials (U_N), the universal content is only one copy of
(L), exactly as in Note 2165.

Taking an adjacent cutoff difference preserves that one-copy divisor:

\[
 \boxed{
 \delta_vP^h(U_N,L)-\delta_vP^h(U_{N+1},L)
 =L^2(G_N-G_{N+1}).}                                 \tag{2.5}
\]

In generic quadratic examples its coefficient content is exactly (L) at
the last cutoffs, so no second rowwise copy may be claimed.  This is the
desired same-row identity, but it leaves one homogenization-lcm copy to be
paid analytically or by a cross-column divisor.

## 3. Analytic form on an exponential eigenline

At an algebraic positive eigenvalue, write

\[
 x_i={b_i-1\over b_i+1},\qquad |x_i|<1,qquad
 L_i=2\operatorname {artanh}x_i.                     \tag{3.1}
\]

Then

\[
 R_{i,N}=L_i-T_{i,N},qquad
 T_{i,N}=2\sum_{r\ge N}{x_i^{2r+1}\over2r+1}.        \tag{3.2}
\]

Assume (P(L)=0).  Since (P) is quadratic, its gradient is affine and

\[
 P_i(R_N)=P_i(L)-\sum_jP_{ij}T_{j,N}.                 \tag{3.3}
\]

Substitution into (2.4) shows that (G_N-G_{N+1}) is a finite linear
combination of the following sequences:

\[
 x_i^{2N},\qquad
 {x_j^{2N+1}\over2N+1},\qquad
 x_i^{2N}{x_j^{2N+1}\over2N+1},\qquad
 x_i^{2N}T_{j,N+1}.                                  \tag{3.4}
\]

Every sequence in (3.4) is a moment sequence of a finite signed measure
supported in

\[
 [-\rho_*,\rho_*],qquad
 \rho_*:=\max_i|x_i|^2<1,                            \tag{3.5}
\]

after separating signs or passing to one parity class when necessary.
For positive (x_i), the measures live on ([0,\rho_*]).

The constant tangent value

\[
 \varepsilon=D_vP(L)                                 \tag{3.6}
\]

appears in (G_N), but cancels identically in the adjacent difference.
Thus (2.5) is simultaneously a positive-order Ferrers commutator row and
a decaying signed-moment row.

## 4. Nonvanishing and capacity

Suppose one coordinate (j_*) has strictly largest (|x_{j_*}|), and

\[
 (P''v)_{j_*}\ne0.                                   \tag{4.1}
\]

Then the continuous tail measure at the endpoint
(ho_*=|x_{j_*}|^2) has nonzero coefficient.  The signed-mixture
dominance argument of Note 2188 applies: after an ultrashift, the Hankel
determinant

\[
 \det(G_{n+i+j}-G_{n+i+j+1})_{0\le i,j<m}            \tag{4.2}
\]

is nonzero with controlled sign.

Rescaling (z=\rho_*u) in the shifted-Chebyshev estimate of Note 2189
gives

\[
 \boxed{
 \log|\det(4.2)|
 \le\{mn+m(m-1)\}\log\rho_*
      -(\log4)m^2+O(m\log m).}                       \tag{4.3}
\]

The arithmetic determinant has only the universal content (L^m).  Since
quadratic homogenization introduced (L^{2m}), one moving lcm copy remains
per row.  With terminal cutoff (2N+O(m)), the prime number theorem gives

\[
 \log L=2N+o(N+m).                                    \tag{4.4}
\]

It is tempting to combine this with (4.3) and require
(-\log\rho_*>2).  That is **not** an all-place criterion.  If
(x_i=a_i/c_i), evaluation of the integral polynomial at (x_i) requires
the base-denominator clearing (c_i^{2N+O(m)}), and

\[
 c_i^{2N}x_i^{2N}=a_i^{2N}.                           \tag{4.5}
\]

For (log2), (x=1/3): the apparent (9^{-N}) gain is erased exactly by
the (3^{2N}) clearing.  This is the scalar denominator no-go of Note
2151.  Passing to a Kummer root merely moves the same norm cost to finite
places and conjugate embeddings.

After complete base clearing, the filtered block is normalized to support
([0,1]); its remaining Archimedean gain is the capacity term
(-\log4\,m^2), while the unrecovered lcm copy has size (2mn+o(mn)).
On the ultrashift scale this is unfavorable.

If (P''\ne0), one can choose a rational (v) and, after a finite Kummer
powering that separates the Cayley radii, choose (j_*) so that (4.1)
holds.  If (P''=0), the relation is linear and belongs to the already
easier linear branch.

## 5. What QKHR now means

Equations (2.5) and (4.2) prove the **local same-row part of QKHR**.  They do
not close its all-place ledger.  After the two corrections above, the
quadratic block has exactly one unrecovered moving-lcm layer.  It must be
removed by one of:

1. a genuine cross-column/determinantal divisor in the nested image lattice;
2. the symmetric beta-resolvent Hankel amplification of Notes 2166--2168,
   whose strict margin already includes complete base and lcm clearing; or
3. a relation-specific tropical content theorem stronger than the universal
   rowwise divisor.

The remaining global task is to place these adjacent-difference rows and
their exponent columns inside the actual conjugate-tuple interpolation
matrix, then apply the nested completion of Notes 2186--2187.  The only
new index is

\[
 J={\Delta_{k+m}(A_\theta,A_H)\over\Delta_k(A_\theta)}. \tag{5.1}
\]

If one of items 1--3 removes the remaining layer and (log J=o(m^2)), the
capacity/Hankel bound forces the global algebraic determinant to vanish at
all large admissible orders.  Note 2184 then turns the infinite zero
sequence into tangent vanishing and the Ax--Schanuel/minimal-arity
contradiction.

Run

    python tools/check-note2190-quadratic-commutator-hankel.py
