# Note 1968. The paired Cauchy resolvent obeys a matrix Riccati law

## 1. Pair states and the Schur factor

Fix the polynomial order (m), put (w_k=(-1)^k\rho_k), and use the
Lagrange basis on (0,\ldots,m-1).  After (r) pairs have been added, set

\[
 K=m+2r,\qquad
 G_r=\sum_{k=0}^{K-1}w_k\ell(k)\ell(k)^T,
\]

\[
 U_r=(\ell(K),\ell(K+1)),\qquad
 C_r=\operatorname{diag}(w_K,w_{K+1}).                     \tag{1.1}
\]

Define the (2\times2) kernel and Schur states

\[
 X_r=U_r^TG_r^{-1}U_r,\qquad S_r=C_r^{-1}+X_r.             \tag{1.2}
\]

Then Note 1966's paired factor is

\[
 \boxed{\Phi_r={\det G_{r+1}\over\det G_r}
 =\det(I_2+C_rX_r)=\det(C_r)\det(S_r).}                    \tag{1.3}
\]

Since (det C_r<0),

\[
 \boxed{\Phi_r>0\quad\Longleftrightarrow\quad
        \det S_r<0\quad\Longleftrightarrow\quad
        \operatorname{Inertia}(S_r)=(1,1).}                \tag{1.4}
\]

Thus the natural invariant region is the Lorentz cone of nonsingular
indefinite symmetric (2\times2) matrices.  It permits both scalar Neville
pivots to be negative; requiring either diagonal entry to keep its original
sign is too strong.

## 2. Exact pair-to-pair Riccati update

Let the next evaluation pair be

\[
 V_r=(\ell(K+2),\ell(K+3))
\]

and compute, with the old resolvent (G_r^{-1}),

\[
 B_r=U_r^TG_r^{-1}V_r,\qquad
 D_r=V_r^TG_r^{-1}V_r.                                    \tag{2.1}
\]

Woodbury gives

\[
 G_{r+1}^{-1}=G_r^{-1}
 -G_r^{-1}U_rS_r^{-1}U_r^TG_r^{-1}.                        \tag{2.2}
\]

Consequently the next kernel block and Schur state are

\[
 \boxed{X_{r+1}=D_r-B_r^TS_r^{-1}B_r,}                    \tag{2.3}
\]

\[
 \boxed{S_{r+1}=C_{r+1}^{-1}+D_r-B_r^TS_r^{-1}B_r.}       \tag{2.4}
\]

This is the requested (2\times2) matrix Riccati recurrence.  Equivalently,
if

\[
 \mathscr S_r=
 \begin{pmatrix}
 S_r&B_r\\ B_r^T&C_{r+1}^{-1}+D_r
 \end{pmatrix},                                           \tag{2.5}
\]

then (S_{r+1}) is its Schur complement across the first pair.  Haynsworth
additivity says that the Lorentz cone is propagated exactly when

\[
 \operatorname{Inertia}(\mathscr S_r)=(2,2).               \tag{2.6}
\]

Formula (2.6) is a useful four-point sufficient interface, but is not
automatic from (S_r\) being indefinite.

## 3. The Cauchy resolvent makes every coefficient explicit

The consecutive-node extrapolation row is

\[
 \ell_j(k)=(-1)^{m-1-j}
 {m\binom{k}{m}\binom{m-1}{j}\over k-j}.                   \tag{3.1}
\]

Hence the tail evaluation matrix is a diagonally weighted rectangular
Cauchy matrix.  If (c(k)=(\ell_0(k),\ldots,\ell_{m-1}(k))^T), then

\[
 G_r=W_0+\sum_{k=m}^{K-1}w_kc(k)c(k)^T,                    \tag{3.2}
\]

and all entries in (1.2) and (2.1) have the explicit resolvent form

\[
 R_r(x,y)=c(x)^TG_r^{-1}c(y).                              \tag{3.3}
\]

In particular, (2.3) is precisely the two-mass Uvarov update of this
signed Christoffel--Darboux kernel.  No moment determinant or unspecified
orthogonal polynomial is hidden in the recurrence.

The Cauchy form also gives a displacement relation between consecutive
rows:

\[
 c_j(k+1)=a_k\,{k-j\over k+1-j}\,c_j(k),\qquad
 a_k={\binom{k+1}{m}\over\binom{k}{m}}={k+1\over k+1-m}.    \tag{3.4}
\]

The multiplier in (3.4) depends on (j).  Thus the evaluation sequence
does not satisfy a closed second-order scalar recurrence; the Cauchy
structure is low-displacement, not rank two.

## 4. Why the two-by-two state is not autonomous

Although (2.4) is a (2\times2) Riccati equation, (B_r,D_r) are not
functions of (S_r) alone.  They contain the old kernel evaluated between
the current and next pairs.  Abstractly, for fixed indefinite (S_r), the
map

\[
 S_r\longmapsto T-B^TS_r^{-1}B                             \tag{4.1}
\]

can land either inside or outside the Lorentz cone as (B,T) vary.  Hence
there is no algebraic cone-preservation theorem based only on
(det S_r<0).

For the actual Cauchy rows, the exact closed state is at least the
four-point kernel block

\[
 \begin{pmatrix}X_r&B_r\\B_r^T&D_r\end{pmatrix}.          \tag{4.2}
\]

