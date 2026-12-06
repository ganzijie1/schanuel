# The finite coideal bridge and the Ax tangent mismatch

## Status

`EXACT CONDITIONAL BRIDGE / DIFFERENTIAL NO-GO`.  A finite-order coideal
condition on the algebraic relation ideal is sufficient for the finite Tate
grid and therefore for the Schanuel contradiction.  Ax--Schanuel's
differential rank theorem cannot supply this condition because the Tate
direction is transverse to the exponential graph.

## 1. Finite coideal lemma

Let

\[
 R=\overline{\mathbb Q}[Z,X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}],
 \qquad \delta_i=Z\frac{\partial}{\partial X_i}.
\]

Let `per` evaluate

\[
 Z\mapsto 2\pi i,
 \qquad X_i\mapsto a_i,
 \qquad Y_i\mapsto e^{a_i},
\]

and let `J=I(W)R` for the `Qbar`-Zariski locus of
`p=(a,e^a)`.  For a generator `f_j` write `B_i(j)` for its degree in `X_i`.

**Lemma 1 (finite coideal bridge).**  Suppose that for every generator `f_j`
and every multi-index `alpha` with `0<=alpha_i<=B_i(j)`,

\[
 \delta^\alpha f_j\in\ker(\operatorname{per}).
\]

Then

\[
 f_j(a+2\pi i k,e^a)=0
 \qquad(k\in\mathbb Z^n).
\]

In particular, the finite grid required by Note 350 lies in `W`, so
`A^n x {e^a}` is contained in `W` and `dim W>=n`.

### Proof

Taylor expansion in the additive variables terminates because `f_j` has
coordinate degrees `B_i(j)`:

\[
 f_j(a+2\pi i k,e^a)
 =\sum_{\alpha\le B(j)}
   \frac{k^\alpha}{\alpha!}\,
   \operatorname{per}(\delta^\alpha f_j).
\]

Every coefficient on the right is zero by hypothesis.  The finite-grid
interpolation theorem then gives the full affine fibre. `square`

If the stronger condition `delta_i(J) subset J` holds, the entire Tate
orbit is contained in the specialized relation locus without checking a
finite generating set.

## 2. Why Ax--Schanuel does not provide the hypothesis

The Tate vector field at `Z=2 pi i` is

\[
 (2\pi i e_i,0)\in T_{(a,e^a)}(\mathbb G_a^n\times\mathbb G_m^n),
\]

because it translates `X` and fixes `Y`.  By contrast, the tangent space of
the exponential graph is parametrized by

\[
 v\longmapsto(v,\operatorname{diag}(e^a)v).
\]

Their intersection is zero.  Therefore `delta_i` is not a tangent direction
of the exponential graph and not a tangent direction of the selected
intersection `W cap Gamma_exp`.  Differential Ax--Schanuel controls rank of
positive-dimensional analytic sets tangent to the graph; it gives no
invariance of an algebraic ideal under this external Tate direction.

Minimality supplies `dim W=n-1` and local transversality, but neither converts
the external direction into a tangent vector nor forces its finite
differences to vanish.

## 3. Sharp conditional test

Under the hypothetical relation `(log 2)(log 3)=q in Q`, take

\[
 W=V(Y_1-2,Y_2-3,X_1X_2-q).
\]

The point `(log 2,log 3,2,3)` is generic on this curve and is an isolated
intersection with the exponential graph on the chosen branch.  Yet

\[
 \delta_1(X_1X_2-q)=Z X_2,
 \qquad
 \operatorname{per}(Z X_2)=2\pi i\log 3\ne0.
\]

Thus the first coideal condition already contains genuinely new arithmetic
information.  This conditional model shows exactly why geometric
minimality, isolatedness, and Ax--Schanuel cannot be silently upgraded to
finite Tate stability.

## 4. Full stability is itself too strong

The finite condition in Lemma 1 should not be confused with demanding a
global coideal over the arithmetic coefficient field.  Over `C`, if an ideal
is stable under every Tate translate, finite-difference inversion gives

\[
 \delta_i(J)\subseteq J,
\]

and hence the full additive coideal.  For a nonzero linear residual
`R=u(b) dot X-r(b)`, however,

\[
 \delta_vR=Z\,u(b)\cdot v.
\]

If `u(b) dot v` is a nonzero unit on the relevant open set, differential
stability forces the ideal to contain a unit.  Thus full Tate stability would
erase precisely the branch residual that the proof is trying to detect.  The
useful target is only the finite B-jet condition on a chosen generating set,
not an unconditional flat incidence under the whole additive group.

There is a second arithmetic issue: `Z=2 pi i` is not defined over
`Qbar`.  A complex coideal after specializing `Z` therefore does not by
itself produce a number-field flat subgroup.  A period comparison must control
the Tate coordinate and its integral lattice simultaneously.

## 5. Main-route consequence

The proof program now has a precise finite target:

\[
 \text{construct a branch-rigidified arithmetic object proving the finite
 coideal conditions of Lemma 1}.
\]

Any theta, period, or interpolation construction that does not produce these
finite difference identities has not yet reached the isolated-point bridge.
