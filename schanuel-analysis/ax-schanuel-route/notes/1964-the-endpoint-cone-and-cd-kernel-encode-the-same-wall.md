# Note 1964. The endpoint cone avoids every pole, but the CD increments encode the same wall

## 1. The two Jacobi diagonals use reflected coordinates

Note 1959 uses the endpoint coordinate (kin\{0,\ldots,M\}), while
Notes 1957 and 1961 use (y=M-k).  If (P_n) is monic in (k), then

\[
 p_n(y)=(-1)^nP_n(M-y)
\]

is monic in (y).  Reflecting the three-term recurrence gives

\[
 \boxed{\alpha_n^{(y)}=M-\alpha_n^{(k)},\qquad
        \beta_n^{(y)}=\beta_n^{(k)}.}                       \tag{1.1}
\]

Consequently the strong diagonal inequality observed in Note 1961 is

\[
 \alpha_n^{(y)}>M-n
 \quad\Longleftrightarrow\quad
 \boxed{\alpha_n^{(k)}<n}.                                 \tag{1.2}
\]

This removes an apparent numerical contradiction: the base-row
(k)-diagonals are close to zero, whereas the reflected diagonals are
close to (M).

## 2. A genuine conditional endpoint invariant cone

Put

\[
 r_n={P_n(M)\over P_{n-1}(M)}.
\]

The endpoint recurrence is

\[
 r_{n+1}=M-\alpha_n^{(k)}-{\beta_n\over r_n}.                \tag{2.1}
\]

Suppose, through order (d), that

\[
 \alpha_n^{(k)}<n\quad(0\leq n<d),\qquad
 \beta_n<0\quad(1\leq n<d).                                \tag{2.2}
\]

Then

\[
 \boxed{r_n>M-n+1>0\qquad(1\leq n\leq d)}.                 \tag{2.3}
\]

Indeed (r_1=M-\alpha_0^{(k)}>M).  If (2.3) holds, then the last
term in (2.1) is positive and

\[
 r_{n+1}>M-\alpha_n^{(k)}>M-n.
\]

Thus the two conjectural coefficient inequalities make the endpoint
Riccati evolution pole-free with a quantitative margin.  This is a useful
invariant region, but it is triangular: it propagates (r_n) only after
the desired sign of (eta_n) has already been supplied.

The endpoint value is also the first Christoffel-shift ratio.  Since
(p_n(0)=(-1)^nP_n(M)),

\[
 {D_n(1)\over D_n(0)}=(-1)^np_n(0)=P_n(M).                  \tag{2.4}
\]

Hence (2.3) proves positivity of the complete first-shift transfer,
conditionally on the base-row and diagonal inequalities.  It is the local
endpoint version of Note 1957's Hurwitz propagation.

## 3. Christoffel--Darboux increments are exactly the beta wall

Let

\[
 K_n(x,z)=\sum_{j=0}^n{P_j(x)P_j(z)\over h_j},\qquad
 \kappa_n=\delta K_n(M,M),
\]

where (delta=-L(L+1)w_M), and set (kappa_{-1}=0).  For the normalized
endpoint mass

\[
 q_n={\delta P_n(M)^2\over h_n}
\]

one has

\[
 \boxed{\kappa_n-\kappa_{n-1}=q_n},                         \tag{3.1}
\]

and the diagonal CD identity is

\[
 K_{n-1}(M,M)=
 {P_n'(M)P_{n-1}(M)-P_{n-1}'(M)P_n(M)\over h_{n-1}}.        \tag{3.2}
\]

Combining (h_n=\beta_nh_{n-1}) with the endpoint ratios gives the exact
identity

\[
 \boxed{\beta_n
 =r_n^2{q_{n-1}\over q_n}
 =r_n^2{\kappa_{n-1}-\kappa_{n-2}
             \over\kappa_n-\kappa_{n-1}}.}                 \tag{3.3}
\]

Therefore, whenever the endpoint values do not vanish,

\[
 \boxed{\beta_n<0
 \quad\Longleftrightarrow\quad
 (\kappa_n-\kappa_{n-1})(\kappa_{n-1}-\kappa_{n-2})<0.}    \tag{3.4}
\]

The desired base-row theorem is precisely alternating signs of successive
diagonal CD-kernel increments.  Bounds on (K_n(M,M)) itself, or merely
its nonvanishing, do not imply (3.4).  Unlike a positive-measure CD kernel,
this kernel is indefinite, so its diagonal is not a sum of nonnegative
terms.  Thus CD is a sharp reformulation, but ordinary kernel positivity
would be circular here.

Likewise

\[
 {q_n\over q_{n-1}}={r_n^2\over\beta_n}                    \tag{3.5}
\]

shows that the proposed alternating (q_n)-cone is equivalent to the
(eta_n<0) wall once (r_n\ne0); it is not an additional inequality
from which that wall follows.

## 4. Endpoint Uvarov deformation exposes an adjacent hard-wall ratio

Deform the functional by a terminal mass,

\[
 \mathcal L_t[f]=\mathcal L[f]+t\delta f(M),
\]

and let (D_m(t)) be its order-(m) Hankel determinant.  The matrix
determinant lemma gives

\[
 \boxed{{D_m(t)\over D_m(0)}=1+t\kappa_{m-1}=:T_m(t).}      \tag{4.1}
\]

Consequently

\[
 h_n(t)=h_n{T_{n+1}(t)\over T_n(t)},\qquad
 \boxed{\beta_n(t)=\beta_n
 {T_{n+1}(t)T_{n-1}(t)\over T_n(t)^2}.}                    \tag{4.2}
\]

There is a distinguished positive deformation

\[
 t_*=\frac1{L(L+1)},\qquad t_*\delta=-w_M,                 \tag{4.3}
\]

which deletes the terminal node (k=M).  Hence

\[
 \boxed{T_m(t_*)={D_m^{\{0,\ldots,M-1\}}\over
                         D_m^{\{0,\ldots,M\}}}.}           \tag{4.4}
\]

So a useful CD/Uvarov route must prove a sign-regular comparison between
two adjacent hard walls, uniformly in (m).  Equation (4.4) identifies a
concrete new possible induction parameter, but without such a comparison
it does not determine the alternating increments in (3.4).

More precisely, (4.1) gives

\[
 T_{m+1}(t_*)-T_m(t_*)=t_*q_m.                              \tag{4.5}
\]

Thus the exact adjacent-hard-wall target is alternating first differences
of the determinant ratios (4.4), not merely positivity of those ratios.

## 5. Exact low-order evidence and the remaining noncircular target

Exact rational computation for (N=1,2), through (n=4N), verifies

\[
 \beta_n<0,qquad \alpha_n^{(k)}<n,qquad
 r_n>M-n+1,qquad \operatorname{sgn}q_n=(-1)^{N+n}.         \tag{5.1}
\]

It also verifies (3.1)--(3.3), the diagonal CD formula, and the deletion
identity (4.4).  The scan supports the pole-free cone but does not prove
either of its two input walls.

The cleanest genuinely new sufficient statement suggested by this note is
an adjacent-hard-wall theorem strong enough to force

\[
 (-1)^n\bigl(\kappa_n-\kappa_{n-1}\bigr)
\]

to have one fixed sign.  Equivalently, by (4.5), one must prove the
alternating sign of successive first differences of the ratios in (4.4).
Merely proving (T_m(t_*)>0), or controlling the size of the terminal
mass, is insufficient: the base-row sign requires the discrete derivative
of the CD kernel, not its cumulative value.

Run

    python tools/check-note1964-endpoint-cd-cone.py
