# Note 1550. The differential closure of the prefix constraints saturates in one prolongation

## 1. Setup and duality for prolongations

Retain the full triangular Hermite functional space of Note 1547,

\[
 \Lambda_D=\operatorname {span}\{\lambda_{s,k,j}},\qquad
 \widehat\lambda_{s,k,j}=X^je^{kX+sY},                 \tag{1.1}
\]

and put

\[
 W_{D,R}=\operatorname {span}(U_1,\ldots,U_R),\qquad
 C_{D,R}=W_{D,R}^{\perp}\subset\Lambda_D.             \tag{1.2}
\]

Let (A_X,A_Y) be the matrices of differentiation on the germs (1.1):

\[
 \partial_X\widehat\lambda_{s,k,j}
 =k\widehat\lambda_{s,k,j}+j\widehat\lambda_{s,k,j-1},
 \qquad
 \partial_Y\widehat\lambda_{s,k,j}
 =s\widehat\lambda_{s,k,j}.                           \tag{1.3}
\]

The minimal differential closure is therefore the finite iteration

\[
 C^{(0)}=C,qquad
 C^{(n+1)}=C^{(n)}+C^{(n)}A_X+C^{(n)}A_Y,qquad
 C^{\rm diff}=\bigcup_nC^{(n)}.                       \tag{1.4}
\]

Under the perfect pairing
(Lambda_D\times{cal A}_D\longrightarrow\mathbf Q), differentiation
of a representing germ is dual to multiplication of the polynomial:

\[
 (\partial_X\lambda)(p)=\lambda(Kp),\qquad
 (\partial_Y\lambda)(p)=\lambda(Sp),                  \tag{1.5}
\]

where products may equivalently be reduced to the Hermite normal form in
({\cal A}_D).  It follows that

\[
 (C+\partial_YC)^\perp
 =\{w\in W_{D,R}:Sw\in W_{D,R}\},                    \tag{1.6}
\]

and similarly with (K).  More generally,
((C^{\rm diff})^\perp) is the largest ((K,S))-invariant subspace
contained in (W_{D,R}).

## 2. One prolongation already saturates every proper prefix

The compatible-jet defining property is

\[
 \lambda_{s,k,j}(U_r)=\delta_{jr}                     \tag{2.1}
\]

whenever the coordinate on the left exists.  Write
(w=\sum_{r=1}^Ra_rU_r).  Its order-(j) data are the same constant
(a_j) at every vertex carrying that jet.  Multiplication by (S) gives

\[
 \partial_K^j(Sw)(k,s)=s,a_j.                        \tag{2.2}
\]

Assume (R<D) and (Sw\in W_{D,R}).  For every (1\le j\le R), the
order-(j) coordinate occurs both on layer (s=0) and on layer (s=1),
since (j<D).  A vector in (W_{D,R}) must again be constant on these
vertices.  Equation (2.2) has values (0) and (a_j), so (a_j=0).
Thus (w=0).  Equation (1.6) proves

\[
 \boxed{R<D\quad\Longrightarrow\quad
 C_{D,R}+\partial_YC_{D,R}=\Lambda_D.}                \tag{2.3}
\]

The same conclusion holds after one (X)-prolongation.  Indeed

\[
 \partial_K^j(Kw)(k,s)=k,a_j+j,a_{j-1},             \tag{2.4}
\]

with (a_0=0).  On layer (s=1), comparison of (k=0) with (k=1)
again forces (a_j=0) for every (j\le R<D).  Hence

\[
 \boxed{R<D\quad\Longrightarrow\quad
 C+\partial_XC=C+\partial_YC=C^{\rm diff}=\Lambda_D.} \tag{2.5}
\]

This is an all-(D) theorem; it does not depend on the finite checker.

There is one boundary exception.  For (R=D), the top jet (U_D) exists
only at ((s,k)=(0,0)), and both (KU_D) and (SU_D) have zero Hermite
normal form.  The preceding argument kills (U_1,\ldots,U_{D-1}) and
leaves this one-dimensional socle.  Therefore

