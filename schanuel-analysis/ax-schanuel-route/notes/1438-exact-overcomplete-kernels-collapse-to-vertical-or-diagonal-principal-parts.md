# Exact overcomplete kernels collapse to vertical or diagonal principal parts

## 1. Fixed transcendental centre

Let `K` have characteristic zero, let `q` be transcendental over `K`, and
let

\[
 G(t)\in tK[[t]],\qquad P\in K[X,Y].
\]

Write `Z=Y-1` and expand uniquely

\[
                         P(X,1+Z)=\sum_{b\geq0}P_b(X)Z^b,
                         \qquad P_b\in K[X].             \tag{1.1}
\]

Then the proposed statement is true:

\[
 \boxed{P(q+G(t),1+t)=O(t^H)\quad\Longrightarrow\quad
        (Y-1)^H\mid P.}                                \tag{1.2}
\]

Indeed, the constant coefficient is `P_0(q)`.  It vanishes only if
`P_0=0`, because `q` is transcendental over `K`.  Inductively suppose
`P_0=...=P_{r-1}=0`, with `r<H`.  The coefficient of `t^r` in (1.1) after
substitution is exactly `P_r(q)`: terms with `b>r` cannot contribute and
terms with `b<r` are already zero.  Hence `P_r(q)=0`, so `P_r=0`.
Induction through `r=H-1` proves (1.2).

No nondegeneracy property of `G` is used.  Characteristic zero is more
than is needed for this particular implication; transcendence of `q` and
the coefficient field condition on `G` are the decisive points.

The converse is immediate.  Thus the exact kernel is not merely contained
in the vertical ideal; it is exactly

\[
 \{P\in K[X,Y]:P(q+G(t),1+t)=O(t^H)\}=((Y-1)^H).       \tag{1.3}
\]

In particular, if the permitted `Y`-degree is below `H`, the exact kernel
is zero.

## 2. Uniform transverse Hasse conditions are redundant

Introduce a transverse variable `u`.  The coefficient condition

\[
 [u^\beta]P(q+G(t)+u,1+t)=O(t^H)                      \tag{2.1}
\]

is the Hasse version of the corresponding `X` derivative.  If (2.1) is
imposed for every `0<=beta<=D`, the `beta=0` equation already gives
`P=(Y-1)^H R`.  Since transverse differentiation acts only on `X`,

\[
 [u^\beta]P(q+G(t)+u,1+t)
 =t^H[u^\beta]R(q+G(t)+u,1+t).                        \tag{2.2}
\]

Therefore all higher-beta equations follow automatically.  For a common
order `H`, adding the complete transverse packet does not make the fixed-q
kernel strictly smaller:

\[
 \boxed{\text{all }0\leq\beta\leq D\quad\Longleftrightarrow\quad
        \beta=0\quad\Longleftrightarrow\quad(Y-1)^H\mid P.}      \tag{2.3}
\]

This corrects the weaker wording that the extra constraints “only make the
kernel stronger”: logically they include more equations, but here those
equations are redundant.

## 3. Promoting the centre to a polynomial variable

Now allow

\[
                         P=P(Q;X,Y)\in K[Q,X,Y].
\]

Put `Z=Y-1` and truncate

\[
 g_{<H}(Z)=\sum_{1\leq r<H}[t^r]G(t)\,Z^r,
 \qquad U=X-Q-g_{<H}(Z).                              \tag{3.1}
\]

The change `(Q,X,Z)<->(Q,U,Z)` is a polynomial automorphism.  The jet map

\[
 K[Q,X,Z]\longrightarrow K[Q,t]/(t^H),\qquad
 X\mapsto Q+G(t),\quad Z\mapsto t                     \tag{3.2}
\]

has the exact kernel

\[
                         \boxed{I_H=(U,Z^H).}           \tag{3.3}
\]

This follows because (3.2), in the new coordinates, is simply
`U->0`, `Z->t` modulo `t^H`; its quotient is `K[Q,Z]/(Z^H)`.

Thus allowing `Q` creates many exact relations, beginning with the
truncated diagonal equation `U`.  They are not small nonzero values at a
transcendental centre.  They are equations of the diagonal jet scheme.

## 4. The complete transverse packet is a thickened diagonal ideal

Expand in the normal coordinate

\[
                         P=\sum_{m\geq0}A_m(Q,Z)U^m.   \tag{4.1}
\]

Because `partial_X=partial_U`, the Hasse coefficient of transverse order
`beta` on `U=0` is `A_beta(Q,Z)`.  Requiring order at least `H` for every
`0<=beta<=D` says precisely

