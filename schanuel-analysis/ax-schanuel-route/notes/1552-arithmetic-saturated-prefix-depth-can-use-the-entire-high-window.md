# Note 1552. Arithmetic saturated prefix depth can use the entire high window

## 1. The invariant that must be scanned

Put

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor,qquad
 h=\lceil D^{2/3}\rceil+1,qquad T=\tau_D-h,qquad
 R=\left\lfloor{T-1\over D+1}\right\rfloor.           \tag{1.1}
\]

For a prefix (W_{D,R'}=\operatorname {span}(U_1,\ldots,U_{R'})), define
the purely Ferrers capacity depth

\[
 g(D,R')=\min\{s:\#\{(q,v):q+v\ge\tau_D-s\}\ge R'\}. \tag{1.2}
\]

This is only a geometric baseline.  The matrix needed by the arithmetic
normal-symbol argument is different.  For every prime (D<p<T), construct
the high-window matrix modulo (p^2), divide row (r) by (p) precisely
when

\[
                         pr<T,                         \tag{1.3}
\]

and then reduce modulo (p).  Denote the resulting matrix by
(overline M_{D,p}).  Its prefix depth is

\[
 a_p(D,R')=\min\{s:\operatorname {rank}_{\mathbf F_p}
 \overline M_{D,p}[1:R',\ q+v\ge\tau_D-s]=R'\}.        \tag{1.4}
\]

The minimum arithmetic Forney degree is exactly

\[
                     d_{p,\min}(D,R')=\tau_D-a_p(D,R'). \tag{1.5}
\]

Thus the required theorem is

\[
 \boxed{a_p(D,R)\le h\quad\text{or, equivalently,}\quad
 d_{p,\min}(D,R)\ge T.}                               \tag{1.6}
\]

The stricter bound (a_p\le h-1) is false: several exact examples below
have (a_p=h) and minimum degree exactly (T).

## 2. Rational near-general position is only a baseline

At two unrelated large primes, where no Spencer division is present, the
prefix flags for (23\le D\le26) are:

\[
\begin{array}{c|c|c|c}
D&g(D,1:R)&a_{\rm rat}(D,1:R)&\max(a_{\rm rat}-g)\\ \hline
23&(0,0,1,1,1,1)&(0,1,1,1,1,2)&1\\
24&(0,1,1,1,1,2)&(0,1,1,1,2,2)&1\\
25&(0,0,1,1,1,1)&(0,1,1,1,1,2)&1\\
26&(0,1,1,1,1,2)&(1,1,1,1,1,2)&1
\end{array}                                             \tag{2.1}
\]

This confirms the visual impression that the characteristic-zero prefix
almost fills successive top Ferrers diagonals.  It does **not** control the
arithmetic spectrum after row saturation.

## 3. Exhaustive arithmetic scan through (D=26)

The checker scanned every prime

\[
                         D<p<T                         \tag{3.1}
\]

for every (5\le D\le26), and every prefix (1\le R'\le R).  Each
matrix was independently built over (mathbf Z/p^2mathbf Z), divided as
in (1.3), and reduced modulo (p).  No case violates (1.6).

The important result is not a bounded delay.  The cases where all slack is
used are

\[
\begin{array}{c|c|c|c|c|c}
D&T&p&T/p&m_p=\lfloor(T-1)/p\rfloor&a_p(D,R)\\ \hline
14&57 &19&3&2&7\\
17&82 &41&2&1&8\\
18&92 &23&4&3&8\\
21&123&41&3&2&9\\
23&146&73&2&1&10\\
24&159&53&3&2&10\\
25&172&43&4&3&10\\
26&186&31&6&5&10
\end{array}                                             \tag{3.2}
\]

In every row of (3.2), (a_p=h), so (d_{p,\min}=T).  The first strict
counterexample to (a_p\le h-1) is therefore

\[
                    (D,p)=(14,19).                     \tag{3.3}
\]

The delay from generic capacity is not bounded: it reaches (8) at
((D,p)=(21,41)), (10) at ((23,73)), and (9) at ((24,53)) and
((25,43)).  For example

\[
 D=23, p=73:\qquad
 g=(0,0,1,1,1,1),\qquad a_p=(0,10,10,10,10,10).        \tag{3.4}
\]

Hence neither a constant-delay theorem nor rational near-general position
can prove the arithmetic target.

## 4. The threshold resonance (T=np)

Every zero-slack case in the exhaustive range satisfies

\[
                         T=np                           \tag{4.1}
\]

for an integer (2\le n\le R).  Then the forced rows are exactly
(1,\ldots,n-1), while row (n) is the first un-divided row because
(np=T) is equality rather than the strict inequality (1.3).  In every
case in (3.2), the depth plateau begins at this threshold row.  Examples
are

\[
\begin{aligned}
D=21, p=41, n=3:&\quad a_p=(0,1,9,9,9),\\
D=24, p=53, n=3:&\quad a_p=(0,1,10,10,10,10),\\
D=26, p=31, n=6:&\quad a_p=(1,1,1,1,1,10).
\end{aligned}                                          \tag{4.2}
\]

This is an exact finite pattern, not yet an all-(D) theorem.  It strongly
suggests that the top homogeneous coefficient of row (r) contains the
threshold factor (T-pr) after the divided Krylov normalization.  At
(pr=T), all earlier diagonal candidates may disappear and the boundary
column at depth (h) supplies the first pivot.  Deriving that factor and
proving the boundary coefficient is a unit is the useful next symbolic
target.

The forced-row count alone is insufficient: for a fixed (m_p), almost
all primes have the rational-like shallow spectrum, while isolated primes
have long platforms.  The exact residue coefficients, not merely the
number of divided rows, determine the delay.

## 5. What is proved and what remains

The following statements are rigorous for all (D):

1. the equivalence (1.5)--(1.6) between saturated tail rank and arithmetic
   minimum Forney degree;
2. the forced division threshold (1.3);
3. Note 1514's identification of the divided rows with the restricted
   Krylov chain (C,CQ,\ldots,CQ^{m_p-1}), with (Q=-N) on each local
   characteristic-(p) jet.

The following are finite computations:

1. exhaustive verification of (1.6) for all (5\le D\le26), all
   (D<p<T), and all relevant prefixes;
2. the divisor/threshold pattern (4.1)--(4.2);
3. the rational baseline (2.1).

There is not yet an all-(D) proof of (1.6).  A sufficient theorem would
be a parity-balanced Jordan-chain endpoint statement: after the forced
Krylov rows have consumed their nilpotent endpoints, the un-divided rows
and the bottom Ferrers shell at (q+v=T) still provide a full transverse
set of pivots.  This permits an (O(h)), indeed full-window, delay and is
exactly as strong as required.  Any theorem demanding constant delay is
already contradicted by (3.4).

`tools/scan-saturated-prefix-forney-depth.py` performs the arithmetic scan.
`tools/scan-prefix-forney-depth-delay.py` computes the separate rational
baseline and must not be used as a substitute for the saturated spectrum.