\[
 (C_{D,D}^{\rm diff})^\perp=\mathbf Q U_D,qquad
 \operatorname {codim}_{\Lambda_D}C_{D,D}^{\rm diff}=1.           \tag{2.6}
\]

One (X)- or (Y)-prolongation already reaches the space in (2.6).

## 3. Exact effect on the least space

For the proper prefixes used in the normal-symbol route, (2.5) implies

\[
 (C_{D,R}^{\rm diff})_\downarrow=(\Lambda_D)_\downarrow.          \tag{3.1}
\]

Note 1547 then gives, for every (t),

\[
 \boxed{
 \dim((C^{\rm diff})_\downarrow\cap\Pi_{\le t})
 -\dim(C_\downarrow\cap\Pi_{\le t})
 =\#\{i:d_i(W_{D,R})\le t\}.}                       \tag{3.2}
\]

Consequently the hoped-for low-degree harmlessness is true **if and only
if** the original prefix theorem is true:

\[
 (C^{\rm diff})_\downarrow\cap\Pi_{<T}
 =C_\downarrow\cap\Pi_{<T}
 \iff d_1(W_{D,R})\ge T
 \iff W_{D,R}\cap\Pi_{<T}=0.                         \tag{3.3}
\]

Thus differential closure does not prove the cutoff; it changes the
least-space formulation back into the full-space formulation in one step.

The exact checker verifies (2.5), (2.6), and (3.2) for every
(D\le8) and every (R).  For the representative cancellation case

\[
 (D,R)=(8,5),qquad
 \dim C=160,quad
 \dim(C+\partial_XC)=\dim(C+\partial_YC)=165=dim\Lambda_D.        \tag{3.4}
\]

The new cumulative least dimensions are (0) through degree (22), then
increase relative to (C_\downarrow) by (1,4,5) in degrees
(23,24,25).  These are exactly the cumulative counts of the Forney
spectrum

\[
 (23,24,24,24,25).                                    \tag{3.5}
\]

For the prescribed nonvacuous prefixes (5\le D\le8), the checker finds
no increase below (T_D), in agreement with Note 1539.  This is a check
of (3.3), not an independent proof.  The smallest unrestricted addition
is already ((D,R)=(2,1)), where the first new least term occurs in degree
(3=d_1(W_{2,1})).

## 4. Why partial and Janet closure do not rescue the argument

One might try only one differential direction.  Equations (2.3)--(2.5)
rule this out: either (X) alone or (Y) alone already saturates the full
ambient functional space for every proper prefix.  There is no intermediate
coordinatewise invariant closure to exploit.

One might instead choose different multiplicative variables for different
leading generators, as in Janet division.  An involutive completion must
reduce every nonmultiplicative prolongation and must still span the full
differential closure.  Here the first prolongation already has ambient
rank.  Hence a Janet completion terminates quickly but its completed module
is (Lambda_D); changing the involutive division can change the redundant
basis, not the closure (2.5).  This agrees with the general description of
involutive bases as special, generally redundant Groebner bases in
V. P. Gerdt and Y. A. Blinkov,
[*Involutive Bases of Polynomial Ideals*](https://arxiv.org/abs/math/9912027).

A selected-row ``partial closure'' can of course be kept smaller, but it is
then neither (D_X,D_Y)-invariant nor canonical.  To be useful it would
have to satisfy

\[
 (C^{\rm partial})_\downarrow\cap\Pi_{<T}
 =C_\downarrow\cap\Pi_{<T}                            \tag{4.1}
\]

while supplying enough structured prolongations to compute the right side.
Verifying that every omitted or added prolongation has no new least residue
below (T) is, by (3.2), the same prefix-rank problem.  Moreover the
high-order germ filtration is not stable under differentiation, which
lowers order, so simply taking a differential closure modulo terms of order
(ge T) is not legitimate.

The viable conclusion is negative but sharp: ordinary differential or
Janet completion has no extra room between (C_{D,R}) and (Lambda_D).
Further progress must use the Newton/Popov structure of the unclosed
constraint space, not its differential closure.

`tools/check-differential-closure-of-least-constraints.py` performs all
exact rational closure, Hilbert, and Forney comparisons quoted above.
