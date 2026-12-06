# The excess line is formally unobstructed for the integrable exponential distribution

## 1. Restricted differential powers

Let `M` be smooth of dimension `2n` over a characteristic-zero field, let
`D subset T_M` be a regular rank-`n` distribution, and let `V subset M` be
smooth of dimension `n-1`.  Write `I=I_V` and assume

\[
                         T_V\cap D=0.                 \tag{1.1}
\]

For `T\ge1`, define the restricted differential power

\[
 J_T=\{f\in I:(X_1\cdots X_r f)|_V=0
       \text{ for every }r<T\text{ and }X_i\in D\}. \tag{1.2}
\]

Thus `J_1=I`.  Put `E=I/I^2=N^*_{V/M}`.  The first derivative in the
`D` directions is the intrinsic map

\[
 \rho:E\longrightarrow D^*|_V,
 \qquad [f]\longmapsto (X\mapsto Xf|_V).             \tag{1.3}
\]

Condition (1.1) says that `rho` is onto.  Since `rk E=n+1`, its kernel is
a line `L`.  Directly from the definitions,

\[
 \boxed{J_2/I^2=\ker(\rho)=L.}                       \tag{1.4}
\]

For the minimal Schanuel locus this is precisely `L_exc`, identified in
Note 1453 with `omega_V^(-1)`.

The question is whether this order-two class has a genuine higher Spencer
obstruction.  For the exponential distribution the answer is **no at every
finite formal order**.

## 2. Formal Frobenius normal form

Assume now that `D` is involutive.  At every `p in V`, formal Frobenius and
(1.1) give completed coordinates

\[
 (u_1,\ldots,u_n,s,w_1,\ldots,w_{n-1})               \tag{2.1}
\]

in which

\[
 D=\langle\partial_{u_1},\ldots,\partial_{u_n}\rangle,
 \qquad
 \widehat I=(s,a_1,\ldots,a_n),
 \quad a_i=u_i-\phi_i(w).                            \tag{2.2}
\]

Indeed, the formal leaf quotient has coordinates `(s,w)`.  The map from
`V` to this quotient is immersive and has hypersurface image; choose `s`
as its equation, then write `V` as the graph `u=phi(w)`.

Taylor expansion in the variables `a_i` now gives the exact formula

\[
 \boxed{\widehat J_T=(s)+(a_1,\ldots,a_n)^T.}         \tag{2.3}
\]

This has three immediate consequences.

First, the exceptional conormal `s mod I^2` belongs to every completed
restricted differential power.  It is the conormal of the formal
`D`-saturation of `V`.

Second, the successive symbol is not exceptional:

\[
 J_T/J_{T+1}\simeq \operatorname {Sym}^T(D^*|_V),    \tag{2.4}
\]

where the isomorphism is the normalized `T`-fold derivative.  In the
normal form it sends the degree-`T` homogeneous part in the `a_i` to its
polarization.

Third, the `I`-adic initial module of a fixed `J_T` is

\[
 \operatorname {gr}_I^r(J_T)=
 \begin{cases}
  L\,\operatorname {Sym}^{r-1}E,&1\le r<T,\\
  \operatorname {Sym}^rE,&r\ge T.
 \end{cases}                                         \tag{2.5}
\]

Thus `gr_I J_T` records one persistent linear equation for the formal
saturation, while the quotient `J_T/J_{T+1}` records the ordinary
degree-`T` leaf symbol.  Confusing these two gradings makes the excess line
look as if it must be recreated independently at every order.

## 3. The Spencer lifting map has zero cokernel

Suppose `f_T in J_T` represents a prescribed local section of `L` modulo
`I^2`.  Its first possibly nonzero leaf derivative is

\[
 \sigma_T(f_T)\in\operatorname {Sym}^T D^*|_V.       \tag{3.1}
\]

Changing `f_T` by `q_T in I^T` changes (3.1) by

\[
 \operatorname {Sym}^T(\rho):
 \operatorname {Sym}^T E\longrightarrow
 \operatorname {Sym}^T D^*.                          \tag{3.2}
\]

This map is onto because `rho` is onto.  Therefore one can choose `q_T`
so that

\[
 f_{T+1}=f_T-q_T\in J_{T+1},
 \qquad f_{T+1}\equiv f_T\pmod {I^T}.                \tag{3.3}
\]

The normal symbol sequence is simply

\[
 0\longrightarrow L\operatorname {Sym}^{T-1}E
 \longrightarrow\operatorname {Sym}^T E
 \xrightarrow{\operatorname {Sym}^T\rho}
 \operatorname {Sym}^T D^*\longrightarrow0.          \tag{3.4}
\]

After a local splitting \(E=L\oplus D^*\), this is the principal ideal
sequence obtained by killing the one variable `L`; its Koszul/Spencer
complex is exact.  Recursion (3.3) constructs a compatible formal limit.
Consequently there is no second-fundamental-form or higher-curvature
obstruction in the involutive local problem.

This statement is local and formal.  It does **not** assert that the limit
is a regular or algebraic function, nor that its coefficients have useful
arithmetic height.

## 4. Why the apparent quadratic obstruction is gauge-dependent

Take `f in J_2` representing `lambda in L`.  Its second leaf derivative is

\[
 B_f(X,Y)=XYf|_V.                                    \tag{4.1}
\]

Its alternating part is

\[
 B_f(X,Y)-B_f(Y,X)=df([X,Y])|_V.                     \tag{4.2}
\]

