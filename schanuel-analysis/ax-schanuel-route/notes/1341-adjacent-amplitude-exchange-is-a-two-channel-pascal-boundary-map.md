# Adjacent amplitude exchange is a two-channel Pascal boundary map

## 1. Exact successor identity

Use the Laurent--Birkhoff coordinates of Notes 1024 and 1334,

\[
 X=xy,\qquad Y=x/y,\qquad Z=XY=x^2.
\]

For amplitude degree `m`, put

\[
 E_m(Z)=\sum_{h\geq0}{m\choose 2h}Z^{-h},\qquad
 O_m(Z)=\sum_{h\geq0}{m\choose 2h+1}Z^{-h},
 \qquad V_m=\binom{E_m}{O_m}.                    \tag{1.1}
\]

Pascal's identity gives the exact two-channel recurrence

\[
 V_{m+1}=T(Z)V_m,\qquad
 T(Z)=\begin{pmatrix}1&Z^{-1}\\1&1\end{pmatrix},
 \qquad \det T(Z)=1-Z^{-1}.                     \tag{1.2}
\]

The parity symbol of amplitude face `(i,j)` is

\[
                         S_{ij}=X^iY^jV_{i+j}.   \tag{1.3}
\]

Consequently its two immediate successors satisfy

\[
 S_{i+1,j}=X\,T(Z)S_{ij},\qquad
 S_{i,j+1}=Y\,T(Z)S_{ij}.                       \tag{1.4}
\]

Thus the adjacent-face map required by the multilevel tower of Note 1340
is not an arbitrary large matrix.  Before the finite row restriction it is
one monomial shift followed by the fixed rank-two transfer (1.2).

## 2. The Laurent Smith form is explicit

Put `W=Z^{-1}`.  Two unit elementary operations give

\[
 \begin{pmatrix}1&W\\1&1\end{pmatrix}
 \longmapsto
 \begin{pmatrix}1&W\\0&1-W\end{pmatrix}
 \longmapsto
 \begin{pmatrix}1&0\\0&1-W\end{pmatrix}.         \tag{2.1}
\]

The first arrow subtracts the first row from the second; the second
subtracts `W` times the first column from the second.  Both operations are
unimodular already over `Z[W]`.  Over the PID `Q[W]`, (2.1) is therefore
the actual Smith normal form, with factors

\[
                              1,\qquad 1-W.       \tag{2.2}
\]

The second factor is the incidence operator of a directed diagonal chain.
This diagonalization is valid for the formal transfer with two independent
input channels.  An actual amplitude column, however, supplies the single
fixed vector `V_m=(E_m,O_m)`, not two freely changeable source columns.
Therefore (2.1) localizes the transfer but does **not** by itself say that
the allowed adjacent-face determinant is only a first difference.

### The actual adjacent-column Casoratian

The two allowed columns are `V_m` and `V_(m+1)=T V_m`.  Their channel
determinant is

\[
 \begin{aligned}
 E_mO_{m+1}-O_mE_{m+1}
 &=E_m(O_m+E_m)-O_m(E_m+WO_m)\\
 &=E_m^2-WO_m^2.                                  \tag{2.3}
 \end{aligned}
\]

If `t^2=W`, then

\[
 E_m+tO_m=(1+t)^m,\qquad E_m-tO_m=(1-t)^m,
\]

and hence

\[
 \boxed{E_mO_{m+1}-O_mE_{m+1}=(1-W)^m}.          \tag{2.4}
\]

Equivalently, the norm is multiplied by `1-W` at every Pascal step:

\[
 (E_m+WO_m)^2-W(O_m+E_m)^2
 =(1-W)(E_m^2-WO_m^2).                            \tag{2.5}
\]

Thus the genuine adjacent-face exterior minor is an `m`-th diagonal
difference.  On a finite diagonal interval it has an endpoint jet of width
at most `m`, not at most one.

## 3. Where a rank exchange can occur

Inside either parity board, multiplication by `Z^{-1}` shifts a coefficient
cell by `(-1,-1)`.  Therefore every interior cell on which both the cell and
its diagonal predecessor belong to the central Ferrers region is governed
by the same invertible triangular recurrence.  A failure of the naive
single-face packet can occur only where that diagonal shift crosses one of
the following boundaries:

1. a coordinate wall of the stepped central Ferrers region;
2. the terminal total-degree diagonal; or
3. the finite Newton-node wall `a=B-1` or `b=B-1`.

