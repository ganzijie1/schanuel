# The base terminal kernel has a `3q+5` local profile

After the Hermite peeling reduction of Note 1195, the base page is

\[
 (s,v)=(q+1,1),\qquad h=2q+1,qquad Q_h=B-2.           \tag{1}
\]

Only the rational level `v=0` and the first Hermite level `v=1` occur in
the common-image equation.

## 1. Total and terminal dimensions

The audited dimensions are

\[
 \dim W_{q+1,1}=4(q+1)(2q+1),                         \tag{2}
\]

\[
 \dim\{y\in W_{q+1,1}:y|_{Q<B-2}=0\}=4(2q+1),       \tag{3}
\]

so the low trace has

\[
 4(q+1)(2q+1)-4(2q+1)=4q(2q+1),                     \tag{4}
\]

the RGL value.  For `q=1,2,3,4`, the triples

\[
 (\dim W,\dim W_{low},\dim\ker W_{low})
\]

are

\[
 (24,12,12),\ (60,40,20),\ (112,84,28),\ (180,144,36).
\]

Equations (2)--(3) are not yet proved for all `q`; the point of this note
is to isolate a small local construction for (3).

## 2. Tail-source filtration

For `w>=1`, retain only the final `w` source positions on both levels and
let `K_q(w)` be the dimension of common images which vanish on every row
`Q<B-2`.  The exact observed profile is

\[
 K_q(1)=0,\qquad K_q(2)=2q+2,\qquad K_q(3)=4q+3.      \tag{5}
\]

Starting from width three, repeat the increment pattern

\[
                         (1,1,2)                     \tag{6}

exactly `q` times.  Then one width contributes zero and the final width
contributes one.  Thus

\[
 K_q(3q+3)=8q+3,\quad
 K_q(3q+4)=8q+3,\quad
 K_q(3q+5)=8q+4=4h.                                  \tag{7}

For example:

\[
\begin{array}{c|l}
q&K_q(1),K_q(2),\ldots,K_q(3q+5)\\ \hline
1&0,4,7,8,9,11,11,12\\
2&0,6,11,12,13,15,16,17,19,19,20\\
3&0,8,15,16,17,19,20,21,23,24,25,27,27,28\\
4&0,10,19,20,21,23,24,25,27,28,29,31,32,33,35,35,36.
\end{array}                                           \tag{8}
\]

The calculation is modular for `q<=4`; the smallest cases agree with the
exact rational common-image recursion already used in Notes 1189--1192.

## 3. Flag interpretation

The first jump `2q+2` is the Bernstein-spine size.  The next jump adds
`2q+1`, leaving a one-dimensional overlap.  Each arm depth then contributes
the three-step pattern `(1,1,2)`, whose total four is the two radial
parities times the two-column arm flag.  The final delayed unit is the last
spine/arm closure at the finite wall.

This gives a concrete constructive theorem to prove:

> **Base terminal-packet theorem.**  On the last `3q+5` source positions,
> order the Bernstein spine first and then the `q` canonical arm pairs.
> After eliminating the two terminal radial fibres, their common-image
> kernel has successive ranks (5)--(7); the four directions per arm are
> paired by the unimodular matrices
> \[
> H_{q,r}=\begin{pmatrix}r-(2q+1)&r-2q\\1&1\end{pmatrix}.
> \]

Because every arm determinant is `-1`, the only nontrivial part is to
show that the ordering produces the delayed pattern `(1,1,2)` without
positive-excess backflow.  Unlike the original page-size determinant,
this is a banded induction of fixed three-column growth per arm.

## 4. What proves the base RGL

The following two statements suffice:

1. the two-level total-overlap upper bound
   \[
   \dim W_{q+1,1}\le4(q+1)(2q+1);                    \tag{9}
   \]
2. the explicit terminal packets of Section 3 give at least `4(2q+1)`
   independent vectors in the kernel of low restriction.

Subtracting (2)'s upper bound by (3)'s lower bound gives (4) as an upper
bound.  The head unit packets give the matching lower bound.  Consequently
the base RGL can be proved without evaluating the full Ferrers determinant:
one needs a total two-level rank bound and a banded terminal injection.

## 5. Verification

`tools/check-base-terminal-kernel-profile-modp.py` constructs the actual
two-level common-image relation, imposes low-row vanishing, and verifies
the complete profile (5)--(8).