\[
                         Z^H\mid A_0,\ldots,A_D.       \tag{4.2}
\]

Equivalently, the full exact kernel is

\[
 \boxed{I_{H,D}=(Z^H,U^{D+1})}                        \tag{4.3}
\]

in the coordinates (3.1).  This is the order-`D` transverse
principal-parts thickening of the order-`H` leaf jet of the diagonal.
For `D=0`, (4.3) is (3.3); increasing `D` replaces `U` by the higher normal
power `U^{D+1}`.

This is exactly the geometric boundary in Note 1410 and the warning in
Note 1437.  Classes in successive powers of `U` are conormal/principal-
parts data.  They do not become nonzero scalar sections on the diagonal
merely because the Hasse frame is complete or unimodular.

## 5. Rectangular source packets are split-surjective jet maps

There is a complementary matrix formulation.  For `L>D`, take rows

\[
 R_D=\{(\beta,s):\beta+s\leq D\}
\]

and the overcomplete columns

\[
 S_L=\{(i,j):i+j\leq L\}.
\]

The rectangular coefficient map is

\[
 \mathcal J_{D,L}=
 \left([u^\beta t^s](x+u+G(t))^i(1+t)^j\right)_
 { (\beta,s)\in R_D,\ (i,j)\in S_L}.                  \tag{5.1}
\]

Its columns indexed by `S_D` form exactly the unit-determinant square
minor of Note 1437.  Hence

\[
                         \boxed{\mathcal J_{D,L}
                         \text{ is split-surjective}.} \tag{5.2}
\]

This gives a canonical elementary kernel basis.  For every extra monomial
`M_(i,j)=X^iY^j`, `(i,j) in S_L\S_D`, there is a unique polynomial
`I_D(M_(i,j))` in the span of the `S_D` monomials with the same rows
`R_D`.  Then

\[
 M_{i,j}-I_D(M_{i,j}),\qquad(i,j)\in S_L\setminus S_D, \tag{5.3}
\]

is a basis of the rectangular kernel.  It is just low-order Taylor
interpolation followed by subtraction of the interpolant.

In the completed local coordinates

\[
                         U=X-x-G(Z),\qquad Z=Y-1,       \tag{5.4}
\]

the row map is the quotient by total degree above `D`.  Therefore

\[
 \ker\widehat{\mathcal J_D}=(U,Z)^{D+1}.              \tag{5.5}
\]

Thus (5.3) is the finite polynomial presentation of the truncated
remainders in the moving-centre maximal-ideal power (5.5).  With a variable
centre `Q`, replace `x` by `Q`; this becomes the corresponding diagonal
principal-parts ideal.

For `G=log(1+Z)` or its truncations, the off-diagonal interpolation
coefficients can carry logarithmic denominators after specialization.
They do not affect the unit pivot block, split surjectivity, or the ideal
identification.  They matter for a height estimate, but they do not turn
the exact kernel into an arithmetic Padé surplus.

There are therefore two closely related exact kernels:

1. total Hasse jets `beta+s<=D` give `(U,Z)^(D+1)`;
2. common leaf order `H` for each `0<=beta<=D` gives
   `(Z^H,U^(D+1))` as in (4.3).

Both are standard principal-parts ideals in adapted coordinates.

## 6. Consequence for the overcomplete proposal

An overcomplete Hasse--Hermite linear system can certainly have a large
exact kernel.  At a fixed transcendental centre, however, common exact
leaf vanishing collapses that kernel to the trivial vertical factor
`(Y-1)^H`.  If the centre is retained as a variable, the apparent extra
kernel is the diagonal/principal-parts ideal (4.3), which is quotiented out
by an ordinary relative scalar criterion.

Hence this is a **naive exact-kernel no-go**, not a no-go for the larger
programme.  It does not exclude:

1. auxiliary polynomials with nonzero but quantitatively small values;
2. several leaf coordinates whose centres satisfy controlled algebraic
   relations rather than one free transcendental `q`;
3. an arithmetic criterion genuinely formulated for conormal or
   principal-parts classes;
4. controlled displacement off the diagonal.

What fails is the claim that overcompleteness plus exact common vanishing,
by itself, supplies new scalar arithmetic information.

## 7. Verification

`tools/check-exact-overcomplete-kernel.py` checks finite coefficient boxes
for several series `G`, verifies that the fixed transcendental-centre
kernel consists exactly of multiples of `Z^H`, confirms redundancy of all
transverse orders, tests the normal-form ideal `(Z^H,U^(D+1))` for variable
`Q`, and verifies the rectangular unit minor, split surjectivity,
interpolation kernel basis, and `(U,Z)^(D+1)` remainder description.