If `D` is involutive, the right side is zero, so `B_f` is symmetric.
Replacing `f` by `f-q`, with `q in I^2`, changes `B_f` by the image of

\[
 \operatorname {Sym}^2E\twoheadrightarrow
 \operatorname {Sym}^2D^*.                          \tag{4.3}
\]

Hence all of `B_f` can be cancelled.  The symmetric tensor sometimes
called the second fundamental form of the chosen representative is not an
invariant obstruction; it changes under the allowed quadratic correction.

By contrast, for a non-involutive distribution (4.2) gives the genuine
Levi obstruction

\[
 \lambda\circ\mathcal L_D\in\Lambda^2D^*,
 \qquad
 \mathcal L_D(X,Y)=[X,Y]\bmod(D+T_V).                \tag{4.4}
\]

No element of `I^2` can change this alternating part.  Thus a nonzero
(4.4) prevents a lift from `J_2/I^2` to `J_3/I^2`.  If it vanishes for a
non-integrable distribution, higher derived brackets can create later
obstructions.  None occur for an involutive distribution because the
formal normal form (2.2) removes them all at once.

An explicit sharp example uses coordinates `(u_1,u_2,s,w)` and

\[
 X_1=\partial_{u_1},\qquad
 X_2=\partial_{u_2}+u_1\partial_s,
 \qquad V=\{u_1=u_2=s=0\}.                           \tag{4.5}
\]

Here \(L=\langle ds\rangle\), but
\([X_1,X_2]=\partial_s\).  For `f=s`, both first leaf
derivatives vanish on `V`, whereas

\[
 X_1X_2f-X_2X_1f=1.                                  \tag{4.6}
\]

Thus the exceptional line exists at order two and dies at order three.
This is exactly what cannot happen for the exponential distribution.

## 5. A curved transverse hypersurface is not an obstruction

Still in coordinates `(u_1,u_2,s,w)`, let
\(D=\langle\partial_{u_1},\partial_{u_2}\rangle\)
and parameterize a curve `V` by

\[
       (u_1,u_2,s,w)=(w,w^2,w^2,w).                  \tag{5.1}
\]

The image of `V` in the leaf quotient `(s,w)` is the parabola `s=w^2`,
whose second fundamental form is nonzero at the origin.  Nevertheless

\[
                         F=s-w^2                     \tag{5.2}
\]

annihilates every leaf derivative and represents `L`.  Thus even visibly
nonzero extrinsic curvature of the transverse image does not block the
excess line.  It changes the coefficients of the first integral; it does
not obstruct its existence.

## 6. Specialization to the exponential distribution

For

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad D_i=\partial_{x_i}+y_i\partial_{y_i},         \tag{6.1}
\]

the `D_i` commute.  Analytic/formal first integrals are

\[
                         c_i=y_i e^{-x_i}.            \tag{6.2}
\]

Their common differential kernel is `D`.  Since \(T_V\cap D=0\), the map
`c|_V` is immersive and its formal image is a hypersurface

\[
                         H(c_1,\ldots,c_n)=0.         \tag{6.3}
\]

Consequently

\[
 F=H(y_1e^{-x_1},\ldots,y_ne^{-x_n})                 \tag{6.4}
\]

is the formal all-order lift of `L_exc`.  This gives a clean geometric
interpretation: the excess line is the conormal of the codimension-one
formal leaf saturation of `V`.

Equation (6.4) also exposes the real obstruction.  It normally contains
the transcendental series \(e^{-x_i}\).  Each fixed-order lifting problem
is represented in the algebraic local ring (equivalently, completion is
faithfully flat for this finite coherent quotient), but the compatible
inverse limit need not algebraize, and this statement supplies no uniform
height bound for the chosen representatives.
For `n=1` and a point `(a,b)`, the formal invariant is

\[
                         ye^{-(x-a)}-b.               \tag{6.5}
\]

Its degree-`T` truncations give every finite restricted jet, while no
nonzero rational function can vanish on the full orbit
`(a+t,be^t)`: after clearing a denominator, such a relation would be an
identically zero exponential polynomial
\(\sum_j p_j(t)e^{jt}\), forcing every `p_j` to vanish.  Thus finite
formal integrability supplies neither an
algebraic exponential germ nor a number-field auxiliary of controlled
height.

## 7. Consequence for the Ax--Schanuel route

The proposed hope that curvature kills the exceptional conormal and forces
a contradiction has the wrong sign for the actual distribution:

* `J_2/I^2=L_exc` is exact;
* every local section of `L_exc` has compatible lifts through every finite
  `J_T`;
* the Spencer symbols are surjective and have no local cokernel;
* the second fundamental form can always be removed by an `I^2` correction;
* the only order-three intrinsic obstruction is the Levi tensor, which is
  zero because the exponential vector fields commute.

This is still useful progress.  It identifies the next admissible target
as an **algebraization-and-height theorem for the formal saturation
hypersurface**.  One must show either that the compatible lifts can be
chosen in a bounded-degree, bounded-height algebraic system strong enough
to create the whole small derivative window, or that failure of such
algebraization forces a weakly special/stabilizer alternative.  Pure local
Spencer curvature cannot provide that dichotomy.

`tools/check-restricted-differential-power-spencer.py` verifies the two
explicit models, the nonzero Levi obstruction, the curved integrable
counterexample, and the ranks in (2.4)--(3.4).