After one update a new future pair is needed, so a uniform proof must use
the displacement law (3.4), an (m\)-dimensional resolvent, or a genuine
Potapov factorization.  Calling (2.4) autonomous without this extra state
would merely hide the original determinant problem in its coefficients.

## 5. Relation to the first reverse-Turan inequality

At (r=0), (G_0=W_0) is diagonal.  Complementary Vandermonde minors
evaluate (S_0) without an inverse sum and Note 1966 gives

\[
 \Phi_0=-{\rho_m\rho_{m+1}\over(m+1)^2}
          (B_0B_2-B_1^2).                                  \tag{5.1}
\]

Therefore the initial Lorentz condition is exactly

\[
 \det S_0<0
 \quad\Longleftrightarrow\quad
 B_1^2>B_0B_2.                                             \tag{5.2}
\]

The reverse-Turan theorem is thus the initial condition for the Riccati
orbit, not a separate mechanism.  Notes 1967 and 1969 prove this initial
condition for every target (N,m), with Note 1969 supplying the strict
Polya--Schur/Legendre factorization.  For (r\ge1), equation (2.4) is its successive two-mass
Uvarov transform.  A complete induction separates into

1. the now-proved initial reverse-Turan inequality (5.2); and
2. preservation of the Lorentz cone using the special Cauchy/Pearson
   coefficients in (2.4).

Only the second clause remains open; it does not follow formally from the
first.

## 6. Complementary Vandermonde turns the orbit into higher Turan minors

There is a second exact description of the same orbit.  Truncate the
support at (0,\ldots,K-1), put (d=K-m), (n=K-1), and let

\[
 D_m^{(K)}=\det\left(\sum_{k=0}^{K-1}w_kk^{i+j}\right)_{i,j<m}.
\]

For a subset (S) of size (m), write (T=S^c).  Complementary
Vandermonde factorization gives

\[
 \Delta(S)^2={\Delta(0,\ldots,K-1)^2\Delta(T)^2
 \over\prod_{t\in T}t!^2(n-t)!^2}.                         \tag{6.1}
\]

Consequently

\[
 \boxed{D_m^{(K)}=
 {\Delta(0,\ldots,K-1)^2\prod_{k=0}^{K-1}w_k\over(n!)^{2d}}
 H_d^{(n)},}                                                \tag{6.2}
\]

where

\[
 H_d^{(n)}=\det(\nu_{i+j})_{i,j<d},\qquad
 \nu_j=\sum_{k=0}^n(-1)^k{\binom nk^2\over\rho_k}k^j.     \tag{6.3}
\]

The moments in (6.3) are Euler derivatives at one of

\[
 Q_n(z)=\left(1-{\theta\over2L}\right)
 {}_3F_1\!\left(\begin{matrix}-n,-n,1-A\\1\end{matrix};z\right),
 \qquad \nu_j=(\theta^jQ_n)(1).                            \tag{6.4}
\]

The strict multiplier-sequence proof of Note 1969 applies throughout
(n\le L-1<2L): every zero of (Q_n) is positive and (Q_n(1)\ne0).
For (d=2), (6.3) is exactly the reverse-Turan determinant of Notes
1966--1967.  For general even (d=2r), the desired base-row orientation
is equivalent, after the explicit sign in (6.2), to

\[
 \boxed{\operatorname{sgn}H_{2r}^{(n)}=(-1)^r.}            \tag{6.5}
\]

Thus pair propagation can equivalently be sought as a higher-order
reverse-Turan theorem for the special multiplier polynomial (Q_n).

Positive real-rootedness alone does not prove (6.5).  For example

\[
 Q(z)=(z-\tfrac12)^2(z-2)^2
\]

has only positive roots and (Q(1)\ne0), but its Euler-moment determinants
satisfy

\[
 H_2=-\tfrac12,\qquad H_4=-1080,                            \tag{6.6}
\]

where (6.5) would require (H_4>0).  Hence the remaining proof must use
the exact Laguerre--Polya multiplier parameters in (6.4), not merely root
location.  Equations (2.4) and (6.5) are respectively the local Riccati and
global higher-Turan forms of the same pair problem.

## 7. Exact checks and the remaining theorem

Exact rational checks at the first scales verify (1.3), (2.2)--(2.5), and
the Cauchy row formula pair by pair.  Floating-point exploration through
(N=8) finds every (Phi_r>0), including cases where the two scalar
Neville pivots are both negative.  This is evidence only.

With Notes 1967/1969 supplying the initial state, the sharpened remaining theorem
has two equivalent forms:

> For the Pearson weights and Cauchy rows (3.1), the Riccati orbit (2.4)
> remains in (det S<0) for every (m\le4N) and every complete tail pair.

> The special Euler-moment minors (6.3) obey (6.5) throughout the same
> range.

A viable proof may construct a Potapov (J\)-contractive factorization of
the paired Cauchy row update, or prove (2.6) from a four-point
variation-diminishing inequality.  Alternatively it may strengthen Note
1969 from logarithmic concavity to the full special Hankel sign law (6.5).
Scalar-pivot positivity, generic positive real-rootedness, and a state
consisting only of (S_r) have all been ruled out as induction interfaces.

Run

    python tools/check-note1968-paired-cauchy-riccati.py
