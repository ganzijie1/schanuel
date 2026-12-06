# Note 1526. Two boundary maps recover reflection evenness only at filtration drop two

## 1. Notation

Let

\[
 A_n=\mathbf F_p[N]/(N^n),\qquad
 X=k+N,\qquad Y=s-k-N,\qquad s\ne0,
\]

and let \({\cal K}_n\) be the \(D_1,D_2\) Koszul--Spencer complex

\[
 A_n\mathop{\longrightarrow}^{(Y,X)^t}A_n^2
 \mathop{\longrightarrow}^{(-X,Y)}A_n.                \tag{1.1}
\]

Write

\[
 T_n:{\cal K}_{n+1}\longrightarrow{\cal K}_n           \tag{1.2}
\]

for the boundary chain map of Note 1524.  Thus, with

\[
 B_nf={f-f(0)\over N}\pmod {N^n},
\]

one has

\[
\begin{aligned}
(T_n)_0=(T_n)_2&=B_n,\\
(T_n)_1(u,v)&=
\left(B_nu+{\epsilon(u+v)\over s},
      B_nv-{\epsilon(u+v)\over s}\right).              \tag{1.3}
\end{aligned}
\]

It has filtration degree \(-1\), is reflection odd, and satisfies

\[
                         T_nM_Q=-\pi_n,\qquad Q=-N,     \tag{1.4}
\]

where \(\pi_n:{\cal K}_{n+1}\to{\cal K}_n\) is truncation.

## 2. The exact double-boundary formula

The two-step map relevant to a \(D+2\) thickening is

\[
 S_n=T_nT_{n+1}:{\cal K}_{n+2}\longrightarrow{\cal K}_n. \tag{2.1}
\]

Define

\[
 B_n^{(2)}f={f-f(0)-[N]f\,N\over N^2}\pmod {N^n},
 \qquad
 \epsilon_1(f)=[N]f.                                   \tag{2.2}
\]

Then

\[
 (S_n)_0=(S_n)_2=B_n^{(2)},                             \tag{2.3}
\]

and direct substitution into (1.3) gives

\[
 (S_n)_1(u,v)=
 \left(
 B_n^{(2)}u+{\epsilon_1(u+v)\over s},
 B_n^{(2)}v-{\epsilon_1(u+v)\over s}
 \right).                                               \tag{2.4}
\]

Indeed the first augmentation corrections in \(T_{n+1}\) are constants
and are killed by \(B_n\), while the second correction is

\[
 {\epsilon(B_{n+1}(u+v))\over s}
 ={[N](u+v)\over s}.                                   \tag{2.5}
\]

Since it is a composite of chain maps,

\[
                         S_nd=dS_n.                    \tag{2.6}
\]

Equations (2.3)--(2.4) also verify this directly.  On positive associated
graded pieces,

\[
 \operatorname {gr}^q(S_n):N^q\longmapsto N^{q-2}
 \quad(q\ge2).                                          \tag{2.7}
\]

Thus the double boundary has strict filtration degree \(-2\), not
\(-1\).

## 3. Relations with one and two \(Q\)'s

Let

\[
 \pi_{n+1}:{\cal K}_{n+2}\to{\cal K}_{n+1},\qquad
 \pi_n^{(2)}:{\cal K}_{n+2}\to{\cal K}_n
\]

be the one- and two-level truncations.  From (1.4),

\[
 S_nM_Q
 =T_n(T_{n+1}M_Q)
 =-T_n\pi_{n+1}.                                        \tag{3.1}
\]

This has net filtration degree \(-1\) and is reflection odd.  Applying a
second \(Q\) gives

\[
                         S_nM_Q^2=\pi_n^{(2)}.          \tag{3.2}
\]

This is reflection even but has net filtration degree zero.  On
polynomials these identities are simply

\[
 B^{(2)}(-Nf)=-Bf,\qquad B^{(2)}(N^2f)=f.              \tag{3.3}
\]

Hence the three possibilities are rigid:

\[
\begin{array}{c|c|c}
\text{operator}&\text{net filtration degree}&
\text{reflection character}\\ \hline
S_n&-2&+1\\
S_nM_Q&-1&-1\\
S_nM_Q^2&0&+1.
\end{array}                                             \tag{3.4}
\]

