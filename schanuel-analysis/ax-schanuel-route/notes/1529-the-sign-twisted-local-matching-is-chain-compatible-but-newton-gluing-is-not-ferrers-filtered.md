# Note 1529. The sign-twisted local matching is chain-compatible but Newton gluing is not Ferrers-filtered

## 1. The corrected pair of local channels

Fix a nonzero fibre \(s\), a reflection orbit \(k\leftrightarrow s-k\),
and a target block

\[
 A_m=\mathbf F_p[N]/(N^m),\qquad m\ge r+1.
\]

Let \(A_{m+1}\) be its one-layer thickening and let

\[
 T_m:{\cal K}_{m+1}\longrightarrow{\cal K}_m\otimes\chi
                                                               \tag{1.1}
\]

be the reflection-equivariant form of Note 1524's odd boundary map.  Here
\(\chi\) is the reflection sign representation.  Put

\[
\begin{aligned}
 F_r&=L^-Q^{r-1}\quad\hbox{in }{\cal K}_m,\\
 G_r&=T_m(L^+Q^r)=-L^+Q^{r-1}
       \quad\hbox{in }{\cal K}_m\otimes\chi.            \tag{1.2}
\end{aligned}
\]

Both maps are now chain-compatible.  Equivariantly they have the same row
character \((-1)^r\); physically, \(G_r\) lands in the opposite reflection
eigenspace because of the twist \(\chi\).

Put \(j=m-r\ge1\), and write

\[
 a_j=[N^j]L_k(N),\qquad
 b_j=[N^j]L_{s-k}(-N).
\]

The two target endpoint coefficients are, up to nonzero signs,

\[
 [N^{m-1}]F_r\sim a_j-b_j,\qquad
 [N^{m-1}]G_r\sim a_j+b_j.                             \tag{1.3}
\]

Since \(p\) is odd, simultaneous vanishing in (1.3) would give
\(a_j=b_j=0\).  Every positive coefficient of \(L_u\) is nonzero when
\(u\ne0\), and \(s>0\) ensures that \(k,s-k\) are not both zero.
Therefore:

### Proposition 1.1 (chain-compatible twisted complementarity)

For every \(s>0\), every orbit \(k\leftrightarrow s-k\), and every
\(1\le r<m\), at least one of the two chain-level endpoints \(F_r,G_r\)
is nonzero.

At a boundary orbit \(0\leftrightarrow s\), both are nonzero.  At a fixed
node \(2k=s\), exactly one is nonzero: \(F_r\) for odd \(j\), and \(G_r\)
for even \(j\).  Thus the sign twist removes the fixed-node obstruction
of Notes 1521 and 1526 rather than trying to contradict it.

## 2. Hall capacity survives the parity flip

Let \(H_{D,T}^{+}\) and \(H_{D,T}^{-}\) be the physical reflection
eigenspaces of the high Ferrers quotient.  Notes 1520 and 1523 prove

\[
 \dim H_{D,T}^{\pm}\ge\left\lceil {R\over2}\right\rceil \tag{2.1}
\]

already in a central band whose local lengths satisfy \(m\ge R+1\).
Among \(1,\ldots,R\), either reflection character occurs at most
\(\lceil R/2\rceil\) times.  Replacing every direct channel by its
\(\chi\)-twisted channel merely exchanges the two physical target
eigenspaces.  Hence (2.1) still proves Hall's numerical inequalities.

The one-layer thickening is exactly sufficient locally.  The endpoint in
\(G_r\) comes from degree

\[
             (m-r)+r=m
\]

of \(A_{m+1}\), its top surviving degree, and \(T_m\) lowers it to degree
\(m-1\) in \(A_m\).  No \(D+2\) thickening is required for this twisted
version.

Note 1520 also removes the only fibre on which \(1/s\) and the endpoint
argument fail: for \(D\ge7\), the high window contains no \(s=0\)
coordinate.  Thus nonzero fibres, fixed nodes, local depth, and unweighted
opposite-parity Hall capacity all pass.

## 3. Algebraic Newton gluing exists

On a fixed nonzero fibre, Hermite CRT glues the nodewise maps \(T_m\).
The node differences and \(1/s\) are units in

\[
                         A_D=\mathbf Z[1/D!].
\]

Newton interpolation in \(S\) then glues the nonzero fibre maps.  If the
full degree-\(D+1\) algebra is used, its new fibre \(s=D+1\) is discarded;
separating it from the old nonzero fibres uses differences
\(D+1-s\le D\).  Equivalently one may use only the old-fibre one-layer
thickening.  Therefore the sign-twisted chain map exists globally as an
unfiltered \(A_D\)-linear map and introduces no large-prime denominator.

This is not yet a map of the high Ferrers filtration.

