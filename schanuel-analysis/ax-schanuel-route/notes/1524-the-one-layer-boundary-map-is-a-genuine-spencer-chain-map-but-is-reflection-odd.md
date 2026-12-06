# Note 1524. The one-layer boundary map is a genuine Spencer chain map but is reflection odd

## 1. Enlarging one Hermite block

Fix \(s\ne0\pmod p\), a node \(k\), and put

\[
 A^+ =\mathbf F_p[N]/(N^{m+1}),\qquad
 A   =\mathbf F_p[N]/(N^m).
\]

On both rings let

\[
 X=k+N,\qquad Y=s-k-N,\qquad X+Y=s.                    \tag{1.1}
\]

Write \(\epsilon:A^+\to A\) for evaluation at \(N=0\), with its value
included as a constant, and define the degree-lowering map

\[
 B:A^+\longrightarrow A,\qquad
 Bf={f-f(0)\over N}.                                   \tag{1.2}
\]

This is not a module map.  Its exact commutators are

\[
                         BX-XB=\epsilon,\qquad
                         BY-YB=-\epsilon.               \tag{1.3}
\]

Those two defects have opposite signs.  This makes it possible to correct
\(B\) on the middle term of the original \(D_1,D_2\) Spencer complex.

## 2. The corrected chain map

Use the cochain Koszul complexes

\[
 {\cal K}^+:
 A^+\mathop{\longrightarrow}^{(Y,X)^t}(A^+)^2
 \mathop{\longrightarrow}^{(-X,Y)}A^+,
\]

\[
 {\cal K}:
 A\mathop{\longrightarrow}^{(Y,X)^t}A^2
 \mathop{\longrightarrow}^{(-X,Y)}A.                  \tag{2.1}
\]

Define \(T:{\cal K}^+\to{\cal K}\) by

\[
 T_0=T_2=B,
\]

\[
 T_1(u,v)=
 \left(
 Bu+{\epsilon(u+v)\over s},
 Bv-{\epsilon(u+v)\over s}
 \right).                                               \tag{2.2}
\]

Then \(T\) is a genuine chain map:

\[
 T_1d_0^+=d_0T_0,\qquad T_2d_1^+=d_1T_1.               \tag{2.3}
\]

Indeed, for \(f\in A^+\), (1.3) gives

\[
\begin{aligned}
T_1(Yf,Xf)
 &=\bigl(BYf+\epsilon(f),BXf-\epsilon(f)\bigr)\\
 &=(YBf,XBf).
\end{aligned}                                           \tag{2.4}
\]

For \((u,v)\in(A^+)^2\), put \(t=\epsilon(u+v)/s\).  Then

\[
\begin{aligned}
(-X,Y)T_1(u,v)
 &=-XBu+YBv-(X+Y)t\\
 &=-XBu+YBv-\epsilon(u+v)\\
 &=B(-Xu+Yv).
\end{aligned}                                           \tag{2.5}
\]

Thus the rank-one augmentation correction is forced and closes the
Spencer chain identity exactly.

## 3. Exact cancellation of one \(Q\)-step

Let \(\pi:A^+\to A\) be truncation and let \(Q=-N\).  Since \(Qf\) has
zero augmentation, (2.2) gives in every cochain degree

\[
                         T\circ M_Q=-\pi.               \tag{3.1}
\]

For the \(N\)-adic filtrations,

\[
 B(F^qA^+)\subset F^{q-1}A,\qquad
 \operatorname {gr}^q(B):N^q\longmapsto N^{q-1}
 \quad(q\ge1).                                          \tag{3.2}
\]

The augmentation correction in \(T_1\) vanishes on \(F^1\).  Therefore
\(T\) has strict filtration degree \(-1\) on every positive Rees layer,
and (3.1) has filtration degree zero.  This is precisely the missing
mechanism at the level of ungraded Spencer complexes: multiplication by
\(Q\) and lowering the target index occur in the same exact chain map.

For example,

\[
 T_0\bigl(L^+Q^r\bigr)=-L^+Q^{r-1}                    \tag{3.3}
\]

