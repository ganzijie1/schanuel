# Note 2082. Every Qbar-regular map preserving the exponential graph is an integral Kummer map

## 1. Statement

Put
\[
 G_n=\mathbf G_a^n\times\mathbf G_m^n,\qquad
 \Gamma_n=\{(x,e^x):x\in\mathbf C^n\}.
\]

### Theorem 1.1

Let
\[
 \Phi:G_n\longrightarrow G_m
\]
be a regular morphism defined over \(\overline{\mathbf Q}\).  If
\[
                         \Phi(\Gamma_n)\subset\Gamma_m, \tag{1.1}
\]
then there is an integral matrix
\[
 M\in\operatorname {Mat}_{m,n}(\mathbf Z)
\]
such that
\[
 \boxed{\Phi(x,y)=(Mx,y^M).}                           \tag{1.2}
\]

In particular, there is no nonlinear regular algebraic map over
\(\overline{\mathbf Q}\) which globally preserves the exponential graph,
and no nonzero algebraic additive translation is allowed.

## 2. Units determine the toric coordinates

The coordinate ring is
\[
 R_n=\overline{\mathbf Q}
 [X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}].
\]
Its units are exactly
\[
 R_n^\times=
 \{cY^u:c\in\overline{\mathbf Q}^{\,*},\ u\in\mathbf Z^n\}. \tag{2.1}
\]

Write the pullbacks of the \(j\)-th additive and multiplicative target
coordinates as
\[
 \Phi^*X'_j=P_j(X,Y)\in R_n,\qquad
 \Phi^*Y'_j=c_jY^{u_j}\in R_n^\times.                 \tag{2.2}
\]
On the exponential graph, hypothesis (1.1) gives
\[
 \exp(P_j(x,e^x))=c_j\exp(u_j\cdot x).                \tag{2.3}
\]
Hence
\[
 H_j(x):=P_j(x,e^x)-u_j\cdot x
\]
takes values in the discrete set of logarithms of \(c_j\).  Since
\(\mathbf C^n\) is connected and \(H_j\) is holomorphic,
\[
                         H_j(x)=b_j                   \tag{2.4}
\]
for one constant satisfying \(e^{b_j}=c_j\).

## 3. Zariski density removes every nonlinear term

The exponential graph is Zariski dense in \(G_n\).  Indeed, if
\[
 R(X,Y)=\sum_{u\in S}p_u(X)Y^u
\]
vanishes on \(\Gamma_n\), then
\[
 \sum_{u\in S}p_u(x)e^{u\cdot x}=0.                   \tag{3.1}
\]
Distinct exponential characters are linearly independent over the
polynomial ring.  Applying suitable constant-coefficient differential
operators, or restricting to a generic affine line and using the
one-variable exponential-polynomial theorem, forces every \(p_u=0\).

Therefore (2.4) implies the identity in \(R_n\)
\[
 \boxed{P_j(X,Y)=u_j\cdot X+b_j.}                     \tag{3.2}
\]
Because \(P_j\) and \(u_j\cdot X\) are defined over
\(\overline{\mathbf Q}\), one has
\[
 b_j\in\overline{\mathbf Q}.                          \tag{3.3}
\]

## 4. Hermite--Lindemann removes the translation

We have
\[
 b_j\in\overline{\mathbf Q},\qquad
 e^{b_j}=c_j\in\overline{\mathbf Q}^{\,*}.             \tag{4.1}
\]
Hermite--Lindemann says that \(e^b\) is transcendental for every nonzero
algebraic \(b\).  Consequently
\[
 b_j=0,\qquad c_j=1.                                  \tag{4.2}
\]
Thus
\[
 \Phi^*X'_j=u_j\cdot X,\qquad
 \Phi^*Y'_j=Y^{u_j}.
\]
Taking the \(u_j\) as the rows of \(M\) proves (1.2).

## 5. Variants and the precise remaining opening

Over \(\mathbf C\), the same proof permits translations
\[
 (x,y)\longmapsto(Mx+b,e^b y^M).                      \tag{5.1}
\]
The arithmetic coefficient condition is exactly what removes \(b\).
Deck translations \(b=2\pi ik\) preserve the graph analytically but are not
defined over \(\overline{\mathbf Q}\).

Rational matrices appear only after finite Kummer covers.  For example,
\[
 qx'=x,\qquad (y')^q=y
\]
is a finite algebraic correspondence, not a regular self-map of \(G_n\).
Thus Theorem 1.1 leaves three genuine possibilities:

1. finite multivalued Kummer correspondences;
2. correspondences defined only after compactification or degeneration;
3. local marked correspondences which preserve a normal generator but not
   every point of the exponential graph.

It excludes a large false search space: no nonlinear polynomial, modular,
theta, or symplectic formula can define a new global regular graph-preserving
map on \(G_n\).  If such geometry helps, it must enter through a larger
moduli space and then descend as a correspondence rather than as a regular
endomorphism of the exponential group.

## 6. Consequence for the current route

Notes 2080--2081 classify invariant plane curves for integral Kummer maps.
Theorem 1.1 proves that these maps are not merely examples; they are all
global regular \(\overline{\mathbf Q}\)-maps compatible with exponentiation.
Since their invariant curves reduce to lines or weighted power-logarithm
curves and their orbit closures lose the fixed torus anchor, the desired
one-unit boundary saving of Note 2078 must come from one of the genuinely
correspondential mechanisms in Section 5.