## 4. Local \(N\)-degree is not global Ferrers \(K\)-degree

The boundary map lowers the local nilpotent order at every node.  After
Hermite CRT, it can raise the degree of the unique global polynomial
representative almost to the top of the fibre.

The smallest example is the fibre \(s=1\).  Take target multiplicity
\(m=2\), source multiplicity \(m+1=3\), and \(f(K)=K^2\).  The local
boundary data are

\[
 B_0f=N\quad\text{at }K=0+N,\qquad
 B_1f=2+N\quad\text{at }K=1+N.                         \tag{4.1}
\]

Their unique target representative modulo \(K^2(K-1)^2\) is

\[
                         -2K^3+3K^2+K.                 \tag{4.2}
\]

Thus the glued boundary sends a degree-two input to a degree-three
output.  It is not of Ferrers degree \(-1\), or even degree zero.

The defect grows with \(m\).  For arbitrary target multiplicity \(m\),
the representative \(g_m\) of the same local data is characterized by

\[
 g_m\equiv K\pmod {K^m},\qquad
 g_m\equiv K+1\pmod {(K-1)^m}.                         \tag{4.3}
\]

Writing \(g_m=K+K^mh_m\), one obtains

\[
 h_m(K)=\sum_{\ell=0}^{m-1}
 (-1)^\ell {m+\ell-1\choose\ell}(K-1)^\ell,            \tag{4.4}
\]

the inverse of \(K^m\) modulo \((K-1)^m\).  Hence

\[
 \deg g_m=2m-1,\qquad
 [K^{2m-1}]g_m=(-1)^{m-1}{2m-2\choose m-1}\ne0
 \quad\text{over }\mathbf Q\quad(m\ge2).                \tag{4.5}
\]

A fixed degree-two input can therefore acquire the maximum possible
target degree.  The \(D+1\) thickening controls local multiplicity but
does not give a bounded shift for the global total-degree/Ferrers
filtration.

## 5. Why the Hall theorem cannot yet be promoted

The right vertices counted in Notes 1520 and 1523 are global monomial
slots \(K^qS^v\) in the high quotient.  Proposition 1.1 concerns local
Hermite-node endpoints.  Equations (4.1)--(4.5) show that the CRT
transition between these two descriptions is not filtered in the
direction required for a chain map of high quotients.

Consequently:

1. the local twisted support graph has genuine chain-compatible edges;
2. the global unweighted Ferrers graph has enough slots of both physical
   parities;
3. but there is no proved incidence map identifying those local edges
   with the counted high slots.

Even if one ignores filtration and projects the glued rows to the high
quotient, their weighted maximal minors may cancel.  This is the same
non-coordinate Newton issue detected by Note 1519: full rank can hold
prime by prime although no fixed coordinate minor works.  Hall support
does not prevent a matrix with complete support from having zero
determinant.

The exact remaining theorem would be the following invariant statement.
Let \(P_H\) denote projection to the high Ferrers quotient and let
\(\varepsilon_r=(-1)^r\).  Prove, for every \(D<p<T\), that the rows

\[
 \Phi_r=
 \left(
 P_{H^{\varepsilon_r}}(L^-Q^{r-1}),\
 P_{H^{-\varepsilon_r}}\bigl(T_m(L^+Q^r)\bigr)
 \right),
 \qquad1\le r\le m_p,                                  \tag{5.1}
\]

have rank \(m_p\), and are transverse to the remaining undivided rows.
For an integral all-prime result, the corresponding maximal Fitting ideal
after forced row saturation must be the unit ideal over \(A_D\).

Neither parity capacity nor local complementarity proves (5.1).  A proof
needs a filtered replacement for the dense CRT boundary, or a
non-coordinate Smith/Fitting argument controlling the projection despite
the degree growth (4.5).  Note 1522 supplies finite evidence for the
second possibility through \(D=14\), but no uniform height-controlled
Bezout frame is known.

## 6. Status

The sign-twisted branch is the first reflected rescue that is genuinely
compatible with the \(D_1,D_2\) chain differential:

* fixed nodes and all nonzero fibres are locally resolved;
* the opposite-parity Hall counts are sufficient;
* one \(D+1\) local thickening preserves the desired endpoint;
* Hermite/Newton gluing is integral over \(A_D\).

It does not yet yield a global high-Ferrers matching theorem because the
glued boundary map is not Ferrers-filtered.  Formula (4.5) is the precise
obstruction, and rank statement (5.1) is the precise remaining gap.

tools/check-sign-twisted-ferrers-matching-gap.py verifies the shifted local
endpoint complementarity, the opposite-parity central-band capacities,
the one-layer depth, and the global degree-growth formula (4.3)--(4.5).