This is a localization statement, not yet a rank formula.  Formula (2.4)
shows that all remaining loss is endpoint homology of finite higher-
difference chains.  It is not legitimate to invert `(1-W)^m` after
restricting to a finite Ferrers window: its missing endpoint jets are
exactly the possible boundary kernel or cokernel.

## 4. Interpretation of the L=5 exchange

For `L=5`, the deficient face is `(5,4)`.  Its incoming adjacent transition
from `(5,3)` has degrees eight to nine and Casoratian `(1-W)^8`; its outgoing
transition to the replacement face `(5,5)` has degrees nine to ten and
Casoratian `(1-W)^9`.  The finite certificate of Note 1340 says that the
`(5,4)` packet has rank 118 rather than 121 after all earlier faces have
been removed.  In lex Newton coordinates its disposable suffix is

\[
                         (a,b)=(10,8),(10,9),(10,10).             \tag{3.1}
\]

These three cells lie on the Newton wall `a=B-1` and form one terminal
Ferrers suffix.  Replacing them by the next three cells of the `(5,5)`
prefix is therefore exactly an adjacent-face boundary exchange of (1.4),
not a scattered RREF accident.

Thus the three-dimensional defect belongs to the boundary comparison
between the incoming eighth-difference and outgoing ninth-difference
packets.  It need not consist of one class on each of three different
strings; several endpoint jets may lie on one diagonal chain.  Identifying
the three canonical endpoint classes in the earlier-face quotient is the
next finite symbolic audit.

The augmented RREF supplies an important warning about coordinates.  In
the original node basis, each of the three rejected columns has 4103
nonzero coordinates in the repaired basis and meets all 35 non-top
amplitude faces.  Thus the canonical strings are **not** visible as sparse
raw-node relations.  They can only be extracted after the facewise Newton
transform, the channel Smith transform (2.1), and the quotient by earlier
faces.  The suffix location (3.1) localizes the failed packet; it does not
make the untransformed dependence a two-face relation.

### A residue-class candidate for the first exchange (refuted at L=6)

Write `L=4m+r` and `Q_L=LB+rho_L`.  Note 1178 proves

\[
 \rho_L=7m+1,\ 7m+2,\ 7m+4,\ 7m+6
 \quad\hbox{for }r=0,1,2,3.                       \tag{4.1}
\]

The observed penultimate-face losses for `L=1,2,3,4,5` are

\[
                              2,1,0,0,3.          \tag{4.2}
\]

The terminal endpoint-width calculation suggests the candidate

\[
 d_L^{(1)}=
 \begin{cases}
 \max(m-1,0),&r=0,\\
 m+2,&r=1,\\
 m+1,&r=2,\\
 m,&r=3.
 \end{cases}                                      \tag{4.3}
\]

Equivalently, this is `B-rho_L` plus the parity offsets
`(-1,+1,0,-1)`.  Formula (4.3) matched the originally computed cases and
predicted losses `2,1,1` at `L=6,7,8`.  Note 1350 proves that the actual
`L=6` loss is zero, so (4.3) is false.  The terminal remainder and parity
walls do not determine how many endpoint jets earlier faces have killed.

The identity (1.4) alone does **not** prove that the boundary length is
three.  That number is presently certified by the fixed modular minor.

## 5. The remaining uniform lemma

The multilevel NPQ requires the following more specific statement.

> **HIGHER-DIFFERENCE ENDPOINT COUNTING LEMMA.**  After quotienting all
> earlier amplitude faces, restrict the adjacent-column operator
> `(1-W)^(i+j)` to the two explicit central Ferrers boards and to a lex
> Newton packet.  The surviving diagonal endpoint jets have an explicit
> matching, and the dimension of the unmatched jet space has a closed
> formula in the period and parity data.

Such a formula recursively determines the tower profile `kappa`: delete
the terminal suffix left by one face and carry the same number of columns
into the prefix of its successor.  The lex-Newton theorem of Note 1338 then
turns every packet back into the prescribed node prefix with determinant
one.

This is strictly narrower than the earlier paired Ferrers--Hermite
nonvanishing problem.  The bulk transfer and the adjacent Casoratian are
already explicit; only the endpoint matching of finite higher-difference
chains remains.

## 6. Finite verification

Run

```text
python tools/check-multilevel-amplitude-tower.py
```

The checker constructs the original centered matrix at `L=5`, verifies
that the non-top rank is 4232, that the single-level tower has rank 4237,
and that the fixed three-column exchange (3.1) gives rank 4240.  It does
not use pivot selection to define the repaired column set.