Two boundary maps do recover reflection evenness, but only by lowering
the target index twice.  Pairing them with one \(Q\) recovers the desired
net one-step shift and simultaneously loses evenness.

## 4. Mapping-cone interpretation

Let \(\chi\) be the one-dimensional sign representation of reflection.
Because \(RT_n=-T_nR\), the same map may be written equivariantly as

\[
                  T_n:{\cal K}_{n+1}\longrightarrow
                  {\cal K}_n\otimes\chi.               \tag{4.1}
\]

Accordingly, the reflection-equivariant cone is

\[
 {\rm Cone}\bigl(
 {\cal K}_{n+1}\xrightarrow{T_n}{\cal K}_n\otimes\chi
 \bigr).                                                \tag{4.2}
\]

Its connecting morphism has filtration degree \(-1\) and lands in the
sign twist.  Iterating the construction gives

\[
 {\cal K}_{n+2}\xrightarrow{T_{n+1}}
 {\cal K}_{n+1}\otimes\chi
 \xrightarrow{T_n\otimes1}
 {\cal K}_n\otimes\chi^{\otimes2}
 ={\cal K}_n,                                           \tag{4.3}
\]

which is exactly \(S_n\), of degree \(-2\).  Thus the cone does not hide a
reflection-even degree-\(-1\) component: one boundary crossing records one
copy of \(\chi\).

Off-diagonal cone homotopies cannot change this conclusion.  After passing
to the \(N\)-adic associated graded at a reflection-fixed node, reflection
acts on \(N^q\) by \((-1)^q\).  Therefore

\[
 \operatorname {Hom}^{-1}
 \bigl(\operatorname {gr}{\cal K},
       \operatorname {gr}{\cal K}\bigr)^{R}=0           \tag{4.4}
\]

on every unit leading-symbol line: an invariant map from degree \(q\) to
degree \(q-1\) would require

\[
                         (-1)^q=(-1)^{q-1}.             \tag{4.5}
\]

A cone correction can supply such a map only by landing in the sign
twist, changing cohomological/Koszul representation, or by having zero
unit symbol.  Projecting back to the original untwisted row complex either
requires a second boundary crossing or an odd multiplier.

## 5. Why an odd compensator loses the recovered step

At a reflection-fixed node \(2k=s\), every reflection-odd scalar has zero
constant term and is divisible by \(N\).  If \(a\) is used to compensate
the odd character of \(S_nM_Q\), then

\[
                         v_N(a)\ge1.                   \tag{5.1}
\]

Consequently \(aS_nM_Q\) has net filtration degree at least zero: the
factor \(a\) consumes the single step gained by (3.1).  This is the same
obstruction whether \(a\) is inserted as a scalar, an off-diagonal
double-complex differential, or a Newton boundary coefficient, because
their leading associated-graded maps obey (4.4).

## 6. Global consequence

The central active Ferrers band always contains a positive even fibre:
for odd \(D=2d+1\), one of \(d,d+1\) is even; for even \(D=2d\), either
the central fibre \(d\) or one of its first neighbours is even.  Those
fibres contain the fixed node \(k=s/2\).  Hence a uniform global Newton
construction must pass the fixed-node test above.

Hermite/Newton CRT can glue \(S_n\) over
\(\mathbf Z[1/D!]\), but it cannot change its associated-graded
reflection character.  Moreover \(S_n\) requires block length \(n+2\),
which is the \(D+2\) thickening relative to the target block.  The extra
ambient degree buys exactly two filtration drops and no parity-free
one-step map.

Therefore:

* two boundary maps give a valid reflection-even Spencer chain map;
* that map has unavoidable net filtration degree \(-2\);
* one \(Q\) changes it to a net degree-\(-1\), reflection-odd map;
* two \(Q\)'s give an even degree-zero truncation; and
* no mapping-cone or second-order correction has a reflection-even unit
  symbol of net degree \(-1\) on the untwisted complex.

This is a global no-go for repairing Note 1518 by two boundary maps while
retaining both same-parity matching and only one extra filtration step.

tools/check-double-spencer-boundary-no-go.py verifies (2.3)--(2.6), the
relations (3.1)--(3.2) in all Koszul degrees, reflection equivariance of
\(S_n\), the sign-twisted equivariance of \(T_n\), and the fixed-node
associated-graded obstruction.