when the expression is regarded as a positive-degree multiplier.  The
coefficient shifted out of \(A\) in Note 1521 is retained by first
forming it in \(A^+\) and then applying \(T\).

## 4. The unavoidable reflection character

Reflection exchanges the paired nodes and sends

\[
 N\longmapsto-N,\qquad X\longleftrightarrow Y,
\]

while it swaps the two generators in Koszul degree one and changes the
sign of their exterior product in degree two.  Directly from (1.2),

\[
                         RB=-BR.                       \tag{4.1}
\]

The rank-one correction in (2.2) has the same sign: swapping \(u,v\)
sends \((t,-t)\) to \((-t,t)\).  Consequently the complete chain map is
reflection odd:

\[
                         RT=-TR.                       \tag{4.2}
\]

This sign is not an artefact of the chosen formula.  Let
\(U:A^+\to A\) be any filtration-degree-\(-1\) map whose leading symbol
is a unit, so

\[
                         U(N)=u,\qquad u\ne0.           \tag{4.3}
\]

If \(U\) were reflection even, then

\[
 R\,U(N)=u,\qquad U\,R(N)=U(-N)=-u,
\]

contradicting \(p\ne2\).  Hence every unit degree-lowering map is
reflection odd on its leading symbol.

In particular, \(L^+Q^r\) has character \((-1)^r\), but after the
degree-lowering connection its output has character

\[
             -(-1)^r=(-1)^{r-1},                      \tag{4.4}
\]

opposite to the character of \(L^-Q^{r-1}\).  Composing \(T\) with a
second reflection-odd multiplier would restore the character.  At a
reflection-fixed node, however, every odd multiplier has zero constant
term and is divisible by \(N\).  It therefore consumes exactly the
filtration step recovered by \(T\).  The fixed-node example of Note 1521
cannot be repaired this way.

## 5. Newton globalization and its limitation

For each fixed nonzero \(s\), Hermite CRT glues the maps \(B\) at all nodes
\(0\le k\le s\).  All required denominators are differences of integers
between \(0\) and \(D\), and \(1/s\); hence the glued map is defined over
\(\mathbf Z[1/D!]\).  Newton interpolation in \(S\) similarly glues the
noncentral fibre maps.  By Note 1520 these are all fibres occurring in
the high window for \(D\ge7\).  Thus there is no local or arithmetic
obstruction to a global one-layer boundary chain map on that window.

The enlarged block is not internal to the fixed-\(D\) Ferrers algebra.
At fibre \(s\), its length

\[
             m+1=D-s+2
\]

is the multiplicity belonging to total degree \(D+1\), whereas the
fixed-\(D\) algebra has length \(D-s+1\).  Therefore \(T\) naturally maps
the one-layer thickening of the \(D+1\) Newton scheme to the \(D\) scheme.
Using it in the auxiliary-polynomial argument spends one extra ambient
degree unless an independent boundary term already supplies that
thickening.

More decisively, Newton gluing cannot remove (4.2).  On the associated
graded, reflection acts on \(K\)-degree \(q\) by \((-1)^q\); every map
lowering \(q\) by one is necessarily reflection odd.  Moving between
Newton fibres changes the \(S\)-index but contributes no compensating
reflection sign.

## 6. Conclusion

The “expand before truncating” proposal has a sharp answer.

* A strict degree-\(-1\), \(D_1,D_2\)-compatible connecting morphism does
  exist, and equations (2.2)--(3.1) give it explicitly.
* It preserves the coefficient lost by the extra \(Q\)-step.
* It requires the \(D+1\) one-layer thickening.
* It is necessarily reflection odd, so it cannot identify the two
  same-character candidates of Note 1518.

Hence the obstruction in Note 1521 is not merely failure to write the
right Spencer correction.  The required same-parity adjacent rescue is
incompatible with reflection grading at every fixed node.  A successful
global proof must match opposite parity after the boundary map, pair two
such boundary maps, or avoid the parity-rescue construction altogether.

tools/check-one-layer-spencer-boundary.py verifies (1.3), the two chain
identities (2.3), the strict filtration shift, (3.1), reflection
anti-equivariance in all three Koszul degrees, and the fixed-node parity
no-go.
